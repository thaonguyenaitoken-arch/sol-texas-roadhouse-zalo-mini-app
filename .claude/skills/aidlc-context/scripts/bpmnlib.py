"""BPMN 2.0 collaboration: parse, check against the store contract, derive text.

A .bpmn file holds one collaboration, and one flow: a start event that no message flow reaches,
followed along sequence flows and message flows across pools until its end events. People
(a pool whose name is a `person` row of the System table) are pools with their own process; the
interface they use is a lane of that pool. From the file this module derives:
  - checks (RV-01): ids, DI shapes, collapsed subprocess planes, message flows to or from a system
    carry a TP id, every rule/case/TP id in <bpmn:documentation> exists in the store, and the
    semantic warnings (task kinds, gateways, implicit merges, uncaught error/escalation ends);
  - the steps-as-text view for AI;
  - per-element info for the HTML panel (name, kind, description, ids, data, calls);
  - the row of the flow in the Flows table of the domain's Overview (name, people, what it does).
"""
import re
import xml.etree.ElementTree as ET

from store import REF_RE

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
KIND = {
    "startEvent": "Start event", "endEvent": "End event", "intermediateCatchEvent": "Intermediate event (catch)",
    "intermediateThrowEvent": "Intermediate event (throw)", "boundaryEvent": "Boundary event",
    "task": "Task", "userTask": "User task", "serviceTask": "Service task", "scriptTask": "Script task",
    "manualTask": "Manual task", "sendTask": "Send task", "receiveTask": "Receive task",
    "businessRuleTask": "Business rule task", "callActivity": "Call activity", "subProcess": "Subprocess",
    "exclusiveGateway": "Exclusive gateway", "inclusiveGateway": "Inclusive gateway",
    "parallelGateway": "Parallel gateway", "eventBasedGateway": "Event-based gateway",
    "complexGateway": "Complex gateway",
}
# branch names a reader should see as Y / N (A7)
YES_NO_WORDS = {"có", "không", "yes", "no", "đúng", "sai"}


def local(tag):
    return tag.rsplit("}", 1)[-1]


def doc_text(el):
    d = el.find(B + "documentation")
    return (d.text or "").strip() if d is not None else ""


# a label, at the start of a sentence, whose whole value was ids (`Mã lỗi: CT-01, CT-02.` once the ids are gone)
EMPTY_LABEL_RE = re.compile(r"(?:^|(?<=[.;] ))\w+(?: \w+){0,2}\s*:(?=[\s,;]*(?:[.;]|$))")


def _without_ids(text):
    # ids joined by slashes (`TP-131/TP-132`, `TP-1 / TP-2`) go as one; a slash of a path (`/points/<tenant>/…`) stays
    t = re.sub(r"\x00(?:\s*/\s*\x00)+", "\x00", REF_RE.sub("\x00", text)).replace("\x00", "")
    t = re.sub(r"\b(Rules?|TP|Calls?)\s*:\s*", "", t)
    return re.sub(r"\s*\([\s,;·]*\)", "", t)   # what is left of `(GC-SR01/C2, TP-04)`


def empty_labels(text):
    """The labels of a documentation whose value is only ids (`Mã lỗi: CT-11`): the steps text drops them."""
    return [m.group(0) for m in EMPTY_LABEL_RE.finditer(_without_ids(text))]


def plain_doc(text):
    """Documentation without the id list, for display."""
    t = EMPTY_LABEL_RE.sub("", _without_ids(text))
    t = re.sub(r"(\s*[,.;]\s*){2,}", ". ", t)
    return re.sub(r"\s{2,}", " ", t).strip(" .,;") + ("." if t.strip(" .,;") else "")


def event_defs(el, names):
    out = []
    for ed in el:
        t = local(ed.tag)
        if t == "timerEventDefinition":
            expr = " ".join((x.text or "").strip() for x in ed)
            out.append("timer" + (": " + expr if expr.strip() else ""))
        elif t == "messageEventDefinition":
            out.append("message")
        elif t == "errorEventDefinition":
            out.append("error: %s" % names.get(ed.get("errorRef"), ed.get("errorRef") or "?"))
        elif t == "escalationEventDefinition":
            out.append("escalation: %s" % names.get(ed.get("escalationRef"), ed.get("escalationRef") or "?"))
        elif t == "signalEventDefinition":
            out.append("signal: %s" % names.get(ed.get("signalRef"), ed.get("signalRef") or "?"))
        elif t == "conditionalEventDefinition":
            c = ed.find(B + "condition")
            out.append("condition: %s" % ((c.text or "").strip() if c is not None else "?"))
    if local(el.tag) == "boundaryEvent" and el.get("cancelActivity") == "false":
        out.append("non-interrupting")
    if local(el.tag) == "startEvent" and el.get("isInterrupting") == "false":
        out.append("non-interrupting")
    return out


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


def check(rel, root, errors, warnings, known_ids, people=frozenset(), l0=False):
    """Contract checks on one BPMN. known_ids: set of every rule, case and TP id in the store;
    people: names of the `person` rows of the System table (their pools are people pools); l0: the
    L0 process, whose message flows name the trigger of a flow and need no TP (bpmn.md §4)."""
    if root.tag != B + "definitions":
        errors.append("%s: root element is not bpmn:definitions" % rel)
        return None
    ids = {}
    for el in root.iter():
        i = el.get("id")
        if i:
            if i in ids:
                errors.append("%s: duplicate id %s" % (rel, i))
            ids[i] = el
    if root.find(B + "collaboration") is None:
        errors.append("%s: no <bpmn:collaboration> (the contract is one collaboration per domain, pools + message flows)" % rel)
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
                errors.append("%s: shape points to a missing element: %s" % (rel, ref))
            if b is None or b[2] <= 0 or b[3] <= 0:
                errors.append("%s: shape %s has missing or empty Bounds" % (rel, ref))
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
                errors.append("%s: edge %s has fewer than 2 waypoints" % (rel, ed.get("bpmnElement")))
            for a, b in zip(pts, pts[1:]):
                if a[0] != b[0] and a[1] != b[1]:
                    warnings.append("%s: edge %s has a diagonal segment %s-%s" % (rel, ed.get("bpmnElement"), a, b))
        here = [n for n in shapes if n in nodes or n in data]
        for i, a in enumerate(here):
            for b in here[i + 1:]:
                if host_of.get(a) == b or host_of.get(b) == a or a in ancestors(b) or b in ancestors(a):
                    continue
                ra, rb = shapes[a], shapes[b]
                if ra[0] < rb[0] + rb[2] and rb[0] < ra[0] + ra[2] and ra[1] < rb[1] + rb[3] and rb[1] < ra[1] + ra[3]:
                    errors.append("%s: [%s] shapes %s and %s overlap" % (rel, pid, a, b))
        lines = [(f["el"].get("id"), f["el"].get("sourceRef"), f["el"].get("targetRef")) for f in M["flows"]]
        lines += [(m.get("id"), m.get("sourceRef"), m.get("targetRef")) for m in M["mflows"]]
        lines += [(a[0], a[1], a[2]) for a in M["assocs"]]
        for fid, s, t in lines:
            if fid not in edges:
                continue
            skip = {s, t, host_of.get(s), host_of.get(t)} | ancestors(s) | ancestors(t)
            for n in here:
                if n not in skip and _crosses(edges[fid], shapes[n]):
                    warnings.append("%s: [%s] %s runs through shape %s" % (rel, pid, fid, n))
        edges_all.update(edges)
    plane_of = {pl.get("bpmnElement") for pl in planes}
    for c in collapsed_subprocesses(root):
        if c not in plane_of:
            errors.append("%s: collapsed subprocess %s has no BPMNPlane of its own (no drill-down)" % (rel, c))
    for pid in M["parts"]:
        if pid not in shape_plane:
            errors.append("%s: participant %s has no BPMNShape" % (rel, pid))
    for lid in M["lanes"]:
        if lid not in shape_plane:
            errors.append("%s: lane %s has no BPMNShape" % (rel, lid))
    for nid in list(nodes) + list(data):
        if nid not in shape_plane:
            errors.append("%s: %s has no BPMNShape" % (rel, nid))
    for nid, v in nodes.items():
        el, t = v["el"], local(v["el"].tag)
        if t in TASKS and not doc_text(el):
            warnings.append("%s: task %s (%s) has no <bpmn:documentation>; the panel will show only its name"
                            % (rel, nid, el.get("name")))
    for f in M["flows"]:
        fl = f["el"]
        for k in ("sourceRef", "targetRef"):
            if fl.get(k) not in nodes:
                errors.append("%s: sequence flow %s: %s %s does not exist" % (rel, fl.get("id"), k, fl.get(k)))
        if fl.get("id") not in edges_all:
            errors.append("%s: sequence flow %s has no BPMNEdge" % (rel, fl.get("id")))
        tgt = nodes.get(fl.get("targetRef"))
        if tgt and local(tgt["el"].tag) == "intermediateCatchEvent" and tgt["el"].find(B + "linkEventDefinition") is not None:
            errors.append("%s: sequence flow %s goes into link catch event %s (%s); nothing may flow into a link catch "
                          "event: draw the sequence flow straight to where it goes (A10)"
                          % (rel, fl.get("id"), fl.get("targetRef"), tgt["el"].get("name")))
    for mf in M["mflows"]:
        for k in ("sourceRef", "targetRef"):
            if mf.get(k) not in nodes and mf.get(k) not in M["parts"]:
                errors.append("%s: message flow %s: %s %s does not exist" % (rel, mf.get("id"), k, mf.get(k)))
        if mf.get("id") not in edges_all:
            errors.append("%s: message flow %s has no BPMNEdge" % (rel, mf.get("id")))
        else:
            bent = message_flow_bend(mf, edges_all[mf.get("id")], shape_box, M["parts"])
            if bent:
                warnings.append("%s: message flow %s bends between %s and %s, whose columns overlap: put them in one column "
                                "so it runs straight" % ((rel, mf.get("id")) + bent))
        # a call between systems is a touchpoint; what a person does on a screen (or with their own
        # bank) is not, so a message flow with a people pool at one end needs no TP (A4)
        person_end = any(is_people(pool_of(M, mf.get(k)), people) for k in ("sourceRef", "targetRef"))
        has_tp = re.search(r"\bTP-\d+\b", doc_text(mf))
        if l0:
            pass        # on L0 a message flow names who starts a flow: its touchpoint or screen is in L1
        elif not has_tp and not person_end:
            errors.append("%s: message flow %s (%r) has no TP id in <bpmn:documentation>; a message flow between "
                          "systems is a touchpoint" % (rel, mf.get("id"), mf.get("name")))
        elif not has_tp and not doc_text(mf):
            warnings.append("%s: message flow %s (%r) is a person's action with no documentation: name the screen or "
                            "route they use" % (rel, mf.get("id"), mf.get("name")))
    semantic_warnings(rel, M, warnings, people)
    for el in root.iter():
        if local(el.tag) == "documentation":
            continue
        for ref in REF_RE.findall(doc_text(el)):
            if ref not in known_ids:
                errors.append("%s: %s mentions %s, which is not defined in any domain page" % (rel, el.get("id"), ref))
        for lab in empty_labels(doc_text(el)):
            warnings.append("%s: %s writes %r with only ids after it; an id is not a value and the steps text drops it: "
                            "write the value itself (an error code as the code returns it, a time), then the id"
                            % (rel, el.get("id"), lab.strip()))
    return M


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


def semantic_warnings(rel, M, warnings, people):
    """Descriptive BPMN with the right meaning: task kinds that fit their pool (A5), gateways
    that only route and branches named Y / N (A7), error and escalation ends a parent can catch (A6,
    local part), no link events inside one diagram (A10), no data written by a decision (A11)."""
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
            warnings.append("%s is a %s in pool %r, which is not a people pool: a person's step sits in their own pool "
                            "(a person row of the System table), the interface they use is its lane (A5)" % (where, t, pool_name(M, n)))
        if t == "businessRuleTask" and not re.search(r"\b[A-Z][A-Z0-9]*-SR\d+", doc_text(el)):
            warnings.append("%s is a business rule task that names no SR in its documentation: name the system rule "
                            "it decides by (A5)" % where)
        if t == "sendTask" and not mf_out.get(n):
            warnings.append("%s is a send task with no message flow to another pool: use a task, or draw the message (A5)" % where)
        if t == "receiveTask" and not mf_in.get(n):
            warnings.append("%s is a receive task with no message flow from another pool: use a task, or draw the message (A5)" % where)
        if t in DECISION_GATEWAYS and len(outs.get(n, [])) > 1:
            for s in ins.get(n, []):
                if kind.get(s) == "startEvent":
                    warnings.append("%s: a diverging gateway right after start event %s; a gateway only routes, so the "
                                    "decision is a task (a business rule task naming the SR) before it (A7)" % (where, s))
                elif (kind.get(s) or "").endswith("Gateway") and len(outs.get(s, [])) > 1:
                    warnings.append("%s: a diverging gateway right after diverging gateway %s; two decisions in a row "
                                    "usually are one SR: one business rule task, then one gateway on its result (A7)" % (where, s))
        if t in TASKS and len(ins.get(n, [])) > 1:
            warnings.append("%s has %d incoming sequence flows (implicit merge): join them with a gateway first (A7)"
                            % (where, len(ins[n])))
        if t.endswith("Gateway"):
            gateway_warnings(rel, n, name, out_flows.get(n, []), len(ins.get(n, [])), warnings)
        if any(local(d.tag) == "linkEventDefinition" for d in el):
            warnings.append("%s is a link event: inside one diagram draw the sequence flow straight to where it goes, "
                            "however long (A10)" % where)
    for _, n, d, way in M["assocs"]:
        if way == "out" and kind.get(n) == "businessRuleTask" and d in M["data"] and local(M["data"][d]["el"].tag) == "dataStoreReference":
            warnings.append("%s: %s (%s) writes data store %r but is a business rule task: a decision writes nothing, so put the "
                            "write on a task of its own after it (A11)" % (rel, n, nodes[n]["el"].get("name") or n, M["data"][d]["el"].get("name") or d))
    for n, kd, top in throw_ends(M):
        if not top:
            warnings.append("%s: %s (%s) ends with %s but the subprocess has no %s boundary event to catch it: use a "
                            "none end event named after the result, or add the catcher (A6)"
                            % (rel, n, nodes[n]["el"].get("name") or n, kd, kd))


def gateway_warnings(rel, n, name, outs, n_in, warnings):
    """A7 on one gateway: a branch named like yes / no (or y / n) is Y or N; a diverging gateway whose single way
    out is a named branch has lost its other branch (a join may name the flow it leaves by); one way in and one
    way out routes nothing."""
    where = "%s: %s (%s)" % (rel, n, name)
    yes_no = [f.get("name") for f in outs
              if (f.get("name") or "").strip().lower() in YES_NO_WORDS or (f.get("name") or "").strip() in ("y", "n")]
    if yes_no:
        warnings.append("%s: a gateway branch is named %s instead of Y or N: rename it, at %s (%s) (A7)"
                        % (rel, " / ".join(repr(x) for x in yes_no), n, name))
    if len(outs) == 1 and n_in <= 1 and (outs[0].get("name") or "").strip():
        warnings.append("%s has one way out, the branch %r: the other branch is missing, or the gateway is not needed (A7)"
                        % (where, outs[0].get("name")))
    elif len(outs) == 1 and n_in == 1:
        warnings.append("%s has one incoming and one outgoing sequence flow, so it routes nothing: remove it and join "
                        "the two flows (A7)" % where)


def throw_ends(M):
    """Error / escalation end events that no boundary event of their own subprocess catches ->
    [(id, 'error'|'escalation', top_level)]. A top-level one can only be caught by a call activity
    that calls this flow, which checks.py resolves across the store."""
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


# --------------------------------------------------------------------------- ordering
def ordered(M, cid):
    """Nodes of one container in flow order: chain from each start event, boundary events right after
    their host, event subprocesses last."""
    nodes, conts = M["nodes"], M["containers"]
    order = conts[cid]["order"]
    outs = {}
    for f in M["flows"]:
        if f["container"] == cid:
            outs.setdefault(f["el"].get("sourceRef"), []).append(f["el"])
    esubs = [n for n in order if local(nodes[n]["el"].tag) == "subProcess" and nodes[n]["el"].get("triggeredByEvent") == "true"]
    starts = [n for n in order if local(nodes[n]["el"].tag) == "startEvent"]
    seen, seq = set(), []
    for st in starts:
        queue = [st]
        while queue:
            n = queue.pop(0)
            if n in seen or n in esubs or n not in nodes:
                continue
            seen.add(n)
            seq.append(n)
            for b in order:
                if local(nodes[b]["el"].tag) == "boundaryEvent" and nodes[b]["el"].get("attachedToRef") == n:
                    queue.insert(0, b)
            queue.extend(fl.get("targetRef") for fl in outs.get(n, []))
    seq += [n for n in order if n not in seen and n not in esubs]
    return seq, esubs, outs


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
    """A pool of people: its name is a `person` row of the System table (Khách, Ops, Kế toán)."""
    return part is not None and (part.get("name") or "").strip() in people


# --------------------------------------------------------------------------- steps for AI
def steps_md(rel, root, source_name):
    M = model(root)
    nodes, parts = M["nodes"], M["parts"]

    def nm(i):
        if i in nodes:
            return nodes[i]["el"].get("name") or i
        if i in M["data"]:
            return M["data"][i]["el"].get("name") or i
        return i

    def data_label(i):
        el = M["data"][i]["el"] if i in M["data"] else None
        if el is None:
            return i
        st = el.find(B + "dataState")
        return (el.get("name") or i) + (" [%s]" % st.get("name") if st is not None and st.get("name") else "")

    def endpoint(i):
        if i in parts:
            return parts[i].get("name") or i
        return "%s / %s" % (pool_name(M, i), nm(i)) if i in nodes else i

    def in_brackets(mf):
        refs = REF_RE.findall(doc_text(mf))
        return " (%s)" % ", ".join(refs) if refs else ""

    out = ["# Process steps: %s" % source_name, "",
           "> Generated from `%s` by ctx.py. Do not edit; edit the .bpmn and rebuild." % rel, ""]
    if parts:
        out += ["## Participants", ""]
        for p in parts.values():
            kind = "black box" if not p.get("processRef") else "process below"
            out.append("- **%s** (%s)" % (p.get("name"), kind))
        out.append("")
    if M["mflows"]:
        out += ["## Message flows", ""]
        for mf in M["mflows"]:
            refs = ", ".join(sorted(set(REF_RE.findall(doc_text(mf)))))
            out.append("- %s → %s: **%s**%s" % (endpoint(mf.get("sourceRef")), endpoint(mf.get("targetRef")),
                                               mf.get("name") or "(unnamed)", " — " + refs if refs else ""))
        out.append("")
    mf_in, mf_out = {}, {}
    for mf in M["mflows"]:
        mf_out.setdefault(mf.get("sourceRef"), []).append(mf)
        mf_in.setdefault(mf.get("targetRef"), []).append(mf)
    d_in, d_out = {}, {}
    for _, s, t, kind in M["assocs"]:
        (d_in.setdefault(t, []) if kind == "in" else d_out.setdefault(s, [])).append(s if kind == "in" else t)
    pending = []

    def section(cid, title, level):
        seq, esubs, outs = ordered(M, cid)
        num = {n: i + 1 for i, n in enumerate(seq)}
        lines = ["%s %s" % ("#" * level, title), ""]
        datas = [k for k, v in M["data"].items() if v["container"] == cid]
        if datas:
            lines += ["Data: " + "; ".join(data_label(k) for k in datas), ""]
        for n in seq:
            el = nodes[n]["el"]
            t = local(el.tag)
            kind = KIND.get(t, t)
            defs = event_defs(el, M["names"])
            if defs:
                kind += " [%s]" % ", ".join(defs)
            if t == "subProcess":
                kind = "Collapsed subprocess" if n in collapsed else "Subprocess"
                pending.append(n)
            lines.append("%d. **%s**: %s" % (num[n], kind, el.get("name") or "(unnamed)"))
            if t == "boundaryEvent":
                h = el.get("attachedToRef")
                lines.append("   - attached to step %s: %s" % (num.get(h, "?"), nm(h)))
            if t == "callActivity" and el.get("calledElement"):
                lines.append("   - opens: %s" % el.get("calledElement").strip())
            desc = plain_doc(doc_text(el))
            if desc and desc.rstrip(".") != (el.get("name") or ""):
                lines.append("   - what: %s" % desc)
            refs = sorted(set(REF_RE.findall(doc_text(el))))
            if refs:
                lines.append("   - ids: %s" % ", ".join(refs))
            for mf in mf_in.get(n, []):
                lines.append("   - receives **%s** from %s%s" % (mf.get("name") or "(unnamed)", endpoint(mf.get("sourceRef")), in_brackets(mf)))
            for mf in mf_out.get(n, []):
                lines.append("   - sends **%s** to %s%s" % (mf.get("name") or "(unnamed)", endpoint(mf.get("targetRef")), in_brackets(mf)))
            for s in d_in.get(n, []):
                lines.append("   - reads: %s" % data_label(s))
            for s in d_out.get(n, []):
                lines.append("   - writes: %s" % data_label(s))
            if t == "subProcess":
                lines.append("   - detail: section **Subprocess: %s**" % (el.get("name") or n))
            fl_out = outs.get(n, [])
            if t.endswith("Gateway") and len(fl_out) > 1:
                for fl in fl_out:
                    cond = fl.get("name") or ""
                    ce = fl.find(B + "conditionExpression")
                    if ce is not None and (ce.text or "").strip():
                        cond = "%s: %s" % (cond, ce.text.strip()) if cond else ce.text.strip()
                    mark = " (default)" if el.get("default") == fl.get("id") else ""
                    ids = sorted(set(REF_RE.findall(doc_text(fl))))
                    lines.append("   - if [%s]%s → step %s: %s%s" % (cond or "?", mark, num.get(fl.get("targetRef"), "?"),
                                                                    nm(fl.get("targetRef")), " (" + ", ".join(ids) + ")" if ids else ""))
            else:
                for fl in fl_out:
                    lbl = " [%s]" % fl.get("name") if fl.get("name") else ""
                    lines.append("   - next%s → step %s: %s" % (lbl, num.get(fl.get("targetRef"), "?"), nm(fl.get("targetRef"))))
                if not fl_out and t == "endEvent":
                    lines.append("   - end of branch")
        lines.append("")
        for e in esubs:
            lines += section(e, "Event subprocess: %s" % (nodes[e]["el"].get("name") or e), level + 1)
        return lines

    collapsed = set(collapsed_subprocesses(root))
    proc_part = {p.get("processRef"): p for p in parts.values() if p.get("processRef")}
    for cid, c in M["containers"].items():
        if c["parent"] is None:
            p = proc_part.get(cid)
            out += section(cid, "Pool: %s" % (p.get("name") if p is not None else (c["el"].get("name") or cid)), 2)
    while pending:
        s = pending.pop(0)
        out += section(s, "Subprocess: %s (pool %s)" % (nodes[s]["el"].get("name") or s, pool_name(M, s)), 2)
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- panel info + call order
def element_info(root):
    """id -> info for every node, data object and message flow (what the HTML panel shows)."""
    M = model(root)
    info = {}
    d_in, d_out = {}, {}
    for _, s, t, kind in M["assocs"]:
        if kind == "in":
            d_in.setdefault(t, []).append(s)
        else:
            d_out.setdefault(s, []).append(t)

    def data_label(i):
        el = M["data"][i]["el"]
        st = el.find(B + "dataState")
        return {"id": i, "name": el.get("name") or i,
                "state": st.get("name") if st is not None and st.get("name") else "",
                "store": local(el.tag) == "dataStoreReference"}

    def tp_list(s):
        return sorted(s, key=lambda x: int(x[3:]))

    for mf in M["mflows"]:
        d = doc_text(mf)
        info[mf.get("id")] = {"kind": "Message flow", "name": mf.get("name") or "", "doc": plain_doc(d),
                              "refs": sorted(set(REF_RE.findall(d)))}
    for nid, v in M["nodes"].items():
        el = v["el"]
        t = local(el.tag)
        d = doc_text(el)
        tps = set(re.findall(r"\bTP-\d+\b", d))
        for mf in M["mflows"]:
            if nid in (mf.get("sourceRef"), mf.get("targetRef")):
                tps |= set(re.findall(r"\bTP-\d+\b", doc_text(mf)))
        kind = KIND.get(t, t)
        defs = event_defs(el, M["names"])
        if defs:
            kind += " (%s)" % ", ".join(defs)
        info[nid] = {"kind": kind, "name": el.get("name") or "", "doc": plain_doc(d),
                     "refs": sorted(set(REF_RE.findall(d)) - tps), "tps": tp_list(tps),
                     "pool": pool_name(M, nid),
                     "reads": [data_label(x) for x in d_in.get(nid, []) if x in M["data"]],
                     "writes": [data_label(x) for x in d_out.get(nid, []) if x in M["data"]]}
    for did, v in M["data"].items():
        lab = data_label(did)
        info[did] = {"kind": "Data store" if lab["store"] else "Data object", "name": lab["name"],
                     "doc": plain_doc(doc_text(v["el"])), "refs": sorted(set(REF_RE.findall(doc_text(v["el"])))),
                     "state": lab["state"]}
    return info


def top_starts(M):
    """Start events placed directly in a pool's process (not inside a subprocess), in document order."""
    return [n for n, v in M["nodes"].items()
            if local(v["el"].tag) == "startEvent" and M["containers"][v["container"]]["parent"] is None]


def start_events(root):
    """The flows of the diagram -> [(id, name)]: top-level start events that no message flow of the
    collaboration reaches. A start event a message flow reaches (Ops gets an e-mail, a bank sends a
    credit note) continues the flow that sends the message; it is not a flow of its own. The one
    exception is a message from a pool nobody wrote to before (a partner starts the flow on its own):
    that start event is the flow, and what its own steps send back to the partner is an answer. A file holds one flow."""
    M = model(root)
    nodes = M["nodes"]
    into, walk = _flow_graph(M)
    out = []
    for n in top_starts(M):
        pools = into.get(n, [])
        before = {x for p in pools for x in into.get(p, [])}
        own = walk(n)
        if all(p in M["parts"] for p in pools) and before <= own and not any(n in walk(o) and o in own for o in out):
            out.append(n)
    return [(n, nodes[n]["el"].get("name") or n) for n in out]


def answered_only(root, flows):
    """Start events counted as part of a flow although the flow only answered the pool that starts them:
    every message the flow sends that pool leaves from an end event. The drawing cannot tell a second flow
    of the same partner from a call back, so this is a question -> [(start id, name, pool name)]."""
    M = model(root)
    nodes = M["nodes"]
    into, walk = _flow_graph(M)
    firsts = {i for i, _ in flows}
    reach = set().union(*(walk(f) for f in firsts)) if firsts else set()
    out = []
    for n in top_starts(M):
        pools = into.get(n, [])
        if n in firsts or not pools or n not in reach or not all(p in M["parts"] for p in pools):
            continue
        senders = {x for p in pools for x in into.get(p, []) if x in reach and x != n}
        if senders and all(x in nodes and local(nodes[x]["el"].tag) == "endEvent" for x in senders):
            out.append((n, nodes[n]["el"].get("name") or n, ", ".join(M["parts"][p].get("name") or p for p in pools)))
    return out


def _flow_graph(M):
    """(into, walk) of a collaboration: who sends to each node, and every node a walk from one reaches."""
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
    return into, walk


def reachable(M, start):
    """Nodes of one flow in flow order: from the start event along sequence flows, then along
    outgoing message flows to a node of another pool, or into a black-box pool and on through that
    pool's own outgoing message flows; boundary events right after their host."""
    nodes = M["nodes"]
    outs, mf_out, hosts = {}, {}, {}
    for f in M["flows"]:
        outs.setdefault(f["el"].get("sourceRef"), []).append(f["el"].get("targetRef"))
    for mf in M["mflows"]:
        mf_out.setdefault(mf.get("sourceRef"), []).append(mf.get("targetRef"))
    for n, v in nodes.items():
        if local(v["el"].tag) == "boundaryEvent":
            hosts.setdefault(v["el"].get("attachedToRef"), []).append(n)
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


def flow_summary(root, M, start, people):
    """Who takes part in one flow, for the Flows table of a domain's Overview, from the flow file
    alone: each people pool with the lane of every step of theirs the flow reaches, as
    'role › interface'; a black-box people pool the flow exchanges messages with, as the role alone.
    Systems are left out: the sequence diagram and the landscape show them."""
    seq = reachable(M, start)
    lane_of = {(r.text or "").strip(): ln for ln in root.iter(B + "lane") for r in ln.findall(B + "flowNodeRef")}
    who = []

    def add(role, iface=""):
        x = role + (" › " + iface if iface else "")
        if x not in who and not (not iface and any(w.startswith(role + " › ") for w in who)):
            who.append(x)
    for n in seq:
        part, ln = pool_of(M, n), lane_of.get(n)
        if is_people(part, people):
            add(part.get("name").strip(), (ln.get("name") or "").strip() if ln is not None else "")
    ids = set(seq)
    for mf in M["mflows"]:
        for here, other in ((mf.get("sourceRef"), mf.get("targetRef")), (mf.get("targetRef"), mf.get("sourceRef"))):
            p = M["parts"].get(other)
            if here in ids and p is not None and not p.get("processRef") and is_people(p, people):
                add(p.get("name").strip())
    return {"people": who}
