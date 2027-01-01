"""BPMN 2.0 collaboration of a BA's change request: parse, check, and read the flow it holds.

Derived from the store skill `aidlc-context` (scripts/bpmnlib.py); the copies differ.
Changed from the source: works without a project-context store. Store ids (`TP-NN`, `CT-NN`,
`<CODE>-BRNN`, `<CODE>-SRNN`) are checked only when the caller passes the store's ids, else one
warning per file lists them as not checkable; a message flow between systems needs no TP,
since touchpoints are the store's, not the change's; a lane named `⚠ OPEN…` is a
warning; a people pool is also a participant with <ctx:pool kind="person"/>; the collaboration
says its level and domain with <ctx:flow level domain/>; documentation and pool names are compared
in Unicode NFC; a DI message says how to fix it; with the store's names (`views/id-registry.txt`), a
change's file cites each store id with its store name, and a name the store no longer gives that id is a
warning (bpmn-rules.md §3). Dropped: steps_md, element_info,
flow_summary and the helpers only they used (KIND, plain_doc, event_defs, ordered).
Added: holds_many_flows reads the BA's choice of one file for several L1 flows
(<ctx:flow flows="many"/>), which the store does not have.

A .bpmn file holds one collaboration, and one flow: a start event that no message flow reaches,
followed along sequence flows and message flows across pools until its end events. People
(a pool marked person, or a `person` row of the store's System table) are pools with their own
process; the interface they use is a lane of that pool. Checks: ids, DI shapes, collapsed
subprocess planes, message flows between systems name a touchpoint, store ids in
<bpmn:documentation>, and the semantic warnings (task kinds, gateways, implicit merges, uncaught
error/escalation ends).
"""
import re
import unicodedata
import xml.etree.ElementTree as ET

# store ids, the same pattern as aidlc-context/scripts/store.py (REF_RE): a list written `TP-131/TP-132` gives every id
REF_RE = re.compile(r"(?<![\w-])(?:(?<!/)|(?<=\d/))(?:[A-Z][A-Z0-9]*-(?:BR|SR)\d+(?:/C\d+)?|TP-\d+|CT-\d+)(?![\w])")
# a store id cited with its store name: `TP-13 "Đặt quà với đối tác"`, `PT-SR01/C1–C4 "…"` (bpmn-rules.md §3)
NAMED_REF_RE = re.compile("(" + REF_RE.pattern + ")" + r"(?:\s?[–-]\s?C\d+)?\s*[\"“]([^\"”]*)[\"”]")
CTX = "{urn:project-context:layout}"
OPEN_LANE = "⚠ OPEN"
# what to do about a diagram interchange (DI) problem, added to its message
DI_FIX = ("; fix the position in the file, or run `bpmn.py layout` (with --force when the file already has a picture) "
          "only if nobody has placed it by hand (references/process.md › After a hand edit)")

NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "dc": "http://www.omg.org/spec/DD/20100524/DC",
    "di": "http://www.omg.org/spec/DD/20100524/DI",
}
B = "{%s}" % NS["bpmn"]
BDI = "{%s}" % NS["bpmndi"]
DC = "{%s}" % NS["dc"]
DI = "{%s}" % NS["di"]
FLOW_NODES = {
    "startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent",
    "task", "userTask", "serviceTask", "scriptTask", "manualTask", "sendTask", "receiveTask",
    "businessRuleTask", "callActivity", "subProcess", "exclusiveGateway", "inclusiveGateway",
    "parallelGateway", "eventBasedGateway", "complexGateway",
}
TASKS = {"task", "userTask", "serviceTask", "scriptTask", "manualTask", "sendTask", "receiveTask",
         "businessRuleTask", "callActivity", "subProcess"}
# branch names a reader should see as Y / N (bpmn-rules.md §5)
YES_NO_WORDS = {"có", "không", "yes", "no", "đúng", "sai"}


def local(tag):
    return tag.rsplit("}", 1)[-1]


def nfc(s):
    """Text in Unicode NFC: an editor may write 'mới' decomposed (NFD), which no pattern matches."""
    return unicodedata.normalize("NFC", s or "")


def doc_text(el):
    d = el.find(B + "documentation")
    return nfc(d.text).strip() if d is not None else ""


def model(root):
    names = {x.get("id"): x.get("name") or x.get("id") for x in root
             if local(x.tag) in ("error", "escalation", "signal", "message", "dataStore")}
    parts = {p.get("id"): p for p in root.iter(B + "participant")}
    mflows = list(root.iter(B + "messageFlow"))
    containers, nodes, flows, data, assocs = {}, {}, [], {}, []

    def walk(cel, cid, parent):
        containers[cid] = {"el": cel, "parent": parent, "order": []}
        for el in cel:
            t = local(el.tag)
            if t in FLOW_NODES:
                nodes[el.get("id")] = {"el": el, "container": cid}
                containers[cid]["order"].append(el.get("id"))
                for a in list(el.findall(B + "dataInputAssociation")) + list(el.findall(B + "dataOutputAssociation")):
                    src, tgt = a.find(B + "sourceRef"), a.find(B + "targetRef")
                    if local(a.tag) == "dataInputAssociation":
                        assocs.append((a.get("id"), (src.text or "").strip() if src is not None else "", el.get("id"), "in"))
                    else:
                        assocs.append((a.get("id"), el.get("id"), (tgt.text or "").strip() if tgt is not None else "", "out"))
                if t == "subProcess":
                    walk(el, el.get("id"), cid)
            elif t == "sequenceFlow":
                flows.append({"el": el, "container": cid})
            elif t in ("dataObjectReference", "dataStoreReference"):
                data[el.get("id")] = {"el": el, "container": cid}

    for p in root.findall(B + "process"):
        walk(p, p.get("id"), None)
    lanes = {ln.get("id"): ln for ln in root.iter(B + "lane")}
    return {"names": names, "parts": parts, "mflows": mflows, "containers": containers, "nodes": nodes,
            "flows": flows, "data": data, "assocs": assocs, "lanes": lanes}


def bounds_of(el):
    b = el.find(DC + "Bounds")
    if b is None:
        return None
    return tuple(float(b.get(k)) for k in ("x", "y", "width", "height"))


def _crosses(pts, box):
    x, y, w, h = box
    for a, b in zip(pts, pts[1:]):
        lx, hx = sorted((a[0], b[0]))
        ly, hy = sorted((a[1], b[1]))
        if lx < x + w - 1 and hx > x + 1 and ly < y + h - 1 and hy > y + 1:
            return True
    return False


def parse(text):
    root = ET.fromstring(text)
    return root


def collapsed_subprocesses(root):
    """Ids of subprocesses drawn collapsed (isExpanded="false" on their shape)."""
    out = []
    for sh in root.iter(BDI + "BPMNShape"):
        if sh.get("isExpanded") == "false":
            out.append(sh.get("bpmnElement"))
    return out


def check(rel, root, errors, warnings, known_ids, people=frozenset(), l0=False, names=None):
    """Contract checks on one BPMN. known_ids: set of every rule, case and TP id in the store, or
    None when there is no store (store ids are then warnings); people: names of the `person`
    rows of the System table, joined with the pools marked <ctx:pool kind="person"/>; l0: the L0
    process, whose message flows name the trigger of a flow and need no documentation (bpmn.md §4);
    names: {store id: [its names]} for a change's file, None for a store file or when the store has no
    registry — then cited names are not compared."""
    if root.tag != B + "definitions":
        errors.append("%s: root element is not bpmn:definitions" % rel)
        return None
    people = frozenset(people) | people_pools(root)
    ids = {}
    for el in root.iter():
        i = el.get("id")
        if i:
            if i in ids:
                errors.append("%s: duplicate id %s" % (rel, i))
            ids[i] = el
    if root.find(B + "collaboration") is None:
        errors.append("%s: no <bpmn:collaboration>: a file holds one collaboration, the pools and the message flows "
                      "between them (bpmn-rules.md §2)" % rel)
    planes = root.findall(".//" + BDI + "BPMNPlane")
    if not planes:
        errors.append("%s: no BPMNDiagram/BPMNPlane, nothing can be drawn" % rel)
        return None
    M = model(root)
    nodes, data, conts = M["nodes"], M["data"], M["containers"]

    def ancestors(nid):
        out, c = set(), (nodes.get(nid) or data.get(nid) or {}).get("container")
        while c:
            out.add(c)
            c = conts[c]["parent"] if c in conts else None
        return out

    host_of = {n: v["el"].get("attachedToRef") for n, v in nodes.items() if local(v["el"].tag) == "boundaryEvent"}
    shape_plane, edges_all, shape_box = {}, {}, {}
    for pl in planes:
        pid = pl.get("bpmnElement")
        shapes, edges = {}, {}
        for sh in pl.findall(BDI + "BPMNShape"):
            b = bounds_of(sh)
            ref = sh.get("bpmnElement")
            if ref not in ids:
                errors.append("%s: shape points to a missing element: %s%s" % (rel, ref, DI_FIX))
            if b is None or b[2] <= 0 or b[3] <= 0:
                errors.append("%s: shape %s has missing or empty Bounds%s" % (rel, ref, DI_FIX))
                continue
            if ref in shape_plane:
                errors.append("%s: %s is drawn on two planes" % (rel, ref))
            shapes[ref] = b
            shape_plane[ref] = pid
            shape_box[ref] = b
        for ed in pl.findall(BDI + "BPMNEdge"):
            pts = [(float(w.get("x")), float(w.get("y"))) for w in ed.findall(DI + "waypoint")]
            edges[ed.get("bpmnElement")] = pts
            if len(pts) < 2:
                errors.append("%s: edge %s has fewer than 2 waypoints%s" % (rel, ed.get("bpmnElement"), DI_FIX))
            for a, b in zip(pts, pts[1:]):
                if a[0] != b[0] and a[1] != b[1]:
                    warnings.append("%s: edge %s has a diagonal segment %s-%s%s" % (rel, ed.get("bpmnElement"), a, b, DI_FIX))
        here = [n for n in shapes if n in nodes or n in data]
        for i, a in enumerate(here):
            for b in here[i + 1:]:
                if host_of.get(a) == b or host_of.get(b) == a or a in ancestors(b) or b in ancestors(a):
                    continue
                ra, rb = shapes[a], shapes[b]
                if ra[0] < rb[0] + rb[2] and rb[0] < ra[0] + ra[2] and ra[1] < rb[1] + rb[3] and rb[1] < ra[1] + ra[3]:
                    errors.append("%s: [%s] shapes %s and %s overlap%s" % (rel, pid, a, b, DI_FIX))
        lines = [(f["el"].get("id"), f["el"].get("sourceRef"), f["el"].get("targetRef")) for f in M["flows"]]
        lines += [(m.get("id"), m.get("sourceRef"), m.get("targetRef")) for m in M["mflows"]]
        lines += [(a[0], a[1], a[2]) for a in M["assocs"]]
        for fid, s, t in lines:
            if fid not in edges:
                continue
            skip = {s, t, host_of.get(s), host_of.get(t)} | ancestors(s) | ancestors(t)
            for n in here:
                if n not in skip and _crosses(edges[fid], shapes[n]):
                    warnings.append("%s: [%s] %s runs through shape %s%s" % (rel, pid, fid, n, DI_FIX))
        edges_all.update(edges)
    plane_of = {pl.get("bpmnElement") for pl in planes}
    for c in collapsed_subprocesses(root):
        if c not in plane_of:
            errors.append("%s: collapsed subprocess %s has no BPMNPlane of its own (no drill-down)" % (rel, c))
    for pid in M["parts"]:
        if pid not in shape_plane:
            errors.append("%s: participant %s has no BPMNShape%s" % (rel, pid, DI_FIX))
    for lid, ln in M["lanes"].items():
        if lid not in shape_plane:
            errors.append("%s: lane %s has no BPMNShape%s" % (rel, lid, DI_FIX))
        if (ln.get("name") or "").strip().startswith(OPEN_LANE):
            warnings.append("%s: lane %s (%r) is an OPEN question: the system or interface of its steps is not "
                            "known yet; ask the BA and rename the lane" % (rel, lid, ln.get("name")))
    for nid in list(nodes) + list(data):
        if nid not in shape_plane:
            errors.append("%s: %s has no BPMNShape%s" % (rel, nid, DI_FIX))
    for nid, v in nodes.items():
        el, t = v["el"], local(v["el"].tag)
        if t in TASKS and not doc_text(el):
            warnings.append("%s: task %s (%s) has no <bpmn:documentation>: write one or two business sentences saying "
                            "what the step does (bpmn-rules.md §3)" % (rel, nid, el.get("name")))
    for f in M["flows"]:
        fl = f["el"]
        for k in ("sourceRef", "targetRef"):
            if fl.get(k) not in nodes:
                errors.append("%s: sequence flow %s: %s %s does not exist" % (rel, fl.get("id"), k, fl.get(k)))
        if fl.get("id") not in edges_all:
            errors.append("%s: sequence flow %s has no BPMNEdge%s" % (rel, fl.get("id"), DI_FIX))
        tgt = nodes.get(fl.get("targetRef"))
        if tgt and local(tgt["el"].tag) == "intermediateCatchEvent" and tgt["el"].find(B + "linkEventDefinition") is not None:
            errors.append("%s: sequence flow %s goes into link catch event %s (%s); nothing may flow into a link catch "
                          "event: draw the sequence flow straight to where it goes (bpmn-rules.md §5)"
                          % (rel, fl.get("id"), fl.get("targetRef"), tgt["el"].get("name")))
    for mf in M["mflows"]:
        for k in ("sourceRef", "targetRef"):
            if mf.get(k) not in nodes and mf.get(k) not in M["parts"]:
                errors.append("%s: message flow %s: %s %s does not exist" % (rel, mf.get("id"), k, mf.get(k)))
        if mf.get("id") not in edges_all:
            errors.append("%s: message flow %s has no BPMNEdge%s" % (rel, mf.get("id"), DI_FIX))
        else:
            bent = message_flow_bend(mf, edges_all[mf.get("id")], shape_box, M["parts"])
            if bent:
                warnings.append("%s: message flow %s bends between %s and %s, whose columns overlap: put them in one column "
                                "so it runs straight (bpmn-rules.md §6)" % ((rel, mf.get("id")) + bent))
        # a change's call between two systems needs no TP; the store's TP rows are
        # the Tech Lead's, written after PROD. What a person does on a screen names that screen.
        person_end = any(is_people(pool_of(M, mf.get(k)), people) for k in ("sourceRef", "targetRef"))
        if not l0 and person_end and not doc_text(mf):
            warnings.append("%s: message flow %s (%r) is a person's action with no documentation: name the screen or "
                            "route they use" % (rel, mf.get("id"), mf.get("name")))
    semantic_warnings(rel, M, warnings, people, has_store=known_ids is not None)
    unchecked = []                      # no store, the ids cannot be checked; one warning for the file
    unnamed = []                        # store ids (a case: its SR) a change's file cites without a name; one warning per file
    for el in root.iter():
        if local(el.tag) == "documentation":
            continue
        text = doc_text(el)
        cited = {}                      # ref -> every name it is cited with in this element
        for ref, name in NAMED_REF_RE.findall(text):
            cited.setdefault(ref, []).append(name)
        named = {ref.split("/")[0] for ref in cited}   # a case is named when its SR, or a case of it, is
        seen = set()
        for ref in REF_RE.findall(text):
            if ref in seen:
                continue
            seen.add(ref)
            base = ref.split("/")[0]
            if known_ids is None:
                if ref not in unchecked:
                    unchecked.append(ref)
            elif ref not in known_ids:
                errors.append("%s: %s mentions %s, which is not defined in the store" % (rel, el.get("id"), ref))
            elif names is not None:
                if base not in named:
                    if base not in unnamed:
                        unnamed.append(base)
                    continue
                store_names = names.get(base)
                for name in dict.fromkeys(cited.get(ref, [])):
                    if store_names is not None and not _name_matches(name, store_names):
                        warnings.append(
                            "%s: %s cites %s as \"%s\" but the store names it \"%s\" today: the store may have given this "
                            "number to another thing; find the id that carries \"%s\" now and cite that (a BR is cited "
                            "by the start of its Rule; bpmn-rules.md §3)"
                            % (rel, el.get("id"), ref, name.strip(), store_names[0], name.strip()))
    if unchecked:
        warnings.append("%s: mentions %d store id(s) that cannot be checked without --store: %s"
                        % (rel, len(unchecked), ", ".join(unchecked)))
    if unnamed:
        warnings.append("%s: cites %d store id(s) without a name: %s. After each, write in quotes the name of the thing "
                        "the step means, as the store named it when the flow was copied; when the store gives that id "
                        "another thing today, find the id that carries it now — never copy today's name onto an old id "
                        "(bpmn-rules.md §3)" % (rel, len(unnamed), ", ".join(unnamed)))
    return M


def _name_key(s):
    """A cited or store name compared loosely: NFC, Markdown marks (` *) dropped, case folded, spaces collapsed,
    end punctuation dropped."""
    return " ".join(re.sub(r"[`*]", "", nfc(s)).casefold().split()).strip(" .;:,")


def _name_matches(cited, store_names):
    """The cited name, as whole words, is one of the store's names or a part of one (a shortened name
    or the start of a BR's Rule). A part must be two words at least, so a stray "1" or "mã" does not pass;
    an empty name matches nothing."""
    key = _name_key(cited)
    if not key:
        return False
    names = [_name_key(n) for n in store_names]
    if key in names:
        return True
    if len(key.split()) < 2:
        return False
    word = re.compile(r"(?<!\w)" + re.escape(key) + r"(?!\w)")
    return any(word.search(n) for n in names)


def message_flow_bend(mf, pts, box, parts):
    """(source, target) when a message flow between two steps has a horizontal segment although the x ranges of
    the two shapes overlap, so one vertical line could join them; else None. A flow with a pool at one end is
    left alone: the layout bends those on purpose, around a shape in the way."""
    s, t = mf.get("sourceRef"), mf.get("targetRef")
    if s in parts or t in parts or s not in box or t not in box or len(pts) < 3:
        return None
    if not any(a[1] == b[1] and a[0] != b[0] for a, b in zip(pts, pts[1:])):
        return None
    (sx, _, sw, _), (tx, _, tw, _) = box[s], box[t]
    return (s, t) if min(sx + sw, tx + tw) - max(sx, tx) > 0 else None


DECISION_GATEWAYS = {"exclusiveGateway", "inclusiveGateway", "complexGateway"}


def semantic_warnings(rel, M, warnings, people, has_store=True):
    """Descriptive BPMN with the right meaning: task kinds that fit their pool, gateways that
    only route and branches named Y / N, error and escalation ends a parent can catch (local part), no
    link events inside one diagram, no data written by a decision. has_store: a business rule task that names no SR
    is a warning only with a store; a rule a change adds has no SR."""
    nodes = M["nodes"]
    outs, ins, mf_out, mf_in, out_flows = {}, {}, {}, {}, {}
    for f in M["flows"]:
        outs.setdefault(f["el"].get("sourceRef"), []).append(f["el"].get("targetRef"))
        out_flows.setdefault(f["el"].get("sourceRef"), []).append(f["el"])
        ins.setdefault(f["el"].get("targetRef"), []).append(f["el"].get("sourceRef"))
    for mf in M["mflows"]:
        mf_out.setdefault(mf.get("sourceRef"), []).append(mf)
        mf_in.setdefault(mf.get("targetRef"), []).append(mf)
    kind = {n: local(v["el"].tag) for n, v in nodes.items()}
    for n, v in nodes.items():
        el, t, name = v["el"], kind[n], v["el"].get("name") or n
        where = "%s: %s (%s)" % (rel, n, name)
        if t in ("userTask", "manualTask") and not is_people(pool_of(M, n), people):
            warnings.append("%s is a %s in pool %r, which is not a people pool: put a person's step in their own pool "
                            "(mark it <ctx:pool kind=\"person\"/>), and name the interface they use as its lane "
                            "(bpmn-rules.md §5)" % (where, t, pool_name(M, n)))
        if has_store and t == "businessRuleTask" and not re.search(r"\b[A-Z][A-Z0-9]*-SR\d+", doc_text(el)):
            warnings.append("%s is a business rule task that names no SR in its documentation: when the step applies a "
                            "rule the store already has, name that SR; a rule this change adds has none "
                            "(bpmn-rules.md §5)" % where)
        if t == "sendTask" and not mf_out.get(n):
            warnings.append("%s is a send task with no message flow to another pool: use a task, or draw the message "
                            "(bpmn-rules.md §5)" % where)
        if t == "receiveTask" and not mf_in.get(n):
            warnings.append("%s is a receive task with no message flow from another pool: use a task, or draw the "
                            "message (bpmn-rules.md §5)" % where)
        if t in DECISION_GATEWAYS and len(outs.get(n, [])) > 1:
            for s in ins.get(n, []):
                if kind.get(s) == "startEvent":
                    warnings.append("%s: a diverging gateway right after start event %s; a gateway only routes, so the "
                                    "decision is a task (a business rule task) before it (bpmn-rules.md §5)" % (where, s))
                elif (kind.get(s) or "").endswith("Gateway") and len(outs.get(s, [])) > 1:
                    warnings.append("%s: a diverging gateway right after diverging gateway %s; two decisions in a row "
                                    "usually are one rule: one business rule task, then one gateway on its result "
                                    "(bpmn-rules.md §5)" % (where, s))
        if t in TASKS and len(ins.get(n, [])) > 1:
            warnings.append("%s has %d incoming sequence flows (implicit merge): join them with a gateway first "
                            "(bpmn-rules.md §5)" % (where, len(ins[n])))
        if t.endswith("Gateway"):
            gateway_warnings(rel, n, name, out_flows.get(n, []), len(ins.get(n, [])), warnings)
        if any(local(d.tag) == "linkEventDefinition" for d in el):
            warnings.append("%s is a link event: inside one diagram draw the sequence flow straight to where it goes, "
                            "however long (bpmn-rules.md §5)" % where)
    for _, n, d, way in M["assocs"]:
        if way == "out" and kind.get(n) == "businessRuleTask" and d in M["data"] and local(M["data"][d]["el"].tag) == "dataStoreReference":
            warnings.append("%s: %s (%s) writes data store %r but is a business rule task: a decision writes nothing, so put the "
                            "write on a task of its own after it" % (rel, n, nodes[n]["el"].get("name") or n, M["data"][d]["el"].get("name") or d))
    for n, kd, top in throw_ends(M):
        if not top:
            warnings.append("%s: %s (%s) ends with %s but the subprocess has no %s boundary event to catch it: use a "
                            "none end event named after the result, or add the catcher (bpmn-rules.md §4)"
                            % (rel, n, nodes[n]["el"].get("name") or n, kd, kd))


def gateway_warnings(rel, n, name, outs, n_in, warnings):
    """On one gateway: a branch named like yes / no (or y / n) is Y or N; a diverging gateway whose single way out
    is a named branch has lost its other branch (a join may name the flow it leaves by); one way in and one way out
    routes nothing."""
    where = "%s: %s (%s)" % (rel, n, name)
    yes_no = [f.get("name") for f in outs
              if (f.get("name") or "").strip().lower() in YES_NO_WORDS or (f.get("name") or "").strip() in ("y", "n")]
    if yes_no:
        warnings.append("%s: a gateway branch is named %s instead of Y or N: rename it, at %s (%s) (bpmn-rules.md §5)"
                        % (rel, " / ".join(repr(x) for x in yes_no), n, name))
    if len(outs) == 1 and n_in <= 1 and (outs[0].get("name") or "").strip():
        warnings.append("%s has one way out, the branch %r: the other branch is missing, or the gateway is not needed "
                        "(bpmn-rules.md §5)" % (where, outs[0].get("name")))
    elif len(outs) == 1 and n_in == 1:
        warnings.append("%s has one incoming and one outgoing sequence flow, so it routes nothing: remove it and join "
                        "the two flows (bpmn-rules.md §5)" % where)


def throw_ends(M):
    """Error / escalation end events that no boundary event of their own subprocess catches ->
    [(id, 'error'|'escalation', top_level)]. A top-level one can only be caught by a call activity
    that calls this flow, which flows.py resolves across the files of a run."""
    nodes, out = M["nodes"], []
    caught = {}
    for v in nodes.values():
        el = v["el"]
        if local(el.tag) == "boundaryEvent":
            for ed in el:
                k = {"errorEventDefinition": "error", "escalationEventDefinition": "escalation"}.get(local(ed.tag))
                if k:
                    caught.setdefault(el.get("attachedToRef"), set()).add(k)
    for n, v in nodes.items():
        el = v["el"]
        if local(el.tag) != "endEvent":
            continue
        for ed in el:
            k = {"errorEventDefinition": "error", "escalationEventDefinition": "escalation"}.get(local(ed.tag))
            if not k:
                continue
            c = v["container"]
            if M["containers"][c]["parent"] is None:
                out.append((n, k, True))
            elif k not in caught.get(c, set()):
                out.append((n, k, False))
    return out


def top_container(M, nid):
    c = (M["nodes"].get(nid) or M["data"].get(nid))["container"]
    while M["containers"][c]["parent"]:
        c = M["containers"][c]["parent"]
    return c


def pool_of(M, ref):
    """The participant element of a node (its top process) or of a participant id; None if unknown."""
    if ref in M["parts"]:
        return M["parts"][ref]
    if ref not in M["nodes"] and ref not in M["data"]:
        return None
    c = top_container(M, ref)
    return next((p for p in M["parts"].values() if p.get("processRef") == c), None)


def pool_name(M, nid):
    p = pool_of(M, nid)
    return p.get("name") if p is not None else top_container(M, nid)


def is_people(part, people):
    """A pool of people: its name is in `people` (a pool marked person, or a `person` row of the
    store's System table: Khách, Ops, Kế toán)."""
    return part is not None and nfc(part.get("name")).strip() in {nfc(p) for p in people}


def people_pools(root):
    """Names of the participants marked as people: <ctx:pool kind="person"/> in their
    <bpmn:extensionElements> (no store needed)."""
    out = set()
    for p in root.iter(B + "participant"):
        ext = p.find(B + "extensionElements")
        if ext is not None and any(m.get("kind") == "person" for m in ext.findall(CTX + "pool")):
            name = (p.get("name") or "").strip()
            if name:
                out.add(name)
    return frozenset(out)


def top_starts(M):
    """Start events placed directly in a pool's process (not inside a subprocess), in document order."""
    return [n for n, v in M["nodes"].items()
            if local(v["el"].tag) == "startEvent" and M["containers"][v["container"]]["parent"] is None]


def start_events(root):
    """The flows of the diagram -> [(id, name)]: top-level start events that no message flow of the
    collaboration reaches. A start event a message flow reaches (Ops gets an e-mail, a bank sends a
    credit note) continues the flow that sends the message; it is not a flow of its own. The one
    exception is a message from a pool nobody wrote to before (a partner starts the flow on its own):
    that start event is the flow, and what its own steps send back to the partner is an answer.
    In a file marked flows="many", a partner may start several of them: an answer of one is no message before another. A file of the current form holds one
    flow; a 3.4.0 file (one per domain) holds several."""
    M = model(root)
    nodes, next_, into = M["nodes"], {}, {}

    def outer(n):   # a step inside subprocesses stands for the outermost one
        while n in nodes and nodes[n]["container"] in nodes:
            n = nodes[n]["container"]
        return n
    for f in M["flows"]:
        next_.setdefault(outer(f["el"].get("sourceRef")), []).append(outer(f["el"].get("targetRef")))
    for mf in M["mflows"]:
        a, b = outer(mf.get("sourceRef")), outer(mf.get("targetRef"))
        next_.setdefault(a, []).append(b)
        into.setdefault(b, []).append(a)
    for n, v in nodes.items():
        if v["el"].get("attachedToRef"):
            next_.setdefault(outer(v["el"].get("attachedToRef")), []).append(outer(n))

    def walk(n):
        seen, queue = set(), [n]
        while queue:
            x = queue.pop()
            if x not in seen:
                seen.add(x)
                queue += next_.get(x, [])
        return seen
    out, many = [], holds_many_flows(root)
    for n in top_starts(M):
        pools = into.get(n, [])
        before = {x for p in pools for x in into.get(p, [])}
        own = walk(n)
        if many:
            own = own.union(*(walk(s) for s in top_starts(M) if set(into.get(s, [])) & set(pools)))
        if all(p in M["parts"] for p in pools) and before <= own and (many or not any(n in walk(o) and o in own for o in out)):
            out.append(n)
    return [(n, nodes[n]["el"].get("name") or n) for n in out]


def reachable(M, start, deep=False):
    """Nodes of one flow in flow order: from the start event along sequence flows, then along
    outgoing message flows to a node of another pool, or into a black-box pool and on through that
    pool's own outgoing message flows; boundary events right after their host.

    deep (the call order of a sequence): depth first — a message flow is followed into the
    receiver's steps before the sender's next step, one branch to its end before the next, and a
    boundary event's path after the normal path of its host."""
    nodes = M["nodes"]
    outs, mf_out, hosts = {}, {}, {}
    for f in M["flows"]:
        outs.setdefault(f["el"].get("sourceRef"), []).append(f["el"].get("targetRef"))
    for mf in M["mflows"]:
        mf_out.setdefault(mf.get("sourceRef"), []).append(mf.get("targetRef"))
    for n, v in nodes.items():
        if local(v["el"].tag) == "boundaryEvent":
            hosts.setdefault(v["el"].get("attachedToRef"), []).append(n)
    if deep:
        return _deep_order(M, start, outs, mf_out, hosts)
    seen, seq, queue = set(), [], [start]
    while queue:
        n = queue.pop(0)
        if n in seen:
            continue
        seen.add(n)
        if n in M["parts"]:                       # black-box pool: pass through
            queue.extend(mf_out.get(n, []))
            continue
        if n not in nodes:
            continue
        seq.append(n)
        queue[:0] = hosts.get(n, [])
        queue.extend(outs.get(n, []))
        queue.extend(mf_out.get(n, []))
    return seq


def _deep_order(M, start, outs, mf_out, hosts):
    """reachable(deep=True): a stack, so a message flow's receiver runs before the sender's
    next step; a join waits until every branch into it (a loop back excepted) has run, and a step that
    catches a message waits until its sender has run. When everything left waits (a loop across
    pools), the first step that waited goes on."""
    nodes = M["nodes"]
    flow = set(reachable(M, start))
    preds, senders = {}, {}
    for f in M["flows"]:
        preds.setdefault(f["el"].get("targetRef"), []).append(f["el"].get("sourceRef"))
    for mf in M["mflows"]:
        if mf.get("sourceRef") in nodes:
            senders.setdefault(mf.get("targetRef"), []).append(mf.get("sourceRef"))
    after = {}

    def downstream(a, msg=False):
        """Steps reachable from a along sequence flows and boundary events (msg: message flows too): a
        branch from there is a loop back, a sender from there answers a's own call."""
        if (a, msg) not in after:
            got, todo = set(), list(outs.get(a, [])) + hosts.get(a, []) + (mf_out.get(a, []) if msg else [])
            while todo:
                x = todo.pop()
                if x not in got:
                    got.add(x)
                    todo.extend(outs.get(x, []) + hosts.get(x, []) + (mf_out.get(x, []) if msg else []))
            after[(a, msg)] = got
        return after[(a, msg)]

    def ready(n):
        """A join waits for its branches; a step that catches a message waits for its sender and for its
        own pool to reach it — except a sender that only answers this step's own call."""
        ps = preds.get(n, [])
        msgs = [s for s in senders.get(n, []) if s in flow and s not in downstream(n, True)]
        wait = [p for p in ps if p in flow and p not in downstream(n)] if len(ps) > 1 or msgs else []
        return all(w in seen for w in wait + msgs)

    seen, seq, stack, waiting = set(), [], [start], []
    while stack or waiting:
        force = not stack
        n = stack.pop() if stack else waiting.pop(0)
        if n in seen:
            continue
        if n in M["parts"]:                       # black-box pool: pass through
            seen.add(n)
            stack.extend(reversed(mf_out.get(n, [])))
            continue
        if n not in nodes:
            continue
        if not force and not ready(n):
            if n not in waiting:
                waiting.append(n)
            continue
        seen.add(n)
        seq.append(n)
        stack.extend(reversed(mf_out.get(n, []) + outs.get(n, []) + hosts.get(n, [])))
    return seq


def flow_name(root):
    """The name of the flow a file holds: the `name` of its collaboration, or '' (then the flow is
    called after its start event)."""
    c = root.find(B + "collaboration")
    return (c.get("name") or "").strip() if c is not None else ""


def flow_description(root):
    """What the flow does, in one to three sentences: the <bpmn:documentation> of the file's
    collaboration (the capability the flow gives the business), or ''."""
    c = root.find(B + "collaboration")
    return re.sub(r"\s+", " ", doc_text(c)) if c is not None else ""


def flow_marker(root):
    """(level, domain) from <ctx:flow level="L0|L1" domain="<CODE>"/> in the collaboration's
    <bpmn:extensionElements>. No marker, no collaboration or no level -> "L1"; no domain -> None."""
    c = root.find(B + "collaboration")
    ext = c.find(B + "extensionElements") if c is not None else None
    m = ext.find(CTX + "flow") if ext is not None else None
    if m is None:
        return "L1", None
    return (m.get("level") or "").strip() or "L1", (m.get("domain") or "").strip() or None


def holds_many_flows(root):
    """Whether the BA chose one file for several L1 flows: <ctx:flow level="L1" flows="many"/> (process.md step 3)."""
    c = root.find(B + "collaboration")
    ext = c.find(B + "extensionElements") if c is not None else None
    m = ext.find(CTX + "flow") if ext is not None else None
    return m is not None and (m.get("flows") or "").strip() == "many"


def has_flow_marker(root):
    """Whether the collaboration carries <ctx:flow .../> at all (flow_marker answers L1 without one)."""
    c = root.find(B + "collaboration")
    ext = c.find(B + "extensionElements") if c is not None else None
    return ext is not None and ext.find(CTX + "flow") is not None
