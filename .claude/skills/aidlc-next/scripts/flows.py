"""Checks that span the BPMN files of one run: a change's L0 and its L1 flows.

Derived from the store skill `aidlc-context` (scripts/checks.py):
`norm`, `ABBREVIATIONS`, `END_MARKS`, `CLOSERS`, `OPENERS`, `sentences` (`PII_LABELS` from
store.py), the L0 step rules of `check_overview_bpmn`, `bpmn_sources`, `CALLED_RE`,
`check_called_elements`, `check_throw_ends`, `store_names`, `flow_steps`, `flow_starts`,
`check_data_stores`, `l0_predecessors`, `check_l0_links`, and the per-file checks of `check_domain`
(one flow per file, collaboration name and documentation, element ids unique in a domain). Found by
name: line numbers drift with every edit of the source.

Changed from the source: the input is the list of files of one run (`FlowFile`), not the store
aggregate `A`. The L1 files form groups by their `domain` (<ctx:flow domain="CODE"/>; no domain is
group ""), which stand for the store's domains; the one file with level L0 stands for the store's
overview (more than one is an error; a `domain` on it is ignored: L0 is in no group, and its ids
are checked only inside its own file). A level other than L0 or L1 is an error and the file is left
out of the cross-file checks. `calledElement` is `<start event id>` (resolved in group "") or
`<CODE>#<start event id>` (resolved in group CODE). Ids are unique per group: flow nodes, data
objects and stores, message flows, as the source, plus sequence flows (the spec's example `F_B_1`
of two domains is a sequence flow). People are the pools marked <ctx:pool kind="person"/>,
plus the `person` rows of the store when one is given. With a store, a lane of a system pool must be
named after a row of its System table (warning), skipped when the store has no System table; an L1
`domain` must be a store domain, and each L1 is compared with the store's flows by id
(`check_store_domains`). Messages say what to fix in this skill's terms and point to references/bpmn-rules.md. Not copied:
the system checks W1-W6 (`check_systems_in_bpmn`), which need store pages this skill does not read.
"""
import re
import xml.etree.ElementTree as ET
from collections import namedtuple
from pathlib import Path

import bpmnlib

# store_l0: the file is the store's own overview (`diagrams/overview.bpmn`, read with --store)
FlowFile = namedtuple("FlowFile", "rel root M level domain store_l0", defaults=(False,))
LEVELS = ("L0", "L1")
DOMAIN_RE = re.compile(r"[A-Z][A-Z0-9]*")
CALLED_RE = re.compile(r"(?:([A-Z][A-Z0-9]*)#)?([\w.-]+)")
PII_LABELS = ("Dữ liệu cá nhân", "Personal data")      # store.py


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, where, msg):
        self.errors.append("%s: %s" % (where, msg))

    def warn(self, where, msg):
        self.warnings.append("%s: %s" % (where, msg))


def norm(s):
    return re.sub(r"\s+", " ", bpmnlib.nfc(s)).strip().lower()


# words whose dot does not end a sentence (lower case, without the last dot); "đ." is left out: a
# money amount often ends a sentence
ABBREVIATIONS = {"e.g", "i.e", "etc", "vs", "v.v", "vd", "tp", "no", "mr", "ms", "dr", "p", "q", "tr", "ths",
                 "ts", "pgs", "gđ", "ks", "bs"}
END_MARKS, CLOSERS, OPENERS = ".!?…", ")]\"'”’»*", "([\"'“‘«*"


def sentences(s):
    """Number of sentences in s, in time linear in its length: each word that ends with '.', '!', '?'
    or '…' (then closing brackets, quotes or '**') ends a sentence, whatever the next word starts
    with, plus a last sentence with no end mark. These end nothing before the last word: an
    abbreviation (e.g., v.v., TP., P.), an initial (V.), a number ('2.', '3.2.', a numbered item),
    and an ellipsis or a quoted end before a lower-case word. A code span counts as one word, '<br>'
    as a space; the personal-data label after a description is no sentence."""
    s = re.sub(r"\*\*(?:%s)\*\*" % "|".join(map(re.escape, PII_LABELS)), "", s or "")
    s = re.sub(r"<br\s*/?>", " ", re.sub(r"`[^`]*`", "x", s), flags=re.I)
    words = s.split()
    n = 0
    for i, w in enumerate(words[:-1]):          # the last word ends the last sentence anyway
        core = w.rstrip(CLOSERS)
        if not core or core[-1] not in END_MARKS:
            continue
        word = core.rstrip(END_MARKS).lstrip(OPENERS)
        lower_next = words[i + 1].lstrip(OPENERS)[:1].islower()
        quoted = core != w.rstrip("*")          # a bracket or quote closes after the mark
        if (word.lower() in ABBREVIATIONS or (len(word) == 1 and word.isupper())
                or re.fullmatch(r"[\d.,]+", word)
                or (lower_next and ("…" in core or ".." in core or quoted))):
            continue
        n += 1
    return n + (1 if words else 0)


def split_run(files, R):
    """(groups, l0s): the L1 files by domain code ("" for none), and the L0 files. A file whose level
    is neither L0 nor L1 is an error and is left out; more than one L0 is an error."""
    groups, l0s = {}, []
    for f in files:
        if f.M is None:
            continue                            # bpmnlib.check already reported why it cannot be read
        if f.level == "L1" and f.domain and not DOMAIN_RE.fullmatch(f.domain):
            R.err(f.rel, "<ctx:flow domain=%r/>: a domain is a code of capital letters and digits that starts with a "
                  "capital (DEP, K2); this file is left out of the checks across files (bpmn-rules.md §4)" % f.domain)
        elif f.level not in LEVELS:
            R.err(f.rel, "<ctx:flow level=%r/>: the level is L0 (the overview of the change) or L1 (one flow); this file "
                  "is left out of the checks across files (bpmn-rules.md §4)" % f.level)
        elif f.level == "L0":
            l0s.append(f)
        else:
            groups.setdefault(f.domain or "", []).append(f)
    if len(l0s) > 1:
        R.err(l0s[1].rel, "a run has one L0, but %s are marked <ctx:flow level=\"L0\"/>: %s; keep one overview and mark "
              "the others L1, or move them to another run (bpmn-rules.md §4)" % (len(l0s), ", ".join(f.rel for f in l0s)))
    return groups, l0s


def bpmn_sources(groups, l0s):
    """Every file of the run that is checked across files: the L1 flows of each group, then the L0."""
    return [f for fs in groups.values() for f in fs] + list(l0s)


def check_l0_steps(f, R):
    """A step of the L0 process is a call activity into an L1 flow of the run (bpmn-rules.md §4)."""
    for nid, v in f.M["nodes"].items():
        t = bpmnlib.local(v["el"].tag)
        if t in bpmnlib.TASKS and t != "callActivity":
            R.warn(f.rel, "%s (%s) is a %s; a step of the L0 process is a call activity into an L1 flow of this run "
                   "(bpmn-rules.md §4)" % (nid, v["el"].get("name"), t))
        if t == "callActivity" and not v["el"].get("calledElement"):
            R.err(f.rel, "call activity %s (%s) has no calledElement; write the id of the start event of the L1 flow it "
                  "opens (<CODE>#<id> when that L1 has a domain)" % (nid, v["el"].get("name")))


def _where(ids, target):
    """The calledElement a target id would need: '<CODE>#<id>' or '<id>' for each group that has it."""
    return ["%s#%s" % (c, target) if c else target for c in sorted(ids) if target in ids[c]]


def check_called_elements(groups, l0s, R):
    """calledElement `<start event id>` (L1 without domain) or `<CODE>#<start event id>` calls a flow of
    that group: the id is the start event of one of its flow files, a start event that no message flow
    reaches. A step, event or subprocess that does not start a flow still resolves but warns; any
    other id is an error."""
    ids, starts = {}, {}
    for code, fs in groups.items():
        ids[code] = {n: f.rel for f in fs for n in f.M["nodes"]}
        starts[code] = {n for f in fs for n, _ in bpmnlib.start_events(f.root)}
    for f in bpmn_sources(groups, l0s):
        # a file with no <ctx:flow> reads as an L1 without a domain: say so when it calls CODE#...
        note = ("; this file has no <ctx:flow> marker, so it is read as an L1 without a domain; mark it L0, or give "
                "the L1 its domain" if f.level == "L1" and not f.domain and not bpmnlib.has_flow_marker(f.root) else "")
        no_l1 = []
        for el in f.root.iter(bpmnlib.B + "callActivity"):
            ce = (el.get("calledElement") or "").strip()
            m = CALLED_RE.fullmatch(ce)
            if not m:
                if ce:
                    R.err(f.rel, "call activity %s: calledElement %r must read <start event id>, or <CODE>#<start event id> "
                          "when the L1 has a domain (e.g. SE_Nop_Start, DEP#SE_Nop_Start)" % (el.get("id"), ce))
                continue
            code, target = m.group(1) or "", m.group(2)
            hint = [x for x in _where(ids, target) if x != ce]
            hint = ("; did you mean %s?" % " or ".join(hint) if hint
                    else "; write the id of the start event of the L1 flow this step opens")
            if not ids:
                no_l1.append(el.get("id"))
            elif code not in ids:
                if code:
                    R.err(f.rel, "call activity %s: calledElement %s names domain %s, but no file of this run has domain %s "
                          "(<ctx:flow domain=\"%s\"/>)%s%s" % (el.get("id"), ce, code, code, code, hint, note))
                else:
                    R.err(f.rel, "call activity %s: calledElement %s has no domain code, but every L1 of this run has a "
                          "domain%s" % (el.get("id"), ce, hint))
            elif target not in ids[code]:
                R.err(f.rel, "call activity %s: calledElement %s: no L1 %s has a start event, step, event or subprocess "
                      "%s%s%s" % (el.get("id"), ce, "of domain %s" % code if code else "without a domain", target, hint,
                                  note if code else ""))
            elif target not in starts[code]:
                R.warn(f.rel, "call activity %s: calledElement %s targets an element that does not start a flow (%s); a "
                       "call activity calls a whole flow: target the start event of that flow, the one no message "
                       "flow reaches (bpmn-rules.md §4)" % (el.get("id"), ce, ids[code][target]))
        if no_l1:
            R.err(f.rel, "call %s %s: %s an L1 flow, but this run has no L1 file: give the L1 files of the run in the "
                  "same call" % ("activity" if len(no_l1) == 1 else "activities", ", ".join(no_l1),
                                 "calls" if len(no_l1) == 1 else "call"))


def check_throw_ends(groups, l0s, R):
    """An error or escalation end event at the top of a flow is caught only by a boundary event of the
    same kind on a call activity that calls that flow; otherwise it tells nobody anything."""
    catchers = {}
    for f in bpmn_sources(groups, l0s):
        M = f.M
        for n, v in M["nodes"].items():
            el = v["el"]
            if bpmnlib.local(el.tag) != "boundaryEvent":
                continue
            host = M["nodes"].get(el.get("attachedToRef"))
            if host is None or bpmnlib.local(host["el"].tag) != "callActivity":
                continue
            m = CALLED_RE.fullmatch((host["el"].get("calledElement") or "").strip())
            for ed in el:
                k = {"errorEventDefinition": "error", "escalationEventDefinition": "escalation"}.get(bpmnlib.local(ed.tag))
                if k and m:
                    catchers.setdefault((m.group(1) or "", m.group(2)), set()).add(k)
    for code, fs in groups.items():
        for f in fs:
            starts = bpmnlib.top_starts(f.M)
            for n, kind, top in bpmnlib.throw_ends(f.M):
                if not top or any(kind in catchers.get((code, s), ()) for s in starts):
                    continue
                R.warn(f.rel, "%s (%s) ends the flow with %s, but no call activity that calls this flow has an %s boundary "
                       "event to catch it: use a none end event named after the result, or add the catcher (bpmn-rules.md §4)"
                       % (n, f.M["nodes"][n]["el"].get("name") or n, kind, kind))


def store_names(broot):
    """dataStoreReference id -> its name (or the name of the bpmn:dataStore it points to), normalized."""
    glob = {x.get("id"): x.get("name") for x in broot.iter(bpmnlib.B + "dataStore")}
    out = {}
    for x in broot.iter(bpmnlib.B + "dataStoreReference"):
        name = x.get("name") or glob.get(x.get("dataStoreRef")) or x.get("id")
        st = x.find(bpmnlib.B + "dataState")
        if st is not None and st.get("name") and norm("[%s]" % st.get("name")) not in norm(name):
            name = "%s [%s]" % (name, st.get("name"))      # the state is part of the name, as the views show it
        out[x.get("id")] = norm(name)
    return out


def flow_steps(M, sid):
    """The nodes of the flow that starts at sid: the ones bpmnlib.reachable finds, and every node inside a
    subprocess among them, which reachable does not enter."""
    steps = set(bpmnlib.reachable(M, sid))
    subs = {n for n in steps if bpmnlib.local(M["nodes"][n]["el"].tag) == "subProcess"}

    def inside(c):
        while c is not None:
            if c in subs:
                return True
            c = M["containers"].get(c, {}).get("parent")
        return False
    return steps | {n for n, v in M["nodes"].items() if inside(v["container"])}


def flow_starts(groups, people):
    """Every top-level start event of the L1 files -> {(code, id): info}: rel, name, kind (timer,
    conditional, message, none, …), whether its pool is a people pool, whether a message flow reaches
    it, the data stores it names (association, or its documentation naming a data store of the run)
    and, for a start that begins a flow, the data stores its flow writes and the ones it reads (those its
    start names, and those a step of it has a data input association from)."""
    out_all = {}
    every = {nm for fs in groups.values() for f in fs for nm in store_names(f.root).values() if nm}
    for code, fs in groups.items():
        for f in fs:
            M, names = f.M, store_names(f.root)
            pool_people = frozenset(people) | bpmnlib.people_pools(f.root)
            out, inp = {}, {}
            for _, s, t, kind in M["assocs"]:
                if kind == "out" and t in names:
                    out.setdefault(s, set()).add(names[t])
                elif kind == "in" and s in names:
                    inp.setdefault(t, set()).add(names[s])
            reached = {mf.get("targetRef") for mf in M["mflows"]}
            flows = {sid for sid, _ in bpmnlib.start_events(f.root)}
            for sid in bpmnlib.top_starts(M):
                el = M["nodes"][sid]["el"]
                defs = [bpmnlib.local(x.tag) for x in el if bpmnlib.local(x.tag).endswith("EventDefinition")]
                named = set(out.get(sid, set())) | inp.get(sid, set())
                doc = norm(bpmnlib.doc_text(el))
                named |= {nm for nm in every if re.search(r"(?<!\w)%s(?!\w)" % re.escape(nm), doc)}
                kinds = {d[:-len("EventDefinition")] for d in defs}
                steps = flow_steps(M, sid) if sid in flows else set()
                out_all[(code, sid)] = {
                    "rel": f.rel, "name": el.get("name") or sid, "named": named, "kinds": kinds or {"none"},
                    "kind": defs[0][:-len("EventDefinition")] if defs else "none",
                    "people": bpmnlib.is_people(bpmnlib.pool_of(M, sid), pool_people), "reached": sid in reached,
                    "writes": set().union(*[out.get(n, set()) for n in steps if n != sid]) if sid in flows else None,
                    "reads": named.union(*[inp.get(n, set()) for n in steps]) if sid in flows else None}
    return out_all


def check_data_stores(fs, R):
    """A flow that starts on a timer or a condition and reads a data store needs another flow of the run
    that fills that store; otherwise the reader cannot tell where the work it picks up comes from."""
    writes = [(c, v["rel"], s, v["writes"]) for (c, s), v in fs.items() if v["writes"] is not None]
    starts = [(c, v["rel"], s, v["name"], v["named"]) for (c, s), v in fs.items() if v["kinds"] & {"timer", "conditional"}]
    for code, rel, sid, name, named in starts:
        for x in sorted(named):
            if not any(x in w for c, r, s, w in writes if (r, s) != (rel, sid)):
                R.warn(rel, "%s (%s) starts on a timer or condition and picks up data store %r, but no other flow writes "
                       "it: draw the flow that fills it (a data output association to a data store of that name) "
                       "(bpmn-rules.md §2)" % (sid, name, x))


def l0_predecessors(M, nid):
    """The call activities right before node nid on the L0 process, walking back over sequence flows
    through gateways and intermediate events (a boundary event stands for its host), and whether a
    start event is reached that way."""
    ins = {}
    for f in M["flows"]:
        ins.setdefault(f["el"].get("targetRef"), []).append(f["el"].get("sourceRef"))
    preds, from_start, seen, todo = [], False, set(), list(ins.get(nid, []))
    while todo:
        n = todo.pop(0)
        if n in seen or n not in M["nodes"]:
            continue
        seen.add(n)
        el = M["nodes"][n]["el"]
        t = bpmnlib.local(el.tag)
        if t == "boundaryEvent":
            n, el = el.get("attachedToRef"), M["nodes"].get(el.get("attachedToRef"), {}).get("el")
            t = bpmnlib.local(el.tag) if el is not None else ""
        if t == "callActivity":
            if n not in preds:
                preds.append(n)
        elif t == "startEvent":
            from_start = True
        else:
            todo.extend(ins.get(n, []))
    return preds, from_start


def check_l0_links(ob, fs, R):
    """L0-a / L0-b (bpmn-rules.md §4): two separate flows meet only through data (§2), so a sequence path
    A → B on L0 says that B goes on with A's case when the flow B calls reads a data store that flow A
    writes (its start names it, or one of its steps has a data input association from it); a data store
    drawn on L0 is written by the flow of each step with an association to it and read by the flow of
    each step with an association from it; and a step whose called start reacts to a data store shows
    on L0 the step that fills it."""
    M, rel = ob.M, ob.rel

    def target(nid):
        m = CALLED_RE.fullmatch((M["nodes"][nid]["el"].get("calledElement") or "").strip())
        v = fs.get((m.group(1) or "", m.group(2))) if m else None
        return v if v is not None and v["writes"] is not None else None   # not a flow start: left to check_called_elements

    def label(nid):
        return M["nodes"][nid]["el"].get("name") or nid

    l0_names, l0_in, l0_writers, said = store_names(ob.root), {}, {}, set()
    for _, s, t, kind in M["assocs"]:
        step, sto = (s, t) if kind == "out" else (t, s)
        if sto not in l0_names or step not in M["nodes"]:
            continue
        x = l0_names[sto]
        if (step, x, kind) in said:
            continue
        said.add((step, x, kind))
        if bpmnlib.local(M["nodes"][step]["el"].tag) != "callActivity":
            R.warn(rel, "%s (%s) %s data store %r on L0, but it is not a step: on L0 a data store is written and read by "
                   "the call activities whose flows write and read it (bpmn-rules.md §4, L0-a)"
                   % (step, label(step), "writes" if kind == "out" else "reads", x))
            continue
        v = target(step)
        if kind == "in":
            l0_in.setdefault(step, set()).add(x)
        if v is None:
            continue
        if kind == "out" and x not in v["writes"]:
            R.warn(rel, "%s (%s) writes data store %r on L0, but the flow it calls (%s) has no data output association "
                   "to a data store of that name: draw it in the L1 flow where the step writes it, or take the line "
                   "off L0 (bpmn-rules.md §4, L0-a)" % (step, label(step), x, v["name"]))
        elif kind == "out":
            l0_writers.setdefault(x, set()).add(step)
        elif x not in v["reads"]:
            R.warn(rel, "%s (%s) reads data store %r on L0, but the flow it calls (%s) reads no data store of that name: "
                   "give the L1 step that uses it a data input association from it (a conditional or timer start names "
                   "it only when the data starts the flow), or take the line off L0 (bpmn-rules.md §4, L0-a)"
                   % (step, label(step), x, v["name"]))

    for nid, nv in M["nodes"].items():
        if bpmnlib.local(nv["el"].tag) != "callActivity":
            continue
        b = target(nid)
        if b is None:
            continue
        preds, from_start = l0_predecessors(M, nid)
        preds = [p for p in preds if p != nid]     # a loop back to the step itself links no two flows
        bname = label(nid)
        for p in preds:
            a = target(p)
            if a is None or b["reads"] & a["writes"]:
                continue
            aname = label(p)
            R.warn(rel, "%s (%s) → %s (%s): a path on L0 (a sequence flow, or a boundary event's) means %s goes on with the case of %s, but the flow it "
                   "calls (%s) reads no data store that the flow of %s writes, neither at its start (a %s start) nor at a step "
                   "with a data input association. Independent: give it its own start event, of the type of its trigger. "
                   "Started by a person and using what %s made: give the L1 step that uses it a data input association "
                   "from that data store, and keep the start as it is. Born from one result of %s and its L1 start "
                   "already a timer or conditional start: route on that result with a gateway, and let the start name "
                   "the data store. Never turn a none start into a conditional start to make the link hold (bpmn-rules.md §4, L0-a)"
                   % (p, aname, nid, bname, bname, aname, b["name"], aname, b["kind"], aname, aname))
        if not preds and from_start and b["named"] and b["kinds"] <= {"none", "conditional"}:
            shown = {x for x in l0_in.get(nid, set()) if l0_writers.get(x, set()) - {nid}}
            missing = sorted(b["named"] - shown)   # a store L0 draws as its input, with another step that writes it
            if missing:
                R.warn(rel, "%s (%s) follows a start event of L0, but the start it calls (%s) picks up data store %s: show on "
                       "L0 where it comes from: a sequence flow from the branch of the step whose result gives rise to it, "
                       "or, when a set-up step writes it, that store on L0 with a data output association from the set-up "
                       "step and a data input association to this one (bpmn-rules.md §4, L0-b)"
                       % (nid, bname, b["name"], ", ".join(repr(x) for x in missing)))


def check_file(f, R, l1):
    """One flow per file (L1 only: an L0 has one start event per independent chain), unless the BA chose one
    file for several flows (<ctx:flow flows="many"/>), and a collaboration with a name and one to three
    sentences of documentation. The store's own overview needs no documentation: the BA summary that reads
    it is the change's L0."""
    if l1:
        starts = bpmnlib.start_events(f.root)
        many = bpmnlib.holds_many_flows(f.root)
        if len(starts) > 1 and not many:
            R.warn(f.rel, "holds %d flows (%s): one flow per file — split it into one file per start event, keeping the "
                   "element ids, or mark it <ctx:flow level=\"L1\" flows=\"many\"/> when the BA chose one file for "
                   "them (bpmn-rules.md §2)" % (len(starts), ", ".join(i for i, _ in starts)))
        elif many and len(starts) == 1:
            R.warn(f.rel, "is marked flows=\"many\" but holds one flow: drop the mark (bpmn-rules.md §2)")
        elif not starts:
            R.warn(f.rel, "has no flow: every top-level start event is reached by a message flow, or there is none; a flow "
                   "file starts at a start event that no message flow reaches (bpmn-rules.md §2)")
    collab = f.root.find(bpmnlib.B + "collaboration")
    if collab is None:
        return                                  # bpmnlib.check reports the missing collaboration as an error
    if not (collab.get("name") or "").strip():
        R.warn(f.rel, "the collaboration has no name: name it after the capability this flow gives the business "
               "(<bpmn:collaboration name=\"…\">) (bpmn-rules.md §2)")
    desc = bpmnlib.flow_description(f.root)
    if f.store_l0:
        return
    if not desc:
        R.warn(f.rel, "the collaboration has no <bpmn:documentation>: write what the flow does in one to three "
               "sentences, as its first child (bpmn-rules.md §2)")
    elif sentences(desc) > 3:
        R.warn(f.rel, "the collaboration's documentation has %d sentences; keep one to three (bpmn-rules.md §2)"
               % sentences(desc))


def element_ids(M):
    """The ids kept unique in a domain: flow nodes, data, sequence flows, message flows."""
    ids = list(M["nodes"]) + list(M["data"]) + [x["el"].get("id") for x in M["flows"]] + [m.get("id") for m in M["mflows"]]
    return list(dict.fromkeys(i for i in ids if i))


def check_ids(groups, R):
    """Element ids are unique across the L1 files of one domain group, so `<CODE>#<id>` (or `<id>`
    without a domain) lands on one element. Two groups may share an id."""
    for code, fs in groups.items():
        owner = {}
        for f in fs:
            for nid in element_ids(f.M):
                if nid in owner:
                    R.err(f.rel, "element id %s is also used in %s: ids are unique across the files of %s, so a link "
                          "%s lands on one element; give one of them a new id (bpmn-rules.md §2)"
                          % (nid, owner[nid], "domain %s" % code if code else "the run, which has no domain",
                             "%s#%s" % (code, nid) if code else nid))
                else:
                    owner[nid] = f.rel


def check_lanes(groups, people, systems, R):
    """With a store: a lane of a system pool is named after a row of its System table (bpmn-rules.md §1).
    A lane named ⚠ OPEN is already a warning of bpmnlib.check."""
    for fs in groups.values():
        for f in fs:
            pool_people = frozenset(people) | bpmnlib.people_pools(f.root)
            known = {bpmnlib.nfc(s) for s in systems}
            for part in f.M["parts"].values():
                if not part.get("processRef") or bpmnlib.is_people(part, pool_people):
                    continue
                proc = next((p for p in f.root.findall(bpmnlib.B + "process") if p.get("id") == part.get("processRef")), None)
                for ln in (proc.iter(bpmnlib.B + "lane") if proc is not None else ()):
                    name = bpmnlib.nfc(ln.get("name")).strip()
                    if name.startswith(bpmnlib.OPEN_LANE) or name in known:
                        continue
                    R.warn(f.rel, "lane %s (%r) of pool %r is not a system of the store's System landscape table: name the lane "
                           "exactly as its row, or ask the Tech Lead to add the system to the store (bpmn-rules.md §1)"
                           % (ln.get("id"), name, part.get("name")))


StoreFlow = namedtuple("StoreFlow", "path ids starts")


def store_flows(store, codes, run_paths, R):
    """{code: [StoreFlow]} for the store flows of `codes`. A file that cannot be read, or is not BPMN,
    is a warning, except a file of the run itself, whose error the per-file check already gives."""
    out = {}
    for code in codes:
        for p in store.flows.get(code, []):
            try:
                root = bpmnlib.parse(p.read_text(encoding="utf-8-sig"))
            except (OSError, UnicodeDecodeError, ET.ParseError) as e:
                why = "cannot be read (%s)" % e
                root = None
            else:
                why = "is not BPMN (its root is not bpmn:definitions)" if root.tag != bpmnlib.B + "definitions" else ""
            if why:
                if bpmnlib.nfc(str(p.resolve())).lower() not in run_paths:
                    R.warn(p.as_posix(), "this store file %s, so the ids of the run's flows are not compared with it" % why)
                continue
            out.setdefault(code, []).append(StoreFlow(p, set(element_ids(bpmnlib.model(root))),
                                                      {s for s, _ in bpmnlib.start_events(root)}))
    return out


def copied_from(mine, my_starts, theirs):
    """The store flows a file is a copy of: it keeps their start event id, or at least half of their
    ids. A share below that is a coincidence or a collision, not a copy (a store has ids such as
    `SE_B` in several domains)."""
    return [s for s in theirs if (s.starts & my_starts) or (s.ids and 2 * len(mine & s.ids) >= len(s.ids))]


def check_store_domains(groups, store, R, run_paths=()):
    """With a store, so that a link `<CODE>#<id>` lands on one element of PROD:
    - an L1 `domain` is a domain whose flows the store has (`diagrams/<code>/`);
    - an L1 with a domain is a copy of a store flow of it (`copied_from`), and shares no id with any
      other store flow of that domain;
    - an L1 with no domain that is a copy of a store flow is told to set its domain.
    run_paths: the files of the run, so a broken store file in the run is not reported twice."""
    run_paths = {bpmnlib.nfc(str(Path(p).resolve())).lower() for p in run_paths}
    codes = [c for c in groups if c and c in store.flows]
    theirs = store_flows(store, set(codes) | (set(store.flows) if groups.get("") else set()), run_paths, R)
    for code, fs in groups.items():
        if code and code not in store.flows:
            for f in fs:
                R.err(f.rel, "<ctx:flow domain=\"%s\"/>: the store has no flows for domain %s (it has: %s); write the code "
                      "of the store folder diagrams/<code>/ the flow was copied from, or drop `domain` on a new flow "
                      "(bpmn-rules.md §2)" % (code, code, ", ".join(sorted(store.flows)) or "none"))
            continue
        for f in fs:
            mine = set(element_ids(f.M))
            my_starts = {s for s, _ in bpmnlib.start_events(f.root)}
            if not code:
                for c in sorted(theirs):
                    for s in copied_from(mine, my_starts, theirs[c]):
                        R.warn(f.rel, "looks like a copy of store flow %s (keeps %d of its %d ids%s) but has no domain: "
                               "set <ctx:flow level=\"L1\" domain=\"%s\"/> so the ids link to PROD; if it is a new flow, "
                               "give its elements new ids (bpmn-rules.md §2)"
                               % (s.path.as_posix(), len(mine & s.ids), len(s.ids),
                                  ", its start event" if s.starts & my_starts else "", c))
                continue
            sources = copied_from(mine, my_starts, theirs.get(code, []))
            if not sources:
                hit = sorted(mine & set().union(*(s.ids for s in theirs.get(code, []))))
                R.warn(f.rel, "has domain %s but is a copy of no store flow of %s (it keeps no start event id and under "
                       "half of the ids of each)%s: a flow copied from the store keeps its ids; a new flow has no "
                       "domain (bpmn-rules.md §2)" % (code, code, "; it shares id(s) %s with them" % ", ".join(hit)
                                                      if hit else ""))
                continue
            for s in theirs.get(code, []):
                hit = sorted(mine & s.ids)
                if not hit or s in sources:
                    continue
                R.warn(f.rel, "id(s) %s are also used in store file %s of domain %s, which this file is not a copy of: "
                       "a link %s#<id> would land on two elements. A new element: give it an id no flow of %s uses. An "
                       "element taken over from that flow (a merge): keep the id and list the merge in the summary "
                       "(bpmn-rules.md §2)" % (", ".join(hit), s.path.as_posix(), code, code, code))


def check_run(files, R, store=None, run_paths=()):
    """Run every check across the files of one run. files: FlowFile per file (M from bpmnlib.check;
    None when that check could not read it); store: a storeinfo.Store or None; run_paths: every file
    given to the run, read or not (see check_store_domains)."""
    people = store.people if store is not None else frozenset()
    groups, l0s = split_run(files, R)
    for f in bpmn_sources(groups, ()):
        check_file(f, R, l1=True)
    for f in l0s:
        check_file(f, R, l1=False)
        check_l0_steps(f, R)
    check_ids(groups, R)
    check_called_elements(groups, l0s, R)
    check_throw_ends(groups, l0s, R)
    fs = flow_starts(groups, people)
    check_data_stores(fs, R)
    for f in l0s:
        check_l0_links(f, fs, R)
    if store is not None and store.systems:
        check_lanes(groups, people, store.systems, R)
    if store is not None:
        check_store_domains(groups, store, R, run_paths or [f.rel for f in files])
