"""Calls tables: diagrams/<code>/<flow>.calls.md lists every call of one flow in the order the code
makes them, and its sequence is drawn from it. This module reads the Call cell, turns a table into the rows
svglib.draw_rows draws (a called flow opened in a frame), and checks the tables."""
import re

import bpmnlib
import contracts
import svglib

TP_CALL_RE = re.compile(r"(TP-\d+)(?:\s+\((read|write|response)\))?(?:\s+via\s+([^→]+?))?(?:\s*→\s*(\w+)#([\w.-]+))?")
FLOW_RE = re.compile(r"→\s*(\w+)#([\w.-]+)")


def parse_call(cell: str):
    """The Call cell as {kind: call | reply | start_reply | flow | self, tp, mode, via, code, start, system}, or
    None when it is none of the forms of output-contract.md "Calls tables". A `call` with a code opens that
    flow; `flow` is the same with no call behind it."""
    cell = " ".join(cell.split())
    out = {"kind": "", "tp": "", "mode": "", "via": [], "code": "", "start": "", "system": ""}
    if cell == "start (response)":
        return dict(out, kind="start_reply")
    m = FLOW_RE.fullmatch(cell)
    if m:
        return dict(out, kind="flow", code=m[1], start=m[2])
    m = re.fullmatch(r"self\s+(\S.*)", cell)
    if m:
        return dict(out, kind="self", system=m[1].strip())
    m = TP_CALL_RE.fullmatch(cell)
    if not m:
        return None
    via = [x.strip() for x in m[3].split(",")] if m[3] else []
    if m[2] == "response":
        return None if via or m[4] else dict(out, kind="reply", tp=m[1])
    if not all(via):
        return None
    return dict(out, kind="call", tp=m[1], mode=m[2] or "", via=via, code=m[4] or "", start=m[5] or "")


def index(store, A):
    """What the checks and the views need of the calls tables, once the domains and their BPMN are read:
    A["calls"], A["call_tps"] {TPs a table shows: named, or the touchpoint of a hop of a `via`}, A["call_hops"] {the two
    ends of each hop of a `via`}, A["flow_at"] {"CODE#start": {code, rel, name}}."""
    A["calls"] = store.get("calls") or {}
    A["call_tps"], hops = set(), set()
    for c in A["calls"].values():
        for r in c["rows"]:
            call = parse_call(r["call"])
            if call and call["tp"]:
                A["call_tps"].add(call["tp"])
                hops |= set(_hops(A, call)) if call["via"] else set()
    A["call_tps"] |= {tp for tp, t in A["tps"].items() if (t["from"], t["to"]) in hops}
    A["call_hops"] = {frozenset(p) for p in hops}
    A["flow_at"] = {}
    for code, b in A["bpmn"].items():
        for f in b["files"]:
            for sid, name in f["flows"]:
                A["flow_at"]["%s#%s" % (code, sid)] = {"code": code, "rel": f["rel"], "name": bpmnlib.flow_name(f["root"]) or name}


DB_KINDS = {"table", "view", "procedure", "function"}


def databases(A):
    """The systems that are databases: every Contract they provide is a Table, View, Procedure, Function or
    Email (a database can send mail), and one of them is no Email."""
    kinds = {}
    for c in A["cts"].values():
        kinds.setdefault(c["provider"].strip(), set()).add(c["kind"].strip().lower())
    return {name for name, ks in kinds.items() if name and ks & DB_KINDS and ks <= DB_KINDS | {"email"}}


def file_of(A, rel):
    """(domain code, parsed BPMN file) of a flow file, or (None, None)."""
    return next(((code, f) for code, b in A["bpmn"].items() for f in b["files"] if f["rel"] == rel), (None, None))


def rows(A, code, rel):
    """The rows svglib.draw_rows draws for the calls table beside `rel`, with the flows it opens unfolded.
    Each row also carries dom and source. Rows the checks refuse (an unknown TP, a loop of flows) are left out."""
    out = []
    here = ["%s#%s" % (code, sid) for sid, _ in (file_of(A, rel)[1] or {"flows": []})["flows"]]
    _build(A, code, rel, out, (), None, here)
    answered = set()
    for r in reversed(out):
        if r["kind"] == "answer":
            r["final"] = not set(r["ofs"]) <= answered
            answered |= set(r["ofs"])
    for i, r in enumerate(out):
        if r["kind"] == "call":
            r["explicit"] = i in answered
    return out


def _start(table):
    """(index of the start row, index after its group of callers) of a table's rows, or (None, 0)."""
    begin = next((i for i, (r, _) in enumerate(table) if r["runs"] == "start"), None)
    if begin is None:
        return None, 0
    after = begin + 1
    while after < len(table) and table[after][0]["runs"] == "or":
        after += 1
    return begin, after


def _lanes(root, M):
    """Node id -> the name of its innermost lane; a node inside a subprocess takes the subprocess's lane."""
    own = {}
    for ln in root.iter(bpmnlib.B + "lane"):   # document order: a child lane overwrites its parent
        for r in ln.findall(bpmnlib.B + "flowNodeRef"):
            own[(r.text or "").strip()] = (ln.get("name") or ln.get("id") or "").strip()

    def lane(n):
        while n not in own:
            c = M["nodes"].get(n, {}).get("container")
            if c is None or c not in M["nodes"]:   # a pool's process: no lane
                return None
            n = c
        return own[n]
    return lane


def _build(A, code, rel, out, outer, opener, trail):
    """Append the rows of one table. outer: the boxes it is opened in; opener: the calls (a chain of hops) its
    `start (response)` answers, None for the flow the picture is of; trail: the flows being opened."""
    # plain text on the picture and in its panel: a code in backticks is written as the store writes it
    table = [(dict(r, what=r["what"].replace("`", ""), when=r["when"].replace("`", "")), parse_call(r["call"])) for r in A["calls"][rel]["rows"]]
    _, f = file_of(A, rel)
    nodes = f["M"]["nodes"] if f else {}
    lane = _lanes(f["root"], f["M"]) if f else (lambda n: None)
    child = opener is not None
    begin, after_start = _start(table)
    starts, last, strand = [], {}, None   # chains of the start group; TP -> its last chain; the open background box
    group, n = None, 0
    for i, (r, c) in enumerate(table):
        if child and begin is not None and i < after_start:
            continue   # the caller is in the parent's table, and so is what it did before calling
        if r["runs"] == "background":
            strand = ("bg", len(out), "", "", 0) if r["new"] or not strand else strand
        elif r["runs"] not in ("or", "end"):
            strand = None
        boxes = outer + ((strand,) if strand else ())
        if r["runs"] == "or" and group:
            n += 1
        else:
            group = ("alt", len(out)) if i + 1 < len(table) and table[i + 1][0]["runs"] == "or" else None
            n = 0
        if group:
            boxes += (group + (r["when"], "", n),)
        if c is None:
            continue
        el = r["step"] if r["step"] in nodes else ""
        base = {"el": el, "name": (nodes[el]["el"].get("name") or el) if el else "", "dom": code, "source": r["source"], "runs": r["runs"],
                "what": r["what"], "when": r["when"], "stop": r["runs"] == "end", "frames": boxes, "tp": c["tp"]}

        def step(system):
            out.append(dict(base, kind="call", t=_inside(system), self=True, noret=False, reads=False, start=False))

        def answer(*chains):
            """The callers who came over the same hops hear back on one arrow a hop, the hop nearest the provider first."""
            for k in reversed(range(len(chains[0]) if chains else 0)):
                last_hop = k == len(chains[0]) - 1
                ofs = tuple(ch[k] for ch in chains if not svglib.loops(out[ch[k]]))
                if ofs:
                    more = base if last_hop else dict(base, what="", when="", stop=False)
                    out.append(dict(more, kind="answer", ofs=ofs, tp=out[ofs[0]]["tp"], final=False))
                elif last_hop and (r["what"] or r["when"] or base["stop"]):   # it called itself: no line goes anywhere
                    step(out[chains[0][k]]["t"]["to"])

        chain = None
        if c["kind"] == "self":
            step(c["system"])
        elif c["kind"] == "reply":
            answer(last.get(c["tp"], []))
        elif c["kind"] == "start_reply":
            if opener:
                answer(opener)
            elif child:   # nobody called: the answer is dropped, but not the fact that the flow ends here
                at = A["tps"][table[begin][1]["tp"]]["to"] if begin is not None and table[begin][1] and table[begin][1]["tp"] in A["tps"] else _actor(
                    out[-1] if out else None, out)
                if base["stop"] and at:
                    step(at)
            else:
                same = {}
                for ch in starts:
                    same.setdefault(tuple(out[k]["t"]["to"] for k in ch), []).append(ch)
                for chains in same.values():
                    answer(*chains)
        elif c["kind"] == "call":
            t = A["tps"].get(c["tp"])
            if not t:
                continue
            t = contracts.seq_cells(t, A["cts"].get(t.get("Contract", "").strip()))
            chain, hops = [], [t["from"]] + c["via"] + [t["to"]]
            for k, (a, b) in enumerate(zip(hops, hops[1:])):
                chain.append(len(out))
                out.append(dict(base, kind="call", t=dict(t, **{"from": a, "to": b}), when="" if k else r["when"], stop=base["stop"] and not k,
                                self=False, noret=c["mode"] == "write", reads=c["mode"] == "read" or (not c["mode"] and bool(t["reads"])),
                                start=begin is not None and begin <= i < after_start))
            last[c["tp"]] = chain
            if begin is not None and begin <= i < after_start:
                starts.append(chain)
        if not c["code"]:
            continue
        key = "%s#%s" % (c["code"], c["start"])
        flow = A["flow_at"].get(key)
        if not flow or key in trail:
            continue
        said = (r["what"], "" if group else r["when"], base["stop"])   # no arrow says it when no call opens the flow
        size, tabled = len(out), flow["rel"] in A["calls"]
        boxes += (("flow", size, flow["name"], key if tabled else "", said if not chain and any(said) else 0),)   # no table: nothing to open
        if tabled:
            _build(A, flow["code"], flow["rel"], out, boxes, chain or [], trail + [key])
        if not tabled or (not chain and len(out) == size):
            prev = out[-1] if out else None
            at = out[chain[-1]]["t"]["to"] if chain else (lane(el) if el else None) or _actor(prev, out)
            if at:
                out.append(dict(base, kind="flow", at=at, frames=boxes, what="", when="", note=svglib.NO_STEP if tabled else svglib.NO_TABLE))


def _inside(system):
    """The touchpoint cells of a step a system takes by itself."""
    return {"from": system, "to": system, "Business message": "", "API / RPC / procedure": "", "Fields received": "", "Contract": ""}


def _actor(r, out):
    """The system at work after row r: who called, answered or opened a flow there."""
    if r is None:
        return None
    if r["kind"] == "flow":
        return r["at"]
    if r["kind"] == "answer":
        return out[r["ofs"][0]]["t"]["to"]
    return r["t"]["to" if r["start"] else "from"]   # after the call that starts the flow, its callee works


# --------------------------------------------------------------------------- checks
RUNS = ("start", "then", "or", "background", "end")
SAME_RE = re.compile(r"^(như (trên|dòng trên)|same as above|as above|ditto|idem)\W*$", re.I)
SR_RE = re.compile(r"\b[A-Z][A-Z0-9]*-SR\d+\b")
SHOWN = 5


def _groups(table):
    """Row index -> the indexes of its group of alternatives (a row and the `or` rows under it)."""
    out, cur = {}, []
    for i, r in enumerate(table):
        if r["runs"] != "or":
            cur = []
        cur.append(i)
        out[i] = cur
    return out


def _strands(table):
    """Row index -> its strand: 0 for the rows that run in order, a number of its own for each background run."""
    out, cur, n = [], 0, 0
    for r in table:
        if r["runs"] == "background":
            if not cur or r["new"]:
                n += 1
                cur = n
        elif r["runs"] not in ("or", "end"):
            cur = 0
        out.append(cur)
    return out


def check(store, A, R):
    """FC1-FC7, FC9 and FC10 (checks.md "Calls tables"). FC1 is an error: the row cannot be drawn as written."""
    systems = {s["System"].strip(): s.get("Zone", "").strip() for s in (store["index"] or {"systems": []})["systems"]}
    kind_of = {i: (A["cts"].get(t.get("Contract", "").strip()) or {"kind": ""})["kind"].strip().lower() for i, t in A["tps"].items()}
    flows = {f["rel"]: (code, f) for code, b in A["bpmn"].items() for f in b["files"]}
    parsed = {rel: [(r, parse_call(r["call"])) for r in c["rows"]] for rel, c in A["calls"].items()}
    opens = {rel: [c["code"] + "#" + c["start"] for _, c in rs if c and c["code"]] for rel, rs in parsed.items()}

    def pictured(rel, seen=None):
        """The rows a flow's picture shows: its own and those of the flows it opens, less the rows of an opened
        flow up to its callers (_build leaves them out)."""
        if rel not in parsed or (seen and rel in seen):
            return []
        own = parsed[rel] if seen is None else parsed[rel][_start(parsed[rel])[1]:]
        seen = (seen or set()) | {rel}
        return own + [x for _, c in own if c and c["code"] for x in pictured(A["flow_at"].get(c["code"] + "#" + c["start"], {}).get("rel"), seen)]

    for rel, c in A["calls"].items():
        for line, msg in c["problems"]:
            R.err("%s:%d" % (c["path"], line), "FC1 " + msg)
        if rel not in flows:
            R.err(c["path"], "FC1 no flow file %s in a domain's ```bpmn block: a calls table sits beside its flow, under the same name" % rel)
            continue
        code, f = flows[rel]
        _check_rows(A, R, c["path"], f["M"]["nodes"], parsed[rel], systems, kind_of)
        _check_flow(A, R, c["path"], code, f, parsed, pictured(rel), parsed[rel])
    _check_loops(A, R, opens)
    if A["calls"]:
        _check_groups(store, A, R, parsed, kind_of)
    untold = []
    for code, b in A["bpmn"].items():
        every = [x["name"] for x in A["flow_at"].values() if x["code"] == code]
        bare = [x["name"] for x in A["flow_at"].values() if x["code"] == code and x["rel"] not in A["calls"]]
        if bare:
            untold.append("%s %d of %d" % (code, len(bare), len(every)))
    if untold:   # what is left to do, not a defect: one line, never a warning
        R.info.append("FC9 flows with no calls table, so with no sequence: " + ", ".join(untold))


def _check_rows(A, R, path, nodes, table, systems, kind_of):
    groups, strands, called, started = _groups([r for r, _ in table]), _strands([r for r, _ in table]), set(), False
    begin, after_start = _start(table)
    for i, (r, c) in enumerate(table):
        def bad(msg, line=r["line"]):
            R.err("%s:%d" % (path, line), "FC1 " + msg)
        if r["runs"] not in RUNS:
            bad("Runs %r must be one of %s, background (new)" % (r["runs"], ", ".join(RUNS)))
        elif r["runs"] == "start" and started:
            bad("a second start row: another caller of the same flow is an `or` row right under the first")
        elif r["runs"] == "or" and i == 0:
            bad("the first row cannot be `or`: it is the alternative of the row above")
        elif r["runs"] == "end" and not r["when"] and strands[i] in strands[i + 1:]:
            bad("an `end` row with rows after it needs a When: without one the rows below never run")
        started = started or r["runs"] == "start"
        if len(groups[i]) > 1 and groups[i][0] == i:
            for k in groups[i]:
                if not table[k][0]["when"]:
                    bad("every row of a group of alternatives (a row and the `or` rows under it) needs a When", table[k][0]["line"])
        if not r["source"].strip("—- ") or SAME_RE.match(r["source"].strip()):
            bad("Source is %r: write the file and function, the document or ⚠ OPEN-n of this very row" % r["source"])
        if r["step"] and r["step"] not in nodes:
            bad("Step %s is no element of the flow's BPMN (write — when the BPMN draws no such step)" % r["step"])
        if c is None:
            bad("Call %r is none of: TP-NN, TP-NN (read|write|response), TP-NN via <system>, TP-NN → CODE#start, → CODE#start, "
                "start (response), self <system>" % r["call"])
            continue
        if begin is not None and begin <= i < after_start and c["kind"] != "call":
            bad("a flow starts with a call: a start row, and each `or` caller under it, names a TP (no start row when no system calls it)")
        for s in ([c["system"]] if c["system"] else []) + c["via"]:
            if s not in systems:
                bad("%r is no row of the System table" % s)
        if c["kind"] == "self" and not r["what"]:
            bad("a self row needs a What: the step this system takes")
        if c["tp"]:
            if c["tp"] not in A["tps"]:
                old = A["retired"].get(c["tp"])
                bad("%s is %s" % (c["tp"], "retired (→ %s): name the touchpoint in use" % old["new"] if old else "no touchpoint of the store"))
            elif c["kind"] == "reply" and c["tp"] not in called:
                bad("no call of %s above this response" % c["tp"])
            elif c["kind"] == "call":
                table_kind = kind_of[c["tp"]] in ("table", "view")
                if table_kind and not c["mode"]:
                    bad("%s is a call to a table or view: say (read) or (write)" % c["tp"])
                elif c["mode"] and not table_kind:
                    bad("(%s) is for a Table or a View; the Contract of %s is %s" % (c["mode"], c["tp"], kind_of[c["tp"]] or "unknown"))
            called.add(c["tp"])
        if c["code"] and "%s#%s" % (c["code"], c["start"]) not in A["flow_at"]:
            bad("%s#%s is no flow of the store (a flow is named by its start event)" % (c["code"], c["start"]))


def _check_loops(A, R, opens):
    """One error per loop of flows that open each other."""
    at = {key: x["rel"] for key, x in A["flow_at"].items()}
    state = {}

    def visit(rel, path):
        state[rel] = 1
        for key in opens.get(rel, []):
            to = at.get(key)
            if to is None:
                continue
            if state.get(to) == 1:
                names = [A["calls"][x]["path"] for x in path[path.index(to):]] + [A["calls"][to]["path"]]
                R.err(names[0], "FC1 the flows open each other in a loop: %s" % " → ".join(names))
            elif to in opens and not state.get(to):
                visit(to, path + [to])
        state[rel] = 2

    for rel in opens:
        if not state.get(rel):
            visit(rel, [rel])


def _hops(A, c):
    """The (from, to) pairs a call is drawn as."""
    t = A["tps"].get(c["tp"])
    ends = [t["from"]] + c["via"] + [t["to"]] if t else []
    return list(zip(ends, ends[1:]))


def _check_flow(A, R, path, code, f, parsed, all_rows, table):
    """FC2, FC3, FC5, FC6 and FC10: the table against the flow's BPMN and the touchpoints it names. all_rows: the rows the
    picture shows, those of the flows it opens included."""
    M = f["M"]
    nodes = M["nodes"]
    named = {c["tp"] for _, c in all_rows if c and c["tp"]}
    passed = {p for _, c in all_rows if c and c["via"] for p in _hops(A, c)}   # a `via` shows the touchpoint of a hop too
    named |= {tp for tp, t in A["tps"].items() if (t["from"], t["to"]) in passed}
    drawn = {}
    for mf in M["mflows"]:
        for tp in re.findall(r"\bTP-\d+\b", bpmnlib.doc_text(mf)):
            drawn.setdefault(tp, mf.get("id"))
    for n, v in nodes.items():   # the text of an event or a gateway may name the way that is not taken
        if bpmnlib.local(v["el"].tag) in bpmnlib.TASKS:
            for tp in re.findall(r"\bTP-\d+\b", bpmnlib.doc_text(v["el"])):
                drawn.setdefault(tp, n)
    for tp in sorted(set(drawn) - named, key=lambda x: int(x[3:])):
        R.warn(path, "FC2 %s is on the BPMN (%s) but in no row of the table: add the call where the code makes it" % (tp, drawn[tp]))
    own = {c["code"] + "#" + c["start"] for _, c in table if c and c["code"]}
    for n, v in nodes.items():
        target = (v["el"].get("calledElement") or "").strip()
        if bpmnlib.local(v["el"].tag) == "callActivity" and target in A["flow_at"] and target not in own:
            R.warn(path, "FC3 the BPMN calls the flow %s (%s) but no row opens it: add `→ %s`, with the TP that starts it when there is one" % (
                target, n, target))
    for r, c in table:   # the call that opens a flow is the one its own table starts with
        child = parsed.get(A["flow_at"].get(c["code"] + "#" + c["start"], {}).get("rel"), []) if c and c["code"] and c["tp"] else []
        callers = [x["tp"] for _, x in child[slice(*_start(child))] if x and x["tp"]]
        if callers and c["tp"] not in callers:
            R.warn("%s:%d" % (path, r["line"]), "FC3 %s opens %s#%s, whose table starts with %s: name that call here, or add this caller there as an `or` row" % (
                c["tp"], c["code"], c["start"], ", ".join(callers)))
    # FC5: the caller of the flow hears back
    i = next((i for i, (r, _) in enumerate(table) if r["runs"] == "start"), None)
    answers = [r for r, c in table if c and c["kind"] == "start_reply"]
    if i is None and answers:
        R.warn("%s:%d" % (path, answers[0]["line"]), "FC5 start (response) answers nobody: the table has no start row")
    elif i is not None and not answers:
        for k in _groups([r for r, _ in table])[i]:
            r, c = table[k]
            if not c or c["kind"] != "call" or c["tp"] not in A["tps"]:
                continue
            t = A["tps"][c["tp"]]
            api = contracts.seq_cells(t, A["cts"].get(t.get("Contract", "").strip())).get("API / RPC / procedure", "")
            if not svglib.is_async(api) and not svglib.is_ack(api):
                R.warn("%s:%d" % (path, r["line"]), "FC5 %s waits for an answer and the table gives none: add a `start (response)` row where the code "
                       "answers, or mark the touchpoint (ack) or (async)" % c["tp"])
                break
    # FC6: a write the BPMN draws
    dbs = databases(A)
    at_step = {r["step"] for r, c in table if c and c["kind"] == "call" and c["mode"] != "read" and c["tp"] in A["tps"]
               and A["tps"][c["tp"]]["to"] in dbs}
    for n in sorted({src for _, src, to, way in M["assocs"] if way == "out" and to in M["data"]
                     and bpmnlib.local(M["data"][to]["el"].tag) == "dataStoreReference"}):
        if n not in at_step:
            R.warn(path, "FC6 the BPMN writes a data store at %s (%s) but the table has no write to a database with that Step" % (
                n, nodes[n]["el"].get("name") or n))
    # FC10: a decision the BPMN draws
    said = {s for r, c in all_rows if c and c["kind"] == "self" for s in SR_RE.findall(r["what"])}
    for n, v in nodes.items():
        if bpmnlib.local(v["el"].tag) == "businessRuleTask":
            miss = [s for s in dict.fromkeys(SR_RE.findall(bpmnlib.doc_text(v["el"]))) if s not in said]
            if miss:
                R.warn(path, "FC10 %s (%s) decides by %s on the BPMN, but no self row names it: add the step with the rule in What" % (
                    n, v["el"].get("name") or n, ", ".join(miss)))


def _check_groups(store, A, R, parsed, kind_of):
    """FC7: which tables are worth drawing (reference/_tables.md)."""
    T = store.get("tables")
    where = "reference/_tables.md"

    def table_of(tp):
        ct = A["cts"].get(A["tps"][tp].get("Contract", "").strip()) if tp in A["tps"] else None
        key = contracts.key_of(ct["operations"][0]) if ct and kind_of[tp] in ("table", "view") and ct["operations"] else None
        return key[2].strip("` ") if key else ""

    used = sorted({table_of(tp) for tp in A["tps"]} - {""})
    if not used:
        return
    if T is None:
        R.warn(where, "FC7 missing: %d table(s) have a touchpoint (%s%s) and nobody has said what they hold: write Table | Group | Why, and "
               "have the Tech Lead approve it once" % (len(used), ", ".join(used[:SHOWN]), ", …" if len(used) > SHOWN else ""))
        return
    for line, msg in T["problems"]:
        R.warn("%s:%d" % (where, line), "FC7 " + msg)
    if not re.fullmatch(r"\S.*,\s*\d{4}-\d{2}-\d{2}", T["approved"]):
        R.warn(where, "FC7 no line `Approved: <who>, YYYY-MM-DD`: the Tech Lead approves the groups once for the store")
    for name in used:
        if name not in T["rows"]:
            R.warn(where, "FC7 `%s` has a touchpoint but no group" % name)
    for rel, table in parsed.items():
        for i, (r, c) in enumerate(table):
            if not c or c["kind"] != "call":
                continue
            name = table_of(c["tp"])
            group = (T["rows"].get(name) or {}).get("group")
            at = "%s:%d" % (A["calls"][rel]["path"], r["line"])
            if group == "temp":
                R.warn(at, "FC7 `%s` is a temp table: leave its calls out" % name)
            elif group == "log" and not (i + 1 < len(table) and (table[i + 1][1] and table[i + 1][1]["kind"] == "self"
                                                                 or table[i + 1][0]["runs"] == "end" and table[i + 1][0]["when"])):
                R.warn(at, "FC7 `%s` is a log: draw a read or a write of it only when its result decides what runs next, with that self row, "
                       "or the `end` row of that result, right under it" % name)

