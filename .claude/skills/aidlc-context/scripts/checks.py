"""Contract checks for a store. Errors break the contract (build exits 1); warnings are printed.

What is checked, and why, is listed in references/checks.md. Each message names the file and
line so the fix is one jump away.
"""
import os
import re
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

import bpmnlib
import contracts
import extract
import flowcalls
import prodcfg
import sensitive
from mdhtml import slug
from store import (ANNOTATIONS, BR_HEADER, CARD_LABELS, CORE_ZONES, DOMAIN_SECTIONS, HIT_POLICIES, INDEX_SECTIONS, KDC_HEADER,
                   KDC_MARKS, LABEL_HEADER, LIFECYCLE_HEADER, GLOSSARY, LOCAL_RE, LOGICAL_FILE,
                   LOGICAL_HEADER, OPTIONAL_SECTIONS, PRODCFG_FILE, REF_RE, RELATIONS, SKIPPABLE_SECTIONS,
                   SYSTEM_HEADER, TP_HEADER, TP_PAIR_RE, TP_READS_RE, WF_HEADER, WIREFRAMES_FILE, ZONES,
                   cells, resolve, source_files)

REC_RE = re.compile(r"^(khớp|chỉ code|(lệch|chỉ tài liệu)\s*(?:→|->)\s*\[?(QĐ-\d+)\]?(?:\([^)]*\))?)$")
# a work item or Hub requirement ID: sources go in the Source column, never in the rule (RP-01)
HUB_ID_RE = re.compile(r"\b(?:SLICE-(?:[A-Z0-9]+-)*\d+|HOTFIX-\d+|BUG-\d+|DATA-MIG-\d+|CUTOVER-\d+|(?:BR|SR|REQ|US|UC|PRD)-\d+)\b")
# Windows device names: `domains/CON.md` cannot be created or indexed by git on Windows
RESERVED_CODES = {"CON", "PRN", "AUX", "NUL"} | {"%s%d" % (d, i) for d in ("COM", "LPT") for i in range(1, 10)}
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
SECRETS = [
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----", re.I), "private key"),
    # the value must hold a digit, so a Vietnamese sentence after "token:" is not taken for a secret
    (re.compile(r"(?i)\b(password|passwd|pwd|secret|api[_-]?key|(?:access[_-]?|refresh[_-]?)?token|private[_-]?key|client[_-]?secret)\b"
                r"\s*[:=]\s*['\"]?(?=[^\s'\"`|<]{0,256}\d)[^\s'\"`|<]{8,}"), "credential value"),   # bounded: linear
    (re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}"), "JWT"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key"),
    (re.compile(r"\b(?:ghp|gho|github_pat|xox[bap])_[A-Za-z0-9_]{10,}"), "access token"),
    # the scheme starts where no scheme character stands before it and is 31 characters at most, so a long
    # run of letters (SVG path data) is read in linear time
    (re.compile(r"(?<![a-z0-9+.-])[a-z][a-z0-9+.-]{0,30}://[^\s:/@]+:[^\s@/]+@"), "URL with user:password"),
]
PII_ERR = [
    (re.compile(r"(?<![\w.@-])[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "e-mail address"),
    (re.compile(r"(?<![\d+])(?:\+84|0)(?:3|5|7|8|9)\d{8}(?!\d)"), "phone number"),
]
PII_WARN = [(re.compile(r"(?<![\d.,])\d{9,19}(?![\d.,])"), "long digit run (account or ID number?)"),
            (re.compile(r"(?i)(?<!\d)\d{3}[a-z]\d{6}(?!\d)|(?<![a-z0-9])[a-z]{3}\d{7}(?!\d)"), "account-shaped value")]
# a digit run that starts with a yyyymmdd date and opens a source file name is a timestamp
# (migration `tools/migrations/20250725000000-init.sql`, `V20250725__init.sql`), not an account number
TS_RUN_RE = re.compile(r"(?:19|20)\d\d(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{4,}")
TS_FILE_RE = re.compile(r"[A-Za-z]?(\d+)[-_][\w.-]*\.(?:sql|ex|exs|go|java|kt|xml|ya?ml|json|ts|js|py|rb|php|cs)")
# config tables `| key | value | ... |` (reference/config.md, Operations): a sensitive key may show only a
# hidden value or a bare ${ENV} placeholder — a ${ENV:default} default can itself be the secret
SAFE_VALUE_RE = re.compile(r"^(\((hidden|ẩn)\)|đã che|`?\$\{[^}:]+\}`?( \(default: hidden\))?|—|-|)$")
SAFE_MAIL = re.compile(r"@(example\.(com|org|net|vn)|test\.local|localhost)$", re.I)
ALLOW_RE = re.compile(r"<!--\s*rs01-allow:\s*(.+?)\s*-->")


class Result:
    def __init__(self):
        self.errors, self.warnings, self.info = [], [], []

    def err(self, where, msg):
        self.errors.append("%s: %s" % (where, msg))

    def warn(self, where, msg):
        self.warnings.append("%s: %s" % (where, msg))


def rec_target(value):
    m = REC_RE.match(value.strip())
    if not m:
        return False, None
    return True, m.group(3)


def text_outside_code(line):
    return re.sub(r"`[^`]*`", "", line)


def norm(s):
    """Lower case, one space, Unicode NFC: an editor may write Vietnamese decomposed (NFD)."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s or "")).strip().lower()


def analyze(store, repo_paths=()):
    R = Result()
    root: Path = store["root"]
    # retired: rule and TP ids (store-wide); retired_el: BPMN element ids per domain; elements: the
    # element ids of each domain's flow files with their names (RC-14, views/id-registry.txt)
    A = {"brs": {}, "srs": {}, "cases": {}, "tps": {}, "cts": {}, "rec": {}, "bpmn": {}, "retired": {}, "retired_el": {},
         "elements": {}}

    # ------------------------------------------------------------------ index.md
    idx = store["index"]
    if idx is None:
        R.err("index.md", "missing (L0 page Overview: lead sentence, products and domains, business process, system landscape, freshness)")
    else:
        order = idx["section_order"]
        present = [t for t in order if t in INDEX_SECTIONS]
        for t in INDEX_SECTIONS:
            if t not in order:
                R.err("index.md", "missing section '## %s' (Overview: lead sentence under the H1 · %s, RP-13)"
                      % (t, " · ".join(INDEX_SECTIONS)))
        if present != [t for t in INDEX_SECTIONS if t in present]:
            R.err("index.md", "sections out of order: %s; expected %s" % (" · ".join(present), " · ".join(INDEX_SECTIONS)))
        for t in order:
            if t not in INDEX_SECTIONS:
                R.warn("index.md", "extra section '## %s' is not part of the Overview" % t)
        for ln in idx["unread_retired"]:
            R.warn("index.md:%d" % ln, "'### Retired IDs' outside '## Business process (L0)' is not read: the gone element ids "
                   "of the L0 process go under that section (RC-14)")
        if not idx["why"]:
            R.err("index.md", "no lead sentence: write one sentence, why the product exists, directly under the H1 and "
                  "before the first '##' (RP-13)")
        if "Products and domains" in order and not idx["products"]:
            R.warn("index.md", "'## Products and domains' lists no product: write one '- **name:** description' line per product (RP-13)")
        if not idx["freshness"]:
            R.err("index.md", "no Freshness table (| Repo | PROD ref | Commit | Checked on |): readers cannot tell how fresh the store is (REQ-08)")
        for f in idx["freshness"]:
            if not re.fullmatch(r"[0-9a-f]{7,40}", f.get("Commit", "").strip("` ")):
                R.err("index.md:%d" % f["line"], "Commit %r is not a git hash" % f.get("Commit"))
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", f.get("Checked on", "").strip()):
                R.err("index.md:%d" % f["line"], "Checked on %r is not YYYY-MM-DD" % f.get("Checked on"))
        if not idx["systems"]:
            R.err("index.md", "no system table (| %s |) — the System landscape is drawn from it" % " | ".join(SYSTEM_HEADER))
        listed = {d.get("Code", "").strip(): d for d in idx["domains"]}
        if not listed:
            R.err("index.md", "no domain table (| Code | Domain | Main content | Status | Last updated |)")
        for code, row in listed.items():
            if code.upper() in RESERVED_CODES:
                R.err("index.md:%d" % row["line"], "domain code %s is a Windows device name (CON, PRN, AUX, NUL, "
                      "COM1–9, LPT1–9): git on Windows cannot index domains/%s.md — pick another code" % (code, code))
                continue
            built = not row.get("Status", "").strip().lower().startswith(("not", "chưa"))
            exists = (root / "domains" / (code + ".md")).exists()
            if built and not exists:
                R.err("index.md:%d" % row["line"], "domain %s is marked built but domains/%s.md does not exist" % (code, code))
            if exists and not built:
                R.warn("index.md:%d" % row["line"], "domain %s has a page but is marked not built" % code)
        for d in store["domains"]:
            if d["code"] not in listed:
                R.err(d["path"], "domain %s is not in the domain table of index.md" % d["code"])

    systems = {s["System"] for s in (idx["systems"] if idx else [])}
    # people are pools of their own in BPMN (A3): their names are the person rows of the System table
    A["people"] = frozenset(s["System"].strip() for s in (idx["systems"] if idx else [])
                            if s.get("Zone", "").strip() == "person")

    # ------------------------------------------------------------------ pass 1: ids
    for d in store["domains"]:
        code, p = d["code"], d["path"]
        if not re.fullmatch(r"[A-Z][A-Z0-9]*", code):
            R.err(p, "file name must be the domain code in capitals (e.g. PAY.md), got %s" % code)
        elif code in RESERVED_CODES:
            R.err(p, "domain code %s is a Windows device name: git on Windows cannot index this file — pick another code" % code)
        elif code == "L0":
            R.err(p, "domain code L0 is reserved for the process of index.md (element ids L0#<id>, links #L0/…) — pick another code")
        for b in d["brs"]:
            if b["ID"] in A["brs"]:
                R.err("%s:%d" % (p, b["line"]), "BR id %s used twice" % b["ID"])
            b["domain"] = code
            A["brs"][b["ID"]] = b
        for s in d["srs"]:
            if s["id"] in A["srs"]:
                R.err("%s:%d" % (p, s["line"]), "SR id %s used twice" % s["id"])
            A["srs"][s["id"]] = s
            for r in s["rows"]:
                if r["cells"]:
                    A["cases"]["%s/%s" % (s["id"], r["cells"][0])] = s
        for t in d["tps"]:
            if t["ID"] in A["tps"]:
                R.err("%s:%d" % (p, t["line"]), "TP id %s used twice in the store (TP ids are store-wide)" % t["ID"])
            A["tps"][t["ID"]] = t
        for r in d["retired"]:
            if REF_RE.fullmatch(r["old"]):
                A["retired"][r["old"]] = r
            else:   # anything else under Retired IDs is a BPMN element id of this domain (RC-14)
                A["retired_el"].setdefault(code, {})[r["old"]] = r
    # Contracts (4.0.0): ids store-wide, written in contracts.md
    for c in (store.get("contracts") or {}).get("contracts", []):
        if not re.fullmatch(r"CT-\d+", c["id"]):
            R.err("contracts.md:%d" % c["line"], "Contract id %r must be CT-NN" % c["id"])
        if c["id"] in A["cts"]:
            R.err("contracts.md:%d" % c["line"], "Contract id %s used twice" % c["id"])
        A["cts"][c["id"]] = c
    for r in (store.get("contracts") or {}).get("retired", []):
        A["retired"][r["old"]] = r
    known = set(A["brs"]) | set(A["srs"]) | set(A["cases"]) | set(A["tps"]) | set(A["cts"])
    A["known"] = known

    # ------------------------------------------------------------------ pass 2: per domain
    for d in store["domains"]:
        check_domain(d, A, R, root, systems)
    flowcalls.index(store, A)
    for d in store["domains"]:
        check_bpmn_links(d, A, R)

    A["landscape"] = landscape_model(idx, list(A["tps"].values()), R, A["call_hops"]) if idx else None
    if idx:
        check_overview_bpmn(idx, A, R, root)
    check_called_elements(A, R)
    check_throw_ends(A, R)
    if idx and idx["systems"]:
        check_systems_in_bpmn(idx, A, R)
        check_interface_switch(idx, A, R)
    A["erd"] = erd_model(store, A, R)
    check_wireframes(store, A, R)
    check_cross_opens(root, store, R)
    cp = CodePaths(root, repo_paths) if repo_paths else None
    check_source_paths(root, cp, R)
    check_prodcfg(store, R, A)
    contracts.check_contracts(store, A, R, systems,
                              {s["System"].strip(): s.get("Zone", "").strip() for s in (idx["systems"] if idx else [])})
    flowcalls.check(store, A, R)

    # SR -> SR cycles
    graph = {sid: [p for p in s["input_from"].values() if p in A["srs"]] for sid, s in A["srs"].items()}
    state = {}

    def visit(n, path):
        state[n] = 1
        for m in graph.get(n, []):
            if state.get(m) == 1:
                cyc = path[path.index(m):] + [m] if m in path else [n, m]
                R.err("domains/%s.md" % A["srs"][n]["domain"], "SR chain has a cycle: %s" % " → ".join(cyc))
            elif not state.get(m):
                visit(m, path + [m])
        state[n] = 2

    for n in graph:
        if not state.get(n):
            visit(n, [n])

    # glossary / issues
    # The glossary is owned by BA/PM: problems are warnings, fixed through a proposed diff they approve.
    g = store["glossary"]
    if g is None:
        R.warn(GLOSSARY, "missing: propose it to BA/PM (one term, one meaning across the store, RP-05)")
    else:
        seen = {}
        if not any(c.strip(" —-") for r in g["rows"] for k, c in r.items() if k != "line"):
            R.warn(GLOSSARY, "the Terms table has no row — propose the store's business terms to BA/PM as a diff "
                   "they approve (RP-05)")
        for r in g["rows"]:
            term = r.get(g["header"][0]) if g["header"] else ""
            t = norm(term)
            if not t:
                continue
            if t in seen:
                R.warn("%s:%d" % (GLOSSARY, r["line"]), "term %r is defined twice (first at line %d): propose a fix to BA/PM (RP-05)" % (term, seen[t]))
            seen[t] = r["line"]
    iss = store["issues"]
    if iss is None:
        R.err("issues.md", "missing: gaps BA/PM find between releases are recorded here, not patched (RF-03)")
    else:
        want = ["ID", "Date", "Reported by", "Domain", "Description", "Status"]
        if iss["header"] and iss["header"] != want:
            R.err("issues.md", "header must be %s, got %s" % (" | ".join(want), " | ".join(iss["header"])))
        seen, open_n = set(), 0
        for r in iss["rows"]:
            if not re.fullmatch(r"ISS-\d+", r.get("ID", "")):
                R.err("issues.md:%d" % r["line"], "issue id %r must be ISS-NN" % r.get("ID"))
            if r.get("ID") in seen:
                R.err("issues.md:%d" % r["line"], "issue id %s used twice" % r.get("ID"))
            seen.add(r.get("ID"))
            st = r.get("Status", "").strip().lower()
            if st.startswith(("open", "mở")):
                open_n += 1
            elif not st.startswith(("resolved", "đã xử lý", "closed", "đóng", "rejected", "từ chối")):
                R.warn("issues.md:%d" % r["line"], "status %r is neither open nor resolved" % r.get("Status"))
        A["open_issues"] = open_n
        if open_n:
            R.info.append("issues.md: %d open issue(s) — the next update handles them (RF-03)" % open_n)

    for rel, part in (("reference/config.md", store.get("cfgref")), ("reference/error-codes.md", store.get("errors"))):
        for ln, msg in (part or {}).get("problems", []):
            R.err("%s:%d" % (rel, ln), msg)
    for where, msg in (store.get("datamodel") or {}).get("problems", []):
        R.err(where, msg)
    declared = {r["key"] for rs in ((store.get("cfgref") or {}).get("repos") or {}).values() for r in rs}
    scan_sensitive(root, R, declared)
    check_extracted(root, R)
    return R, A


def landscape_model(idx, tps, R, hops=frozenset()):
    """Boxes and lines of the System landscape (RP-16). One box per system row (4.1.0: core rows are no
    longer folded into one product box); a line joins two boxes, from the touchpoints between them and
    from the label table. hops: pairs of systems a calls table passes between (`via`), which no touchpoint joins."""
    W = "index.md"
    if idx["system_header"]:
        ln, header = idx["system_header"]
        if header != SYSTEM_HEADER:
            R.err("%s:%d" % (W, ln), "system table header must be %s, got %s (Zone puts the box in its zone of the "
                  "landscape, RP-16)" % (" | ".join(SYSTEM_HEADER), " | ".join(header)))
    nodes, node_of = {}, {}
    core = [s for s in idx["systems"] if s.get("Zone", "").strip() in CORE_ZONES]
    product = idx["product"]
    for s in idx["systems"]:
        w = "%s:%d" % (W, s["line"])
        name, zone = s["System"].strip(), s.get("Zone", "").strip()
        if zone not in ZONES:
            R.err(w, "%s: Zone %r must be one of %s" % (name, zone, " · ".join(ZONES)))
            continue
        if name in node_of:
            R.err(w, "%s is listed twice in the system table" % name)
            continue
        node_of[name] = name
        st = s.get("Status", "").strip().lower()
        nodes[name] = {"name": name, "zone": zone, "role": s.get("Role", ""),
                       "retired": st.startswith(("retired", "đã ngừng", "ngừng")), "line": s["line"]}
    if idx["systems"] and not core:
        R.err(W, "no system has Zone core or core-module: the systems the project built are the core of the "
              "landscape (output-contract §2)")
    if idx["label_header"] and idx["label_header"][1] != LABEL_HEADER:
        R.err("%s:%d" % (W, idx["label_header"][0]), "label table header must be %s" % " | ".join(LABEL_HEADER))
    edges = {}

    def edge(a, b):
        key = tuple(sorted((a, b)))
        if key not in edges:
            edges[key] = {"a": a, "b": b, "tps": [], "label": None, "line": None}
        return edges[key]
    for t in tps:
        a, b = node_of.get(t["from"]), node_of.get(t["to"])
        if a and b and a != b:
            edge(a, b)["tps"].append(t)
    for r in idx["labels"]:
        w = "%s:%d" % (W, r["line"])
        frm, to = r.get("From", "").strip(), r.get("To", "").strip()
        bad = [x for x in (frm, to) if x not in node_of]
        if bad:
            R.err(w, "label row names %s, which is not in the system table" % " and ".join(repr(x) for x in bad))
            continue
        a, b = node_of[frm], node_of[to]
        if a == b:
            R.err(w, "label row %s → %s: both are drawn in the same box (%s); a line needs two boxes" % (frm, to, a))
            continue
        e = edge(a, b)
        if e["label"] is not None:
            R.err(w, "label row for %s – %s repeats line %d: one label per pair of boxes" % (a, b, e["line"]))
            continue
        e["label"], e["line"] = r.get("Label", "").strip(), r["line"]
        if not e["tps"]:
            e["a"], e["b"] = a, b
        if not e["label"]:
            R.err(w, "label row for %s – %s has no Label" % (a, b))
    for e in edges.values():
        people = [x for x in (e["a"], e["b"]) if nodes.get(x, {}).get("zone") == "person"]
        if e["tps"]:
            fwd = sum(1 for t in e["tps"] if node_of[t["from"]] == e["a"])
            if fwd < len(e["tps"]) - fwd:
                e["a"], e["b"] = e["b"], e["a"]
            e["both"] = any(node_of[t["from"]] == e["b"] for t in e["tps"]) and any(node_of[t["from"]] == e["a"] for t in e["tps"])
            e["dashed"] = all(t["reads"] for t in e["tps"])
            if e["label"] is None:
                msg = ("%s – %s: %d touchpoint(s) (%s) but no row in the label table (| From | To | Label |); the "
                       "landscape line needs a label the Tech Lead approves (RP-16)" % (e["a"], e["b"], len(e["tps"]),
                                                                                 ", ".join(t["ID"] for t in e["tps"])))
                if any(nodes.get(x, {}).get("zone") in CORE_ZONES for x in (e["a"], e["b"])):
                    # a 4.0 store folded the core rows into one box, so its label rows do not cover the
                    # lines between core systems yet: a warning, so it still builds
                    R.warn(W, msg + "; the line shows only its number of touchpoints")
                else:
                    R.err(W, msg)
        else:
            e["both"], e["dashed"] = False, False
            if not people and e["label"] is not None and frozenset((e["a"], e["b"])) not in hops:
                R.warn("%s:%d" % (W, e["line"]), "%s – %s: no touchpoint between them; the line comes from the label only"
                       % (e["a"], e["b"]))
    for a, b in sorted(tuple(sorted(p)) for p in hops if len(p) == 2):
        if a in node_of and b in node_of and (a, b) not in edges:
            R.warn(W, "%s – %s: calls pass between them (`via` in a calls table) but no row in the label table, so the landscape "
                   "has no line for them" % (a, b))
    for n in nodes.values():
        if n["zone"] == "person" and not any(n["name"] in (e["a"], e["b"]) for e in edges.values()):
            R.warn("%s:%d" % (W, n["line"]), "person %s has no line: add a label row to the system they use" % n["name"])
        elif n["zone"] != "person" and not any(n["name"] in (e["a"], e["b"]) for e in edges.values()):
            R.warn("%s:%d" % (W, n["line"]), "W7 %s is the end of no label row, so the landscape draws it with no line — "
                   "add the label row of its touchpoints, or drop the system if nothing calls it" % n["name"])
    return {"nodes": list(nodes.values()), "edges": [e for e in edges.values() if e["label"] is not None or e["tps"]],
            "node_of": node_of, "product": product}


def check_overview_bpmn(idx, A, R, root):
    if not idx["bpmn_ref"]:
        if "Business process (L0)" in idx["sections"]:
            R.err("index.md", "Business process (L0): no ```bpmn block naming diagrams/overview.bpmn (RP-13)")
        return
    rel = resolve("index.md", idx["bpmn_ref"])
    f = root / rel
    if not f.exists():
        R.err("index.md", "Business process (L0): %s does not exist" % rel)
        return
    try:
        broot = ET.fromstring(f.read_text(encoding="utf-8"))
    except ET.ParseError as e:
        R.err(rel, "not valid XML: %s" % e)
        return
    M = bpmnlib.check(rel, broot, R.errors, R.warnings, A["known"], A["people"], l0=True)
    if M is None:
        return
    A["overview_bpmn"] = {"rel": rel, "root": broot, "text": f.read_text(encoding="utf-8"), "M": M}
    # the L0 ids too: a link #L0/process/<id> must not break silently (RC-14); gone ones go under
    # '### Retired IDs' of Business process (L0) in index.md
    A["retired_el"]["L0"] = {r["old"]: r for r in idx.get("retired", [])}
    ids = list(M["nodes"]) + list(M["data"]) + [m.get("id") for m in M["mflows"]]
    register_elements("L0", "index.md", [M], {i: rel for i in ids}, A, R)
    for nid, v in M["nodes"].items():
        t = bpmnlib.local(v["el"].tag)
        if t in bpmnlib.TASKS and t != "callActivity":
            R.warn(rel, "%s (%s) is a %s; a step of the L0 process is a call activity into a domain (RP-13)"
                   % (nid, v["el"].get("name"), t))
        if t == "callActivity" and not v["el"].get("calledElement"):
            R.err(rel, "call activity %s (%s) has no calledElement; write <CODE>#<Id> of the domain step it opens"
                  % (nid, v["el"].get("name")))


def bpmn_sources(A):
    """(rel, root, M) of every BPMN in the store: the flow files of each domain, then the L0 process."""
    out = [(f["rel"], f["root"], f["M"]) for b in A["bpmn"].values() for f in b["files"]]
    if A.get("overview_bpmn"):
        ob = A["overview_bpmn"]
        out.append((ob["rel"], ob["root"], ob["M"]))
    return out


CALLED_RE = re.compile(r"([A-Z][A-Z0-9]*)#([\w.-]+)")


def check_called_elements(A, R):
    """calledElement `<CODE>#<Id>` calls a flow of that domain: Id is the start event of one of its flow
    files (A2), a start event that no message flow reaches. A step, event or subprocess that does not
    start a flow (a start event a message flow reaches continues another flow) resolves but warns; a lane, flow or DI id, or an unknown id, is an error (RV-01 a)."""
    ids, starts = {}, {}
    for code, b in A["bpmn"].items():
        ids[code] = {n: f["rel"] for f in b["files"] for n in f["M"]["nodes"]}
        starts[code] = {n for f in b["files"] for n, _ in bpmnlib.start_events(f["root"])}
    for rel, broot, _ in bpmn_sources(A):
        for el in broot.iter(bpmnlib.B + "callActivity"):
            ce = (el.get("calledElement") or "").strip()
            m = CALLED_RE.fullmatch(ce)
            if not m:
                if ce:
                    R.err(rel, "call activity %s: calledElement %r must read <CODE>#<start event id> (e.g. PT#SE_Redeem)"
                          % (el.get("id"), ce))
                continue
            code, target = m.groups()
            if code not in ids:
                R.err(rel, "call activity %s: calledElement %s names domain %s, which has no BPMN in the store" % (el.get("id"), ce, code))
            elif target not in ids[code]:
                R.err(rel, "call activity %s: calledElement %s: no flow of %s has a start event, step, event or "
                      "subprocess %s" % (el.get("id"), ce, code, target))
            elif target not in starts[code]:
                R.warn(rel, "call activity %s: calledElement %s targets an element that does not start a flow (%s); a "
                       "call activity calls a whole flow: target the start event of that flow, the one no message "
                       "flow reaches (A2)" % (el.get("id"), ce, ids[code][target]))


def check_throw_ends(A, R):
    """A6: an error or escalation end event at the top of a flow is caught only by a boundary event of
    the same kind on a call activity that calls that flow; otherwise it tells nobody anything."""
    catchers = {}
    for _, broot, M in bpmn_sources(A):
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
                    catchers.setdefault((m.group(1), m.group(2)), set()).add(k)
    for code, b in A["bpmn"].items():
        for f in b["files"]:
            starts = bpmnlib.top_starts(f["M"])
            for n, kind, top in bpmnlib.throw_ends(f["M"]):
                if not top or any(kind in catchers.get((code, s), ()) for s in starts):
                    continue
                R.warn(f["rel"], "%s (%s) ends the flow with %s, but no call activity that calls this flow has an %s boundary "
                       "event to catch it: use a none end event named after the result, or add the catcher (A6)"
                       % (n, f["M"]["nodes"][n]["el"].get("name") or n, kind, kind))


CATCH_KINDS = ("intermediateCatchEvent", "receiveTask", "boundaryEvent")


def check_interface_switch(idx, A, R):
    """A8 (bpmn.md §1), in a people pool, between two lanes that are core systems of the product (its Web
    and its App; the person's own bank is left out): a gateway whose steps on either side sit in both
    lanes chooses the interface; a sequence flow from one such lane to the other, with no catch event or
    receive task at either end to receive the hand-over (an e-mail link, a notice), mixes two journeys.
    A hand-over step next to a gateway does not count as a side of it."""
    core = {s["System"].strip() for s in idx["systems"] if s.get("Zone", "").strip() in CORE_ZONES}
    for code, b in A["bpmn"].items():
        for f in b["files"]:
            M = f["M"]
            lane_of, kind, near = {}, {}, {}
            for ln in M["lanes"].values():   # a child lane comes after its parent: the innermost wins
                for r in ln.findall(bpmnlib.B + "flowNodeRef"):
                    lane_of[(r.text or "").strip()] = (ln.get("name") or "").strip()
            kind = {n: bpmnlib.local(v["el"].tag) for n, v in M["nodes"].items()}
            people = {n for n in M["nodes"] if bpmnlib.is_people(bpmnlib.pool_of(M, n), A["people"])}

            def name(n):
                return "%s (%s)" % (n, M["nodes"][n]["el"].get("name") or n)
            for fl in M["flows"]:
                s, t = fl["el"].get("sourceRef"), fl["el"].get("targetRef")
                if s not in people or t not in people:
                    continue
                near.setdefault(s, []).append(t)
                near.setdefault(t, []).append(s)
                gw = [x for x in (s, t) if kind[x].endswith("Gateway")]
                ls, lt = lane_of.get(s), lane_of.get(t)
                if (len(gw) == 1 or kind[s] in CATCH_KINDS or kind[t] in CATCH_KINDS or ls == lt
                        or ls not in core or lt not in core):
                    continue
                R.warn(f["rel"], "%s in %s goes on to %s in %s: one flow per interface, or draw the step that hands "
                       "the work over (the e-mail or notice the person receives) as a catch event (A8)"
                       % (name(s), ls, name(t), lt))
            for g in sorted(n for n in near if kind[n].endswith("Gateway")):
                sides = sorted({lane_of[x] for x in near[g] if lane_of.get(x) in core
                                and not kind[x].endswith("Gateway") and kind[x] not in CATCH_KINDS})
                if len(sides) > 1:
                    R.warn(f["rel"], "%s joins or splits the steps of interfaces %s: the same work done on two "
                           "interfaces is two flows, one start each; a gateway never chooses the interface (A8)"
                           % (name(g), ", ".join(repr(x) for x in sides)))


def check_systems_in_bpmn(idx, A, R):
    """How the System table and the BPMN agree (4.1.0, bpmn.md §1, output-contract §2), to help a 4.0
    store move to the new Zones: W1 a lane of a system pool named after a shared system; W2 a core or
    core-module system drawn as a black-box pool; W3 a core system that a named call reaches but that is
    a lane of no flow (a data read does not count, nor a database: it is drawn as data stores); W4 a lane of a system pool that names no system; W5 a touchpoint with no
    core end that no calls table names; W6 a system with no touchpoint, no Contract and no pool or lane. The L0 process is left
    out of W1–W4: its lanes are roles and the product."""
    W = "index.md"
    zones = {s["System"].strip(): s.get("Zone", "").strip() for s in idx["systems"]}
    line = {s["System"].strip(): s["line"] for s in idx["systems"]}
    people = A["people"]
    drawn = set()                 # systems that are a pool or a lane of any BPMN, L0 included
    lanes_of = set()              # systems that are a lane of a flow file
    black = {}                    # core system drawn as a black-box pool -> files
    tp_files = {}                 # TP id -> files whose BPMN names it
    hidden = set()                # files with a W4 lane: the lane may hide a system
    for _, broot, M in bpmn_sources(A):
        drawn |= {(p.get("name") or "").strip() for p in M["parts"].values()}
        drawn |= {(ln.get("name") or "").strip() for ln in M["lanes"].values()}
    for code, b in A["bpmn"].items():
        for f in b["files"]:
            M, rel, broot = f["M"], f["rel"], f["root"]
            for el in broot.iter():
                d = el.find(bpmnlib.B + "documentation")
                for t in re.findall(r"\bTP-\d+\b", (d.text or "") if d is not None else ""):
                    tp_files.setdefault(t, set()).add(rel)
            for p in M["parts"].values():
                name = (p.get("name") or "").strip()
                if not p.get("processRef") and zones.get(name) in CORE_ZONES:
                    black.setdefault(name, []).append(rel)
            parts = {p.get("processRef"): p for p in M["parts"].values() if p.get("processRef")}
            seen = set()
            for proc in broot.findall(bpmnlib.B + "process"):
                pool = parts.get(proc.get("id"))
                for ln in proc.iter(bpmnlib.B + "lane"):
                    name = (ln.get("name") or "").strip()
                    lanes_of.add(name)
                    if pool is None or bpmnlib.is_people(pool, people) or (proc.get("id"), name) in seen:
                        continue          # a people pool's lane is the interface the person uses
                    seen.add((proc.get("id"), name))
                    if zones.get(name) == "shared":
                        R.warn(rel, "lane %r of pool %r is the shared system %s: the project built nothing in a shared "
                               "system, so it is a black-box pool; if a rule of the project runs there, its Zone is "
                               "core-module (output-contract §2, W1)" % (name, pool.get("name"), name))
                    elif name not in zones:
                        hidden.add(rel)
                        R.warn(rel, "lane %r of pool %r names no system of the System table: a lane of the platform "
                               "pool is one system, named as its row, one deployment unit each (bpmn.md §1, W4)"
                               % (name, pool.get("name")))
    for name, files in sorted(black.items()):
        R.warn(files[0], "%s is %s but drawn as a black-box pool (%s): a core or core-module system is a lane of the "
               "platform pool, with its steps (bpmn.md §1, W2)" % (name, zones[name], ", ".join(sorted(set(files)))))
    reach = {}
    databases = flowcalls.databases(A)
    for t in A["tps"].values():
        ends = [x for x in (t["from"], t["to"]) if zones.get(x) in CORE_ZONES]
        if not ends and t["from"] in zones and t["to"] in zones and t["ID"] not in A["call_tps"]:   # a calls table shows it
            R.warn("domains/%s.md:%d" % (t.get("domain"), t["line"]),
                   "%s (%s → %s) has no core or core-module end: the store records only calls of the systems the "
                   "project built; say the step in the BPMN documentation instead (touchpoints-and-diagrams §1, W5)"
                   % (t["ID"], t["from"], t["to"]))
        for x in ends if not t["reads"] else ():     # a data read is drawn with data stores, not a lane
            if x in databases:
                continue
            reach.setdefault(x, set()).update(tp_files.get(t["ID"], ()))
    for name in sorted(reach):
        files = reach[name] - hidden
        if files and name not in lanes_of and name not in black:
            R.warn("%s:%d" % (W, line[name]), "%s is %s and a touchpoint named in %s reaches it, but it is a lane of no "
                   "flow: a core or core-module system on a flow is a lane of the platform pool with its step, a "
                   "forwarder too (bpmn.md §1, W3)" % (name, zones[name], ", ".join(sorted(files))))
    ends = {x for t in A["tps"].values() for x in (t["from"], t["to"])} | {x for pair in A["call_hops"] for x in pair}
    providers = {c.get("provider", "").strip() for c in A["cts"].values()}
    for name, zone in zones.items():
        if zone != "person" and name not in ends and name not in providers and name not in drawn:
            R.warn("%s:%d" % (W, line[name]), "%s is the end of no touchpoint, the Provider of no Contract and a pool or "
                   "lane of no BPMN: a box with no line (touchpoints-and-diagrams §1, W6)" % name)


def check_domain(d, A, R, root, systems):
    code, p, lines = d["code"], d["path"], d["lines"]
    for b in d["brs"]:
        b["_path"] = p
    # ---- skeleton (RP-03)
    order = [t for t in d["section_order"]]
    present = [t for t in order if t in DOMAIN_SECTIONS]
    for t in DOMAIN_SECTIONS:
        if t not in order and t not in SKIPPABLE_SECTIONS:
            R.err(p, "missing section '## %s' (page skeleton RP-03)" % t)
    # ---- Overview (RP-15)
    if "Overview" in order:
        if not d["why"]:
            R.err(p, "Overview has no lead sentence: write one sentence, why this domain exists, as the first paragraph "
                 "under '## 1. Overview', before '**Not here:**' (RP-15 f)")
        if d["truth_line"]:
            R.warn("%s:%d" % (p, d["truth_line"]), "'Truth = PROD' is not written on a domain page: Freshness on the "
                   "Overview already says it (RP-15 b)")
        good = d["good_to_know"]
        if len(good) > 5:
            R.warn("%s:%d" % (p, good[5]), "Good to know has %d bullets; keep at most 5, only what the Flows table and "
                   "the BPMN do not show (RP-15 a)" % len(good))
    if present != [t for t in DOMAIN_SECTIONS if t in present]:
        R.err(p, "sections out of order: %s; expected %s" % (" · ".join(present), " · ".join(DOMAIN_SECTIONS)))
    for t in order:
        if t not in DOMAIN_SECTIONS and t not in OPTIONAL_SECTIONS:
            R.warn(p, "extra section '## %s' is not part of the skeleton" % t)
    if "History" in order and order[-1] != "History":
        R.err(p, "'## History' must be the last section (RC-02)")

    cards = {c["id"]: c for c in d["cards"]}
    opens = {o["id"] for o in d["opens"]}
    local = set(cards) | opens

    def check_rec(where, value, rid):
        ok, card = rec_target(value)
        if not ok:
            R.err(where, "%s: Reconciliation %r must be one of: khớp · lệch → QĐ-n · chỉ code · chỉ tài liệu → QĐ-n" % (rid, value))
        elif card and card not in cards:
            R.err(where, "%s: Reconciliation points to %s, which is not a decision card on this page" % (rid, card))
        A["rec"][rid] = value
        return card

    # ---- Business rules
    if d["br_header"] is None:
        R.err(p, "Business rules: no table with header %s" % " | ".join(BR_HEADER))
    else:
        ln, header = d["br_header"]
        if header != BR_HEADER:
            R.err("%s:%d" % (p, ln), "Business rules header must be %s, got %s" % (" | ".join(BR_HEADER), " | ".join(header)))
        topics_seen, last_topic = {}, None
        for b in d["brs"]:
            w = "%s:%d" % (p, b["line"])
            if not re.fullmatch(r"%s-BR\d+" % code, b["ID"]):
                R.err(w, "BR id %r must be %s-BRnn" % (b["ID"], code))
            if len(b["cells"]) != len(BR_HEADER):
                R.err(w, "%s has %d cells, the table has %d columns" % (b["ID"], len(b["cells"]), len(BR_HEADER)))
            if not b["Rule"]:
                R.err(w, "%s has no rule sentence" % b["ID"])
            if not b["Source"] or b["Source"] in ("—", "-"):
                R.err(w, "%s has no Source: a claim without a source is not written as fact (RA-01)" % b["ID"])
            check_rec(w, b["Reconciliation"], b["ID"])
            if HUB_ID_RE.search(b["Rule"]) or HUB_ID_RE.search(b["Topic"]):
                R.warn(w, "%s names a work item or Hub requirement ID in the rule text; sources go in the Source column (RP-01)" % b["ID"])
            if b["Reconciliation"].strip() == "chỉ code" and "confidence" not in b["Source"].lower():
                R.warn(w, "%s is code-only; add 'confidence: high|medium|low' to Source (RA-05)" % b["ID"])
            t = norm(b["Topic"])
            if t != last_topic and t in topics_seen:
                R.err(w, "%s: topic %r is split; BRs with the same Topic stand together (RC-14)" % (b["ID"], b["Topic"]))
            topics_seen[t] = True
            last_topic = t

    # ---- System rules
    for s in d["srs"]:
        w = "%s:%d" % (p, s["line"])
        sid = s["id"]
        if not re.fullmatch(r"%s-SR\d+" % code, sid):
            R.err(w, "SR id %r must be %s-SRnn" % (sid, code))
        for pr in s["problems"]:
            R.err(w, "%s: %s" % (sid, pr))
        if not s["decl_ok"] and not s["problems"]:
            R.err(w, "%s: missing the 'Inputs: … — Outputs: … — Annotations: …' line" % sid)
        if s["decl_ok"] and s["annotations"] != ANNOTATIONS:
            R.err(w, "%s: Annotations must be exactly %s, got %s" % (sid, " · ".join(ANNOTATIONS), " · ".join(s["annotations"])))
        if not s["applies_raw"]:
            R.err(w, "%s: missing 'Applies at:' (the BPMN elements where the rule applies)" % sid)
        if not s["implements_raw"]:
            R.err(w, "%s: missing 'Implements:' (BR ids, or — when the rule serves no BR)" % sid)
        for b in s["implements"]:
            if b in A["srs"]:
                R.err(w, "%s: Implements %s, which is an SR; use an input '… ← %s' for SR → SR" % (sid, b, b))
            elif b not in A["brs"]:
                R.err(w, "%s: Implements %s, which does not exist" % (sid, b))
        for name, frm in s["input_from"].items():
            if frm not in A["srs"]:
                R.err(w, "%s: input %r ← %s, which is not an SR in the store" % (sid, name, frm))
        if not s["header"]:
            R.err(w, "%s: no decision table" % sid)
            continue
        tl = "%s:%d" % (p, s.get("table_line", s["line"]))
        expect = [s["hit"]] + s["input_names"] + s["outputs"] + s["annotations"]
        expect_alt = [s["hit"]] + s["inputs"] + s["outputs"] + s["annotations"]
        if s["decl_ok"] and s["header"] not in (expect, expect_alt):
            R.err(tl, "%s: table header %s does not match the declaration %s" % (sid, " | ".join(s["header"]), " | ".join(expect)))
        if s["hit"] not in HIT_POLICIES:
            R.err(tl, "%s: hit policy %r in the corner cell must be one of %s" % (sid, s["hit"], " ".join(HIT_POLICIES)))
        if len(s["rows"]) < 2:
            R.err(tl, "%s: a decision table needs at least two cases — write the 'otherwise' case explicitly (RC-14)" % sid)
        seen, combos = set(), {}
        ncols = len(expect)
        for r in s["rows"]:
            c = r["cells"]
            rw = "%s:%d" % (p, r["line"])
            case = c[0] if c else ""
            if not re.fullmatch(r"C\d+", case):
                R.err(rw, "%s: case id %r must be Cn" % (sid, case))
            if case in seen:
                R.err(rw, "%s: case %s appears twice" % (sid, case))
            seen.add(case)
            if s["decl_ok"] and len(c) != ncols:
                R.err(rw, "%s/%s has %d cells; the declaration gives %d columns (hit policy + %d inputs + %d outputs + %d annotations)"
                      % (sid, case, len(c), ncols, len(s["inputs"]), len(s["outputs"]), len(s["annotations"])))
                continue
            if s["decl_ok"]:
                check_rec(rw, c[-1], "%s/%s" % (sid, case))
                key = tuple(c[1:1 + len(s["inputs"])])
                if s["hit"] == "U" and key in combos:
                    R.warn(rw, "%s: %s has the same inputs as %s under hit policy U" % (sid, case, combos[key]))
                combos.setdefault(key, case)
                if any(HUB_ID_RE.search(x) for x in c[1:]):
                    R.warn(rw, "%s/%s names a work item or Hub requirement ID inside the table; sources go on the Source line (RP-01)" % (sid, case))
                if c[-1].strip() == "chỉ code" and "confidence" not in s["source"].lower():
                    R.warn(rw, "%s/%s is code-only; add 'confidence: …' to the Source line (RA-05)" % (sid, case))
        if not s["source"]:
            R.err(w, "%s: missing 'Source:' line (RA-01)" % sid)

    # ---- Retired IDs
    live = set(A["brs"]) | set(A["srs"]) | set(A["tps"])
    for r in d["retired"]:
        if r["old"] in live:
            R.err("%s:%d" % (p, r["line"]), "%s is listed as retired but is still a live id (ids are never reused)" % r["old"])
        if r["new"].strip() in ("", "—", "-"):
            R.err("%s:%d" % (p, r["line"]), "retired %s: write its replacement or a reason ('- %s → <new id or reason>', RC-14)"
                  % (r["old"], r["old"]))
        for new in REF_RE.findall(r["new"]):
            if new not in A["known"]:
                R.warn("%s:%d" % (p, r["line"]), "retired %s points to %s, which does not exist" % (r["old"], new))

    # ---- Touchpoints
    bad = [ln for ln, header in d["tp_tables"] if header != TP_HEADER]
    for ln in bad:
        R.err("%s:%d" % (p, ln), "touchpoint header must be %s (a store written before 4.0.0 is built again from the code, "
              "SKILL.md 'Building the store')" % " | ".join(TP_HEADER))
    for t in d["tps"] if not bad else ():   # the cells of a table with another header mean something else
        w = "%s:%d" % (p, t["line"])
        # a heading '### A → B' or '### A reads B' holds the rows of that pair only
        hm = TP_READS_RE.match(t["heading"]) or TP_PAIR_RE.match(t["heading"])
        if hm and t["arrow_ok"] and (hm.group(1).strip(), hm.group(2).strip()) != (t["from"], t["to"]):
            R.warn(w, "%s: 'From → To' is %s → %s but the heading '%s' names another pair; one heading per system pair"
                   % (t["ID"], t["from"], t["to"], t["heading"]))
        if not re.fullmatch(r"TP-\d+", t["ID"]):
            R.err(w, "touchpoint id %r must be TP-NN" % t["ID"])
        if len(t["cells"]) != len(TP_HEADER):
            R.err(w, "%s has %d cells, the table has %d columns" % (t["ID"], len(t["cells"]), len(TP_HEADER)))
        if not t["arrow_ok"] or not t["from"] or not t["to"]:
            R.err(w, "%s: 'From → To' must read 'System A → System B'" % t["ID"])
        for h in TP_HEADER:
            if not t.get(h):
                R.err(w, "%s: cell %r is empty (write — when there is nothing)" % (t["ID"], h))
        if t.get("Contract"):
            ct = A["cts"].get(t["Contract"].strip())
            if ct is None:
                R.err(w, "%s: Contract %r is not in contracts.md (write the CT-NN of the operation it calls)"
                      % (t["ID"], t["Contract"]))
            else:
                # the provider answers the call; a reader reads the provider's data (From is the reader); a
                # message (topic, file, mail) may be written the way the data flows, from its provider
                pushed = ct["kind"].strip().lower() in contracts.MESSAGE_KINDS and t["from"] == ct["provider"]
                if t["to"] and ct["provider"] and t["to"] != ct["provider"] and not pushed:
                    R.err(w, "%s: To is %s but the Provider of %s is %s; a touchpoint calls or reads the system that "
                          "provides its Contract (a Kafka, File or Email Contract: From may be the Provider)"
                          % (t["ID"], t["to"], ct["id"], ct["provider"]))
                have = {x["field"] for x in ct["fields"]}
                for name in contracts.fields_used(t.get("Fields used", "")):
                    if name not in have:
                        R.err(w, "%s: field %r of Fields used is not in the field table of %s (write field names "
                              "only, in backticks; the meaning stays in the Contract)" % (t["ID"], name, ct["id"]))
        for sname in (t["from"], t["to"]):
            if sname and systems and sname not in systems:
                R.err(w, "%s: system %r is not in the system table of index.md (the landscape needs its Zone)"
                      % (t["ID"], sname))
    for ln, title, rows in d["tp_headings"]:
        if not rows:
            R.warn("%s:%d" % (p, ln), "touchpoint heading '%s' has no row: a heading with no row is not written (RP-15 e)" % title)

    # ---- lifecycles, key data concepts, cards, opens
    for lc in d["lifecycles"]:
        check_states(lc, p, R)
    for ln in d["stray_states"]:
        R.err("%s:%d" % (p, ln), "a state table under no '### States of <object>' heading: no diagram is drawn from it")
    check_kdc(d, R)
    for c in d["cards"]:
        miss = [l for l in CARD_LABELS if l not in c["labels"]]
        if miss:
            R.err("%s:%d" % (p, c["line"]), "%s is missing %s (a decision card has two sides, evidence, a recommendation, one question)"
                  % (c["id"], ", ".join("**%s**" % m for m in miss)))
    ids_seen = set()
    for o in d["opens"]:
        if o["id"] in ids_seen:
            R.err("%s:%d" % (p, o["line"]), "%s defined twice" % o["id"])
        ids_seen.add(o["id"])

    # ---- references and links in the page text
    retired_lines = {r["line"] for r in d["retired"]}
    slugs = set()
    fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            if fence and re.match(r"^\s*```\s*mermaid", line):
                R.err("%s:%d" % (p, i + 1), "Mermaid is not used; draw BPMN, or let the script draw SVG (RP-12)")
            continue
        if fence:
            continue
        m = re.match(r"^#{1,6}\s+(.*?)\s*$", line)
        if m:
            slugs.add(slug(m.group(1)))
    fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence or (i + 1) in retired_lines:
            continue
        t = text_outside_code(line)
        for ref in REF_RE.findall(t):
            if ref in A["retired"]:
                R.warn("%s:%d" % (p, i + 1), "mentions retired id %s" % ref)
            elif ref not in A["known"]:
                R.err("%s:%d" % (p, i + 1), "%s is not defined anywhere in the store" % ref)
        for ref in LOCAL_RE.findall(t):
            if ref.startswith("ISS-"):
                continue
            if ref not in local:
                R.err("%s:%d" % (p, i + 1), "%s is not defined on this page" % ref)
        for bang, label, target in LINK_RE.findall(t):
            check_link(p, i + 1, bang, target, slugs, local, A, R, root)
    # Whether every card is pointed at by the rules it lists is the writer's and the reviewer's check
    # (update-and-verify.md §4), not the script's: a heading mention made any script count pass.

    # ---- BPMN: one file per flow
    if not d["bpmn_refs"]:
        R.err(p, "Process: no ```bpmn block naming the domain's .bpmn files (one path per line, one file per flow)")
        return
    files, owner = [], {}
    for ref in d["bpmn_refs"]:
        rel = resolve(p, ref)
        f = root / rel
        if not f.exists():
            R.err(p, "Process: %s does not exist" % rel)
            continue
        if any(x["rel"] == rel for x in files):
            R.err(p, "Process: %s is listed twice" % rel)
            continue
        text = f.read_text(encoding="utf-8")
        try:
            broot = ET.fromstring(text)
        except ET.ParseError as e:
            R.err(rel, "not valid XML: %s" % e)
            continue
        M = bpmnlib.check(rel, broot, R.errors, R.warnings, A["known"], A["people"])
        if M is None:
            continue
        flows = bpmnlib.start_events(broot)
        if len(flows) > 1:
            R.err(rel, "holds %d flows (%s): one flow per file — split it into diagrams/%s/<flow>.bpmn, one file per "
                   "start event, keeping the element ids, and list each file in the ```bpmn block; "
                   "references/older-stores.md says how for a store written before 5.0"
                   % (len(flows), ", ".join(i for i, _ in flows), code.lower()))
        elif flows:
            for sid, sname, pool in bpmnlib.answered_only(broot, flows):
                R.warn(rel, "start event %s (%r) is reached from %s, which this flow only answered (from an end event): "
                       "a second flow of the same partner goes in its own file; a call back belongs here only when "
                       "the flow shows the request it answers" % (sid, sname, pool))
        else:
            R.warn(rel, "has no flow: every top-level start event is reached by a message flow, or there is none; a flow "
                   "file starts at a start event that no message flow reaches")
        # the Flows table of the Overview lists the domain's capabilities from the collaboration
        collab = broot.find(bpmnlib.B + "collaboration")
        if collab is not None:
            if not (collab.get("name") or "").strip():
                R.warn(rel, "the collaboration has no name: name it after the capability this flow gives the business "
                       "(<bpmn:collaboration name=\"…\">); the Flows table of the Overview shows it (RP-03)")
            desc = bpmnlib.flow_description(broot)
            if not desc:
                R.warn(rel, "the collaboration has no <bpmn:documentation>: write what the flow does in one to three "
                       "sentences, as its first child; the Flows table of the Overview shows it (RP-03)")
        for nid in list(M["nodes"]) + list(M["data"]) + [m.get("id") for m in M["mflows"]]:
            if nid in owner:
                R.err(rel, "element id %s is also used in %s: ids are unique across the flow files of a domain, so a "
                      "link #%s/process/<id> lands on one element" % (nid, owner[nid], code))
            owner[nid] = rel
        files.append({"rel": rel, "root": broot, "text": text, "M": M, "flows": flows})
    folder = root / "diagrams" / code.lower()
    if folder.is_dir():
        listed = {x["rel"] for x in files}
        for f in sorted(folder.glob("*.bpmn")):
            r = f.relative_to(root).as_posix()
            if r not in listed:
                R.warn(p, "Process: %s is not listed in the ```bpmn block, so no view shows it" % r)
    if files:
        A["bpmn"][code] = {"files": files}
    if len(files) != len(d["bpmn_refs"]):
        return   # a flow file that could not be read: its element ids are unknown, the registry is not compared
    register_elements(code, p, [f["M"] for f in files], owner, A, R)


def register_elements(code, p, models, owner, A, R):
    """RC-14: element ids (steps, events, data, message flows) never vanish silently; the registry keeps them.
    code: a domain code, or L0 for the process of index.md; p: the page whose Retired IDs list the gone ones."""
    names = {}
    for M in models:
        for nid, v in list(M["nodes"].items()) + list(M["data"].items()):
            names[nid] = re.sub(r"\s+", " ", v["el"].get("name") or "").strip()
        for m in M["mflows"]:
            names[m.get("id")] = re.sub(r"\s+", " ", m.get("name") or "").strip()
    A["elements"][code] = names
    for old, r in A["retired_el"].get(code, {}).items():
        w = "%s:%d" % (p, r["line"])
        new = r["new"].strip()
        if old in names:
            R.err(w, "%s is listed under Retired IDs but is still an element of %s (ids are never reused)" % (old, owner[old]))
        if not new or new in ("—", "-"):
            R.err(w, "retired element %s: write its replacement ('- %s → <new id>') or a reason (RC-14)" % (old, old))
        elif re.fullmatch(r"[A-Za-z_][\w.-]*", new) and re.search(r"[_\d]", new) and new not in names:
            R.warn(w, "retired element %s → %s: %s is not an element of the flows of %s" % (old, new, new, code))


# 'Where in data: ⚠ OPEN-n' (the line names the open question, nothing else before it)
OPEN_WHERE_RE = re.compile(r"^(?:⚠\s*)?OPEN-\d+\b")
DASH = ("—", "-")


def check_states(lc, p, R):
    """A state table says where in the data the state is kept and which value each state has there, so a
    reader can find the rows in a given state."""
    w = "%s:%d" % (p, lc["line"])
    if lc["header"] != LIFECYCLE_HEADER:
        R.err(w, "States of %s: the table header must be | %s |" % (lc["name"], " | ".join(LIFECYCLE_HEADER)))
        return
    wh = lc["where"]
    if not wh:
        R.err(w, "States of %s has no 'Where in data:' line under its heading: name the `table.column` that holds "
              "the state (`table` when the state is whether a row exists), or ⚠ OPEN-n when the store cannot say"
              % lc["name"])
    elif not wh["table"] and not OPEN_WHERE_RE.match(wh["text"]):
        R.err("%s:%d" % (p, wh["line"]), "States of %s: 'Where in data:' must start with `table.column` (or `table`), "
              "or be '⚠ OPEN-n', the open question that asks for it" % lc["name"])
    unknown = not wh or not wh["table"]
    seen = {}
    for r in lc["rows"]:
        rw = "%s:%d" % (p, r["line"])
        c = dict(zip(LIFECYCLE_HEADER, r["cells"]))
        if len(r["cells"]) != len(LIFECYCLE_HEADER):
            R.err(rw, "States of %s: %d cells, the table has %d columns" % (lc["name"], len(r["cells"]), len(LIFECYCLE_HEADER)))
            continue
        to, v = c["To"].strip(), c["Value"].strip()
        if not v:
            R.err(rw, "States of %s: the Value cell is empty (write — when there is none)" % lc["name"])
        elif to == "(end)":
            if v not in DASH:
                R.err(rw, "States of %s: (end) has no value in the data; write —" % lc["name"])
        elif v in DASH and not unknown:
            R.err(rw, "States of %s: write the value of %s in %s (or ⚠ OPEN-n when the store cannot say)"
                  % (lc["name"], to, wh["text"]))
        elif unknown and v not in DASH:
            R.err(rw, "States of %s: Where in data is not stated, so %s cannot have the value %s there; write —"
                  % (lc["name"], to, v))
        elif to in seen and seen[to][0] != v:
            R.err(rw, "States of %s: %s has the Value %s here and %s at line %d; one state, one value"
                  % (lc["name"], to, v, seen[to][0], seen[to][1]))
        if to != "(end)" and v:
            seen.setdefault(to, (v, r["line"]))
    if not unknown:
        for r in lc["rows"]:
            frm = (r["cells"] or [""])[0].strip()
            if frm and frm != "(start)" and frm not in seen:
                R.warn("%s:%d" % (p, r["line"]), "States of %s: %s is the To of no row, so its value in the data is "
                       "not stated" % (lc["name"], frm))
                seen[frm] = ("", r["line"])


def check_kdc(d, R):
    """Key data concepts = the domain's data dictionary. Field rows name a column
    (or a whole table) and say what it holds; value rows give each value its meaning and a mark from a
    read-only query on the data; a field with no list of values gives its value type."""
    k, p = d["kdc"], d["path"]
    if not k:
        return
    if k["header"] != KDC_HEADER:
        R.err("%s:%d" % (p, k["line"]), "Key data concepts header must be | %s |, got | %s |"
              % (" | ".join(KDC_HEADER), " | ".join(k["header"])))
        return
    for o in k["orphans"]:
        R.err("%s:%d" % (p, o["line"]), "Key data concepts: a value row (empty 'Where in data') before any field row")
    seen, looked_up = {}, False
    for f in k["fields"]:
        w = "%s:%d" % (p, f["line"])
        for row in [f] + f["values"]:
            if len(row["cells"]) != len(KDC_HEADER):
                R.err("%s:%d" % (p, row["line"]), "Key data concepts: %d cells, the table has %d columns"
                      % (len(row["cells"]), len(KDC_HEADER)))
        where = f["where"].strip().strip("`")
        if not f["ok"]:
            R.err(w, "Key data concepts: 'Where in data' %r must be `table.column`, or `table` for a concept that is "
                  "a whole table" % f["where"])
        if where in seen:
            R.warn(w, "Key data concepts: %s is described twice (first at line %d)" % (where, seen[where]))
        seen.setdefault(where, f["line"])
        if not f["desc"].strip():
            R.err(w, "Key data concepts: %s has no description: one sentence about the field" % where)
        if f["mark"].strip():
            R.err(w, "Key data concepts: %s: a mark (✓ ○ ⚠) belongs on a value row, not on the field row" % where)
        vals = f["values"]
        if vals:
            if f["value"].strip():
                R.err(w, "Key data concepts: %s has a list of values, so its Values cell stays empty" % where)
            marks = [v["mark"].strip() for v in vals]
            looked_up = looked_up or any(m != "?" for m in marks)
            dfn = f["defined"].strip()
            if not dfn or (dfn in ("—", "-") and any(m in ("✓", "○", "?") for m in marks)):
                R.err(w, "Key data concepts: %s: write in 'Defined in' where its values are defined (code file or "
                      "constant, DB comment); — only when every value is ⚠" % where)
        elif f["value"].strip() in ("", "—", "-"):
            R.err(w, "Key data concepts: %s has no list of values: write its value type in Values (e.g. số tiền (VND), "
                  "ngày, chuỗi dạng BANK_<request_id>), never —" % where)
        for v in vals:
            vw = "%s:%d" % (p, v["line"])
            if not v["value"].strip():
                R.err(vw, "Key data concepts: a value row of %s has no value" % where)
            if not v["desc"].strip():
                R.err(vw, "Key data concepts: value %s of %s has no sentence saying what it means" % (v["value"], where))
            if v["mark"].strip() not in KDC_MARKS:
                R.err(vw, "Key data concepts: value %s of %s: Mark %r must be ✓ (defined, in the data), ○ (defined, no "
                      "row), ⚠ (in the data, defined nowhere) or ? (defined, not looked up yet)" % (v["value"], where, v["mark"]))
            if v["defined"].strip():
                R.warn(vw, "Key data concepts: 'Defined in' belongs on the field row of %s" % where)
    if looked_up and not k["marks"]:
        R.warn("%s:%d" % (p, k["line"]), "Key data concepts has marks but no 'Marks: read-only query on <database> "
               "(<environment>), YYYY-MM-DD.' line under its heading: say where and when the values were counted")
    elif k["marks"] and not re.search(r"\d{4}-\d{2}-\d{2}", k["marks"]["text"]):
        R.warn("%s:%d" % (p, k["marks"]["line"]), "the 'Marks:' line has no date (YYYY-MM-DD) of the query")


def kdc_tables(k, resolve_table):
    """Tables a Key data concepts table names, one per field."""
    return [resolve_table(f["table"]) or f["table"] for f in k["fields"] if f["ok"]]


def erd_model(store, A, R):
    """The product-wide ERD: every table named in a domain's Key data concepts, the
    relations the generated data model declares between them (solid), and the logical references
    reference/_relations.md states (dashed). None when no table is named."""
    dm = store["datamodel"]
    known = set(dm["tables"]) | set(dm.get("views", {})) | {r["table"] for r in dm["relations"]} | {r["to"] for r in dm["relations"]}

    def resolve_table(t):
        """The data model's name of table t: itself, or the one table whose name ends like t (a dump shows
        `schema.name` only when two schemas hold the same name)."""
        t = t.strip().strip("`")
        if t in known:
            return t
        hits = sorted(k for k in known if k.split(".")[-1] == t.split(".")[-1])
        return hits[0] if len(hits) == 1 else None
    tables = {}
    for d in store["domains"]:
        if d["kdc"]:
            for t in kdc_tables(d["kdc"], resolve_table):
                if d["code"] not in tables.setdefault(t, []):
                    tables[t].append(d["code"])
    lg = store["logical"]
    if lg is not None:
        if lg["header"] is None or lg["header"][1] != LOGICAL_HEADER:
            R.err(LOGICAL_FILE, "logical references need one table | %s |" % " | ".join(LOGICAL_HEADER))
            lg = {"rows": []}
    if not tables:
        return None
    edges = {}

    def add(a, b, relation, field, dashed, where):
        key = tuple(sorted((a, b)))
        e = edges.get(key)
        if e is None:
            ends = relation.split("-") if relation in RELATIONS else ["1", "N"]
            e = edges[key] = {"a": a, "b": b, "ends": ends, "fields": [], "dashed": dashed, "where": where}
        elif e["dashed"] != dashed:
            return e
        if field and field not in e["fields"]:
            e["fields"].append(field)
        return e
    for r in dm["relations"]:
        a, b = resolve_table(r["table"]), resolve_table(r["to"])
        if a in tables and b in tables:
            add(a, b, r["relation"], r["field"], False, "%s:%d" % (r["file"], r["line"]))
    for r in (lg or {"rows": []})["rows"]:
        w = "%s:%d" % (LOGICAL_FILE, r["line"])
        if len(r["cells"]) != len(LOGICAL_HEADER):
            R.err(w, "%d cells, the table has %d columns" % (len(r["cells"]), len(LOGICAL_HEADER)))
        if r["relation"] not in RELATIONS:
            R.err(w, "Relation %r must be one of %s (read from Table to To table)" % (r["relation"], " · ".join(RELATIONS)))
        if not (r["table"] and r["to"] and r["field"]):
            R.err(w, "Table, To table and Field are all needed")
            continue
        if not r["source"] or r["source"] in ("—", "-"):
            R.err(w, "no Source: a logical reference is drawn only when the store can say where it is stated (code "
                  "path, document) (RA-01)")
        a, b = resolve_table(r["table"]) or r["table"], resolve_table(r["to"]) or r["to"]
        missing = [x for x in (a, b) if x not in tables]
        if missing:
            R.warn(w, "%s is named in no domain's Key data concepts, so this reference is not drawn on the ERD"
                   % " and ".join(missing))
            continue
        dumps = [{x["n"] for x in c["cols"]} for c in dm["columns"].get(a, []) if c["dump"]]   # a table written by hand lists some columns only
        gone = [x for x in re.split(r"`?\s*,\s*`?", r["field"]) if dumps and not any(x in c for c in dumps)]
        if gone:
            R.warn(w, "%s has no column %s in its schema dump: Field is the column of Table that holds the reference" % (a, ", ".join("`%s`" % x for x in gone)))
        key = tuple(sorted((a, b)))
        if key in edges and not edges[key]["dashed"]:
            R.warn(w, "%s – %s already has a relation declared in reference/ (%s): drop the logical reference"
                   % (a, b, edges[key]["where"]))
            continue
        add(a, b, r["relation"], r["field"], True, w)
    outside = sorted(t for t in tables if t not in known)
    if outside:
        R.info.append("ERD: %d table(s) named in Key data concepts are not in reference/ (drawn with no declared "
                      "relation): %s" % (len(outside), ", ".join(outside)))
    edge_list = [edges[k] for k in sorted(edges)]
    # the side panel of a table: its columns from reference/, what it joins to, the domains that name it.
    # A name declared in several files (two databases can hold a table of the same name) takes the file
    # that has the most of the columns the domains' Key data concepts name: that is the table they
    # describe. On a tie, or when no domain names a column: a schema dump first (it has not null and
    # default), and among dumps the one of the most tables (a dump of the running database rather than
    # one table's migration file).
    per_src = {}
    for cs in dm["columns"].values():
        for c in cs:
            per_src[c["source"].rsplit(":", 1)[0]] = per_src.get(c["source"].rsplit(":", 1)[0], 0) + 1
    named = {}
    for d in store["domains"]:
        if d["kdc"]:
            for f in d["kdc"]["fields"]:
                if f["ok"] and f["column"]:
                    named.setdefault(resolve_table(f["table"]) or f["table"], set()).add(f["column"])
    detail = {}
    for t, doms in sorted(tables.items()):
        cands = sorted(dm["columns"].get(t, []),
                       key=lambda c: (not c["cols"], -len(named.get(t, set()) & {x["n"] for x in c["cols"]}),
                                      not c["dump"], -per_src[c["source"].rsplit(":", 1)[0]]))
        best = cands[0] if cands else {"cols": [], "source": "", "schema": "", "file": ""}
        detail[t] = {"cols": best["cols"], "source": best["source"], "schema": best["schema"], "file": best["file"],
                     "alts": max(len(cands) - 1, 0), "domains": doms,
                     "rels": [{"to": e["b"] if e["a"] == t else e["a"], "fields": ", ".join(e["fields"]),
                               "dashed": e["dashed"]} for e in edge_list if t in (e["a"], e["b"])]}
    no_cols = sorted(t for t, x in detail.items() if not x["cols"])
    if no_cols:
        R.info.append("ERD: %d table(s) have no column in reference/: %s" % (len(no_cols), ", ".join(no_cols)))
    return {"tables": [{"name": t, "domains": c} for t, c in sorted(tables.items())],
            "edges": edge_list, "detail": detail, "product": store["index"]["product"] if store["index"] else ""}


WF_REC_RE = re.compile(r"^(khớp|chỉ code|chỉ tài liệu|lệch\s*(?:→|->)\s*(?:(?P<code>[A-Z][A-Z0-9]*)\s+)?\[?(?P<card>QĐ-\d+)\]?)$")


CROSS_OPEN_RE = re.compile(r"(?<![\w-])(?:([A-Z][A-Z0-9]*) (?:⚠\s*)?)?(OPEN-\d+)(?![\w])")


def check_cross_opens(root, store, R):
    """An open question lives on one page with an Open questions table (a domain page, wireframes.md). The pages
    of the whole product cite it with that page's code, `⚠ PT OPEN-9`; a bare OPEN-n there means a different
    question on every page that has one (a reader took wireframes' OPEN-1 for the domain's)."""
    opens = {d["code"]: {o["id"] for o in d["opens"]} for d in store["domains"]}
    wf = store.get("wireframes")
    own = {o["id"] for o in wf["opens"]} if wf else set()
    for name in ("contracts.md", "index.md", WIREFRAMES_FILE):
        f = root / name
        if not f.is_file():
            continue
        fence = False
        for i, line in enumerate(f.read_text(encoding="utf-8-sig").splitlines(), 1):
            if line.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            for code, oid in CROSS_OPEN_RE.findall(text_outside_code(line)):
                where = "%s:%d" % (name, i)
                if code and code in opens:
                    if oid not in opens[code]:
                        R.warn(where, "%s %s: the page of %s has no %s" % (code, oid, code, oid))
                elif name == WIREFRAMES_FILE:
                    if oid not in own:
                        R.warn(where, "%s is not in the Open questions of %s; a domain's question is written `%s`"
                               % (oid, name, "<CODE> " + oid))
                else:
                    R.warn(where, "%s with no page: write `⚠ <CODE> %s`, the code of the domain page that holds the question"
                           % (oid, oid))


def check_wireframes(store, A, R):
    """wireframes.md: one entry per screen running on PROD, its controls reconciled
    against the code, which is the source of truth (the UI/UX specification is an assumption)."""
    wf = store["wireframes"]
    if wf is None:
        return
    W = WIREFRAMES_FILE
    domains = {d["code"]: d for d in store["domains"]}
    opens = {o["id"] for o in wf["opens"]}
    ids, names = {}, {}
    if not wf["screens"]:
        R.warn(W, "no screen: write one '## WF-nn · <screen name>' section per screen")
    for sc in wf["screens"]:
        w = "%s:%d" % (W, sc["line"])
        sc["used"], sc["open"] = [], False
        if not sc["ok"]:
            R.err(w, "screen heading %r must read '## WF-nn · <screen name>'" % sc["title"])
            continue
        if sc["id"] in ids:
            R.err(w, "%s is used twice (first at line %d): one entry per screen" % (sc["id"], ids[sc["id"]]))
        ids.setdefault(sc["id"], sc["line"])
        if norm(sc["name"]) in names:
            R.warn(w, "screen %r is listed twice (first at line %d): one entry per screen" % (sc["name"], names[norm(sc["name"])]))
        names.setdefault(norm(sc["name"]), sc["line"])
        used = sc["meta"].get("Used in")
        if not used or not used[1]:
            R.err(w, "%s: no '- **Used in:** …' line: name the domains (CODE) or flow steps (CODE › element id or "
                  "name) that use this screen" % sc["id"])
        else:
            for item in [x for x in re.split(r"\s*·\s*|\s*,\s*", used[1]) if x.strip()]:
                m = re.match(r"^([A-Z][A-Z0-9]*)(?:\s*›\s*(.+))?$", item.strip())
                uw = "%s:%d" % (W, used[0])
                if not m:
                    R.err(uw, "%s: Used in %r must be CODE or CODE › <element id or name>" % (sc["id"], item))
                    continue
                code, el = m.group(1), (m.group(2) or "").strip().strip("`")
                if code not in domains:
                    R.err(uw, "%s: Used in names domain %s, which has no page" % (sc["id"], code))
                elif el:
                    els = A["elements"].get(code, {})
                    eid = el if el in els else next((k for k, n in sorted(els.items()) if norm(n) == norm(el)), None)
                    if eid is None:
                        R.err(uw, "%s: Used in %r: no element %r in the flows of %s" % (sc["id"], item, el, code))
                    else:
                        sc["used"].append([code, eid, els[eid] or eid])
                else:
                    sc["used"].append([code, "", domains[code]["title"]])
        code_line = sc["meta"].get("Code")
        if not code_line or not code_line[1]:
            R.err(w, "%s: no '- **Code:** …' line: the code of the screen, which is the source of truth, or ⚠ OPEN-n "
                  "when its code is not in the store's sources" % sc["id"])
        else:
            sc["open"] = "⚠" in code_line[1] or "OPEN-" in code_line[1]
            for i in re.findall(r"OPEN-\d+", code_line[1]):
                if i not in opens:
                    R.err("%s:%d" % (W, code_line[0]), "%s is not in the Open questions table of %s" % (i, W))
        calls = sc["meta"].get("Calls")
        if calls:   # which action sends which request: its ids must exist; whether the line is complete is read, not checked
            for ref in REF_RE.findall(text_outside_code(calls[1])):
                if ref not in A["known"]:
                    R.err("%s:%d" % (W, calls[0]), "%s: Calls names %s, which is not defined anywhere in the store" % (sc["id"], ref))
        if not sc["header"]:
            R.err(w, "%s: no control table (| %s |)" % (sc["id"], " | ".join(WF_HEADER)))
            continue
        if sc["header"][1] != WF_HEADER:
            R.err("%s:%d" % (W, sc["header"][0]), "%s: control table header must be | %s |" % (sc["id"], " | ".join(WF_HEADER)))
            continue
        if not sc["rows"]:
            R.warn(w, "%s has no control" % sc["id"])
        cids = set()
        cards = {}
        for code, _, _ in sc["used"]:
            for c in domains[code]["cards"]:
                cards.setdefault(c["id"], []).append(code)
        for r in sc["rows"]:
            rw = "%s:%d" % (W, r["line"])
            cid = r["ID"]
            if len(r["cells"]) != len(WF_HEADER):
                R.err(rw, "%s/%s has %d cells, the table has %d columns" % (sc["id"], cid, len(r["cells"]), len(WF_HEADER)))
            if not re.fullmatch(r"C\d+", cid):
                R.err(rw, "%s: control id %r must be Cn" % (sc["id"], cid))
            elif cid in cids:
                R.err(rw, "%s: control %s appears twice" % (sc["id"], cid))
            cids.add(cid)
            for h in WF_HEADER:
                if not r.get(h):
                    R.err(rw, "%s/%s: cell %r is empty (write — when there is nothing)" % (sc["id"], cid, h))
            if r["M/O"] and r["M/O"] not in ("M", "O"):
                R.err(rw, "%s/%s: M/O %r must be M (mandatory) or O (optional)" % (sc["id"], cid, r["M/O"]))
            m = WF_REC_RE.match(r["Reconciliation"])
            r["card"] = None
            if not m:
                R.err(rw, "%s/%s: Reconciliation %r must be khớp · lệch → QĐ-n · chỉ tài liệu · chỉ code"
                      % (sc["id"], cid, r["Reconciliation"]))
            elif m.group("card"):
                card, code = m.group("card"), m.group("code")
                owners = [code] if code else cards.get(card, [])
                if code and (code not in domains or card not in {c["id"] for c in domains[code]["cards"]}):
                    owners = []
                if not owners:
                    R.err(rw, "%s/%s: %s is not a decision card of %s" % (sc["id"], cid, card, code or "the domains in "
                          "Used in (write 'lệch → <CODE> QĐ-n' for a card of another domain)"))
                else:
                    r["card"] = [owners[0], card]
            if sc["open"] and m and not r["Reconciliation"].startswith("chỉ tài liệu"):
                R.warn(rw, "%s/%s: the screen's code is not in the store's sources (⚠ OPEN), so a control can only be "
                       "'chỉ tài liệu'" % (sc["id"], cid))
            for h in WF_HEADER:
                for ref in REF_RE.findall(text_outside_code(r.get(h, ""))):
                    if ref not in A["known"]:
                        R.err(rw, "%s/%s: %s is not defined anywhere in the store" % (sc["id"], cid, ref))


def bpmn_index(A, code):
    """name -> element ids, and rule/TP id -> element ids, over every flow file of one domain."""
    by_name, doc_refs = {}, {}
    for f in A["bpmn"].get(code, {}).get("files", []):
        for nid, v in f["M"]["nodes"].items():
            by_name.setdefault(norm(v["el"].get("name")), []).append(nid)
        for el in f["root"].iter():
            if el.get("id"):
                for ref in REF_RE.findall(bpmnlib.doc_text(el)):
                    doc_refs.setdefault(ref, set()).add(el.get("id"))
                    doc_refs.setdefault(ref.split("/")[0], set()).add(el.get("id"))
    return by_name, doc_refs


APPLIES_EXT_RE = re.compile(r"^([A-Z][A-Z0-9]*)\s*›\s*(.+)$")


def check_bpmn_links(d, A, R):
    """Links from the page into the BPMN, once every domain's flows are read: `Applies at` (an element
    of this domain, or `CODE › name` for an element of another domain), SRs and TPs that no
    element names, and lifecycle rules that no element names (G2)."""
    code, p = d["code"], d["path"]
    if code not in A["bpmn"]:
        return
    by_name, doc_refs = bpmn_index(A, code)
    nodes = {n: f["M"]["nodes"][n] for f in A["bpmn"][code]["files"] for n in f["M"]["nodes"]}
    rels = ", ".join(f["rel"] for f in A["bpmn"][code]["files"])
    for s in d["srs"]:
        w = "%s:%d" % (p, s["line"])
        ids = set()
        pairs = []
        for n in s["applies"]:
            m = APPLIES_EXT_RE.match(n.strip())
            if m and m.group(1) != code:
                other, name = m.group(1), m.group(2)
                if other not in A["bpmn"]:
                    R.err(w, "%s: Applies at %r — domain %s has no BPMN in the store" % (s["id"], n, other))
                    continue
                hit = bpmn_index(A, other)[0].get(norm(name))
                if not hit:
                    R.err(w, "%s: Applies at %r — no element named %r in the flows of %s" % (s["id"], n, name, other))
                pairs += [[other, x] for x in sorted(hit or [])]
                continue
            name = m.group(2) if m else n
            hit = by_name.get(norm(name))
            if not hit:
                R.err(w, "%s: Applies at %r — no element with that name in %s (an element of another domain is written "
                      "\"<CODE> › <name>\")" % (s["id"], n, rels))
            else:
                ids |= set(hit)
        s["applies_ids"] = [[code, x] for x in sorted(ids)] + pairs
        tagged = doc_refs.get(s["id"], set())
        if not tagged:
            R.warn(w, "%s is named by no BPMN element's documentation, so the diagram cannot open it" % s["id"])
        acts = {x for x in tagged if x in nodes and (bpmnlib.local(nodes[x]["el"].tag) in bpmnlib.TASKS
                                                     or bpmnlib.local(nodes[x]["el"].tag).endswith("Gateway"))}
        extra = acts - ids
        if extra and s["applies"]:
            R.warn(w, "%s: BPMN elements %s name this rule but are not in 'Applies at': add the ones that decide by it; "
                      "one that only acts on its result (a write, the gateway after it) does not name it"
                      % (s["id"], ", ".join(sorted(extra))))
    for t in d["tps"]:
        if t["ID"] not in doc_refs and t["ID"] not in A["call_tps"]:
            R.warn("%s:%d" % (p, t["line"]), "%s is named by no BPMN element and no calls table: no flow of the store makes this call" % t["ID"])
    # G2: a rule that changes a state is visible where the state changes
    impl = {}
    for sid, s in A["srs"].items():
        for b in s["implements"]:
            impl.setdefault(b, set()).add(sid)
    for lc in d["lifecycles"]:
        for r in lc["rows"]:
            cells = dict(zip(lc["header"], r["cells"]))
            for rid in REF_RE.findall(cells.get("Rules", "")):
                if rid.startswith("TP-"):
                    continue
                base = rid.split("/")[0]
                named = rid in doc_refs or (base != rid and base in doc_refs) or \
                    any(x in doc_refs for x in impl.get(rid, ()))
                if not named:
                    R.warn("%s:%d" % (p, r["line"]), "States of %s: %s (%s → %s) is named by no BPMN element of %s; name it "
                           "on the step that makes this change of state (G2)" % (lc["name"], rid, cells.get("From", "?"),
                                                                                cells.get("To", "?"), code))


CODE_SPAN_RE = re.compile(r"`([^`\s]+)`")
LINE_REF_RE = re.compile(r"(?:#L\d[\w-]*|:L?\d+(?::\d+)?(?:[–-]L?\d+(?::\d+)?)?)$")
FILE_NAME_RE = re.compile(r"\.[A-Za-z][A-Za-z0-9]*$")   # the last segment of a file path has an extension
SKIP_DIRS = {".git", "node_modules", "target", "build", "dist", ".dart_tool", ".gradle", ".idea", "__pycache__"}
STORE_DIRS = {"domains", "diagrams", "reference", "views", "shared"}


class CodePaths:
    """The code paths a store cites, looked up in the checkouts `--repo` gave: `<repo>/<path>` in that
    repo, `<path>` alone in any of them. `…` or `...` as a whole segment stands for any folders; a line
    reference (`:12`, `:12-30`, `:12:5`, `#L12`) is dropped. With a repo, a path written from a lower folder
    of it (`<repo>/api/x.ex` for `lib/<repo>/api/x.ex`) is found when exactly one file of that checkout ends
    so. Not a code path: a span with no `/`, one whose last segment has no extension (`SMF-API/main`, a
    route), a URL or absolute path, a store path (checked first, so `reference/…/<repo>/x.md` is no repo)."""

    def __init__(self, root, repo_paths):
        self.repos = {}
        self.dupes = []
        for p in repo_paths:
            name = os.path.basename(os.path.abspath(p).rstrip("/\\"))
            if name in self.repos:
                self.dupes.append(name)
            self.repos[name] = Path(p).resolve()
        self.root, self.files, self.memo = root, {}, {}

    def _by_name(self, repo):
        """{file name: [posix paths]} of a checkout, build and dependency folders left out (walked once)."""
        if repo not in self.files:
            base, out = self.repos[repo], {}
            for d, dirs, names in os.walk(base):
                dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
                rel = Path(d).relative_to(base).as_posix()
                for n in names:
                    out.setdefault(n, []).append(n if rel == "." else rel + "/" + n)
            self.files[repo] = out
        return self.files[repo]

    def parse(self, span):
        """(repo or None, path) of a code path, or None."""
        if "/" not in span or span.startswith(("/", "http:", "https:", "./", "../")) or "*" in span:
            return None
        span = LINE_REF_RE.sub("", span).rstrip("/")
        first = span.partition("/")[0]
        segs = span.split("/")
        # the repo is the first segment that names a checkout (`SMF-API/src/…`, `components/SMF-API/src/…`).
        # A deeper segment names one only when, with the folders before it, it is no folder of a checkout: in
        # `lib/acme_api/x.ex`, `lib/acme_api/` is the app folder of another repo, not the checkout; a frontend
        # checkout's own `components/` folder does not hide `components/<repo>/…`
        at = next((i for i, s in enumerate(segs[:-1])
                   if s in self.repos and (i == 0 or not self._in_checkout(segs[:i + 1]))), None)
        repo, path = (segs[at], "/".join(segs[at + 1:])) if at is not None else (None, span)
        if not path or not FILE_NAME_RE.search(path.rsplit("/", 1)[-1]):
            return None
        try:   # a store file is never a code path, even when a folder of it is named like a checkout
            if (first in STORE_DIRS and first not in self.repos) or (self.root / span).exists():
                return None
            if self._project_file(span):   # a Hub or project file outside the store (`requirements/…`)
                return None
        except (OSError, ValueError):   # a name Windows cannot hold is no store path
            pass
        return repo, path

    def _in_checkout(self, lead):
        """The folders `lead` (a list of segments) are a folder inside one of the checkouts."""
        rel = "/".join(lead)
        return any((base / rel).is_dir() for base in self.repos.values())

    def _project_file(self, span):
        """`span` is a file of the Hub that holds the store, written from the Hub (`requirements/…`) or from the
        project folder (`project-hub/requirements/…`), outside every checkout. Only the Hub: the project folder
        also holds the code checkouts (`components/<repo>/…`), whose paths are always checked, even when `--repo`
        names a worktree at the PROD ref and the working copy under `components/` still has the file."""
        hub = self.root.parent
        rel = span[len(hub.name) + 1:] if span.startswith(hub.name + "/") else span
        f = (hub / rel).resolve()
        return f.is_file() and not any(f.is_relative_to(base) for base in self.repos.values())

    def lookup(self, repo, path):
        """'ok', 'outside' (a `..` segment) or 'missing'. With a repo the path starts at its root; with
        none it may start lower (`src/app/x.ts`, `vn/acme/X.java`) in any checkout."""
        segs = path.split("/")
        if ".." in segs:
            return "outside"
        key = (repo, path)
        if key not in self.memo:
            names = [repo] if repo else sorted(self.repos)
            if repo and not any(s in ("…", "...") for s in segs):
                found = (self.repos[repo] / path).is_file()
                if not found:   # written from a lower folder (an Elixir app folder `lib/<app>/`): one file ends so
                    found = sum(f.endswith("/" + path) for f in self._by_name(repo).get(segs[-1], [])) == 1
            else:
                rx = re.compile(("" if repo else "(?:.*/)?") + "".join(
                    "(?:[^/]+/)*" if s in ("…", "...") else re.escape(s) + "/" for s in segs)[:-1])
                found = any(rx.fullmatch(f) for n in names for f in self._by_name(n).get(segs[-1], []))
            self.memo[key] = "ok" if found else "missing"
        return self.memo[key]


def check_source_paths(root, cp, R):
    """A code path the store cites is a file of the checkouts `--repo` gave (CodePaths). `<repo>/<path>`
    that is not in its checkout is an error: the pointer was guessed, or the code moved (a store build of
    2026-12 cited 16 screen files out of 30 that did not exist); a path with no repo found in none of them
    is one warning that lists them, since it may be another team's code. Without `--repo` nothing is
    checked. Only the Markdown files written by hand are read."""
    if cp is None:
        R.info.append("code paths not checked: pass the checkouts (`--repo <path>`, one per repo) to check them")
        return
    if cp.dupes:
        R.warn("--repo", "two checkouts share the folder name %s: only the last is used" % ", ".join(sorted(set(cp.dupes))))
    checked, loose, elsewhere = 0, [], []
    for f in source_files(root):
        if f.suffix.lower() != ".md":
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        if extract.GEN_MARK_RE.search(text.split("\n", 1)[0]):
            continue
        rel = f.relative_to(root).as_posix()
        for i, line in enumerate(text.splitlines(), 1):
            for span in CODE_SPAN_RE.findall(line):
                p = cp.parse(span)
                if p is None:
                    continue
                checked += 1
                state = cp.lookup(*p)
                if p[0] and state == "missing" and cp.lookup(None, "%s/%s" % p) == "ok":
                    # the segment named like a checkout is a folder of another one (`billing/invoice.ex` in
                    # `acme_engine/lib/acme_api/billing/`): the file exists, but the path reads as the
                    # wrong repo, so a warning, not an error
                    elsewhere.append("%s:%d `%s/%s`" % (rel, i, p[0], p[1]))
                    continue
                where = "%s:%d" % (rel, i)
                if p[0] and state != "ok":
                    R.err(where, "`%s/%s` %s: read the code and write the path of the file it is in"
                          % (p[0], p[1], "leaves the checkout" if state == "outside"
                             else "is not in the checkout %s" % cp.repos[p[0]]))
                elif not p[0] and state != "ok":
                    loose.append("%s `%s`" % (where, p[1]))
    if elsewhere:
        R.warn("--repo", "%d code path(s) start with a checkout's name but the file is in another checkout, under a "
               "folder of that name: %s — write the path from the root of the checkout that holds it"
               % (len(elsewhere), "; ".join(elsewhere[:40]) + (" …" if len(elsewhere) > 40 else "")))
    if loose:
        R.warn("--repo", "%d code path(s) with no repo name are in none of the checkouts given (%s): %s — write "
               "`<repo>/<path>` with the path of the file, or give the checkout that holds it"
               % (len(loose), ", ".join(sorted(cp.repos)), "; ".join(loose[:40]) + (" …" if len(loose) > 40 else "")))
    R.info.append("code paths: %d checked against %s" % (checked, ", ".join(sorted(cp.repos))))


def check_link(p, ln, bang, target, slugs, local, A, R, root):
    where = "%s:%d" % (p, ln)
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
        return
    file, _, frag = target.partition("#")
    if bang:
        if not file.lower().endswith(".svg"):
            R.err(where, "image %s: only SVG is allowed in the store; PNG or drawn images are not a source (REQ-11)" % target)
        elif not (root / resolve(p, file)).exists():
            R.err(where, "image %s does not exist" % target)
        return
    if file:
        rel = resolve(p, file)
        if file.endswith(".md") and not (root / rel).exists():
            R.err(where, "link to %s: file does not exist" % file)
        return
    if frag and frag not in A["known"] and frag not in local and frag not in slugs:
        R.err(where, "link #%s points to no id or heading on this page" % frag)


def in_file_name(line, m):
    """True when digit-run match m is a dated timestamp that opens the last segment of a source file
    path (no URL): `db/migrations/20250725000000-init.sql`, not `TK 20250725000000/BANKA`."""
    if not TS_RUN_RE.fullmatch(m.group(0)):
        return False
    stops = " `|()'\""
    start = max(line.rfind(c, 0, m.start()) for c in stops) + 1
    ends = [i for i in (line.find(c, m.end()) for c in stops) if i >= 0]
    token = line[start:min(ends) if ends else len(line)]
    seg_at = start + token.rfind("/") + 1
    f = TS_FILE_RE.fullmatch(line, seg_at, start + len(token))
    return "://" not in token and bool(f) and f.start(1) == m.start() and f.end(1) == m.end()


def scan_sensitive(root, R, declared=frozenset()):
    """declared: the keys reference/config.md lists; only a value of such a key, or of an env-style key, may
    hold an e-mail address or a phone number outside the config files."""
    files = source_files(root)
    allow = set()
    for f in files:
        allow |= set(ALLOW_RE.findall(f.read_text(encoding="utf-8", errors="replace")))
    for f in files:
        rel = f.relative_to(root).as_posix()
        vcol = None   # the Value or Default column of a table whose first column is Key
        for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines()):
            if ALLOW_RE.search(line) or extract.GEN_MARK_RE.fullmatch(line.strip()):
                continue
            if not line.lstrip().startswith("|"):
                vcol = None
            else:
                c = [x.strip() for x in line.strip().strip("|").split("|")]
                if c[0] == "Key" and ("Value" in c or "Default" in c):
                    vcol = c.index("Value" if "Value" in c else "Default")
                elif vcol and len(c) > vcol and not SAFE_VALUE_RE.match(c[vcol]) and not re.fullmatch(r":?-{3,}:?", c[0]) \
                        and not sensitive.value_allowed("env", c[0].strip("`"), c[vcol].strip("`")):
                    R.err("%s:%d" % (rel, i + 1), "config key %s shows a credential: keep the key, write the value as (hidden) (RS-01)" % c[0])
            for rx, what in SECRETS:
                for m in rx.finditer(line):
                    if m.group(0) not in allow:
                        R.err("%s:%d" % (rel, i + 1), "possible secret (%s): never store secrets (RS-01)" % what)
            # a config value may hold an e-mail address or a hotline: in _prod-config.md,
            # in the config keys the code reads (reference/config*.md) and in the value of
            # `KEY` = `value` on any page; anywhere else it may be a customer's
            # (any key shape is a running value, but `email` = `…@gmail.com` is a customer's, not config)
            values = [m.span(3) for m in prodcfg.CANON_RE.finditer(line)
                      if prodcfg.KEY_RE.fullmatch("`%s`" % m.group(1)) or m.group(1) in declared]
            for rx, what in PII_ERR if rel != PRODCFG_FILE and not rel.startswith(("reference/config", "reference/error-codes")) else ():
                for m in rx.finditer(line):
                    v = m.group(0)
                    if v in allow or (what == "e-mail address" and SAFE_MAIL.search(v)) \
                            or any(a <= m.start() and m.end() <= b for a, b in values):
                        continue
                    R.err("%s:%d" % (rel, i + 1), "possible customer data (%s %s): use a synthetic example or mark it "
                          "<!-- rs01-allow: … --> if it is not personal (RS-01)" % (what, v[:4] + "…"))
            for rx, what in PII_WARN if rel != PRODCFG_FILE else ():  # check_prodcfg makes these errors there
                for m in rx.finditer(line):
                    if m.group(0) not in allow and not in_file_name(line, m):
                        R.warn("%s:%d" % (rel, i + 1), "%s %s…; if it is a money amount write it with separators" % (what, m.group(0)[:4]))
            # a running value (`KEY` = `value`) in any store file — domain page, issues.md, glossary — passes
            # the same filter as _prod-config.md, but not the env allowlist: business values of any key stand
            for m in prodcfg.CANON_RE.finditer(line):
                k, v = m.group(1), m.group(3)
                why = sensitive.page_problem(k, v) if prodcfg.real(v) and v not in allow else None
                if why:
                    R.err("%s:%d" % (rel, i + 1), "`%s` = %s; write the value masked, as in %s, or mark a value that "
                          "is not secret <!-- rs01-allow: <value> --> (RS-01)" % (k, why, PRODCFG_FILE))


HEADER_VALUE_OK = {"x-channel", "content-type", "accept"}  # the only request headers whose value may be recorded
PRODCFG_VALUE_COL = {"env": 2, "db": 3}  # 0-based column of PROD value


def json_texts(obj):
    """Every string inside a parsed JSON value, keys included."""
    if isinstance(obj, dict):
        for k, x in obj.items():
            yield str(k)
            yield from json_texts(x)
    elif isinstance(obj, list):
        for x in obj:
            yield from json_texts(x)
    elif isinstance(obj, str):
        yield obj


def check_prodcfg(store, R, A):
    """reference/_prod-config.md (the PROD values the agent records): headers, sources, duplicates, no value
    for a masked key, no IP, account shape or digit run outside an allowed PROD value; then the join with
    the code (prodcfg.analyze) — M7 is an error, M1 and M4 are shown on the page."""
    prod, cfgref = store.get("prodcfg"), store.get("cfgref")
    if prod is None and not (cfgref and cfgref["repos"]):
        return
    root = store["root"]
    if prod is not None:
        f = PRODCFG_FILE
        for ln, msg in prod["problems"]:
            R.err("%s:%d" % (f, ln), msg)
        ids = {s["id"] for s in prod["sources"]}
        src_dep = {s["id"]: s["deployment"] for s in prod["sources"]}
        for s in prod["sources"]:
            if s.get("export_date") not in (None, "", "—") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s["export_date"]):
                R.err("%s:%d" % (f, s["line"]), "Export date of %s is %r: write YYYY-MM-DD" % (s["id"], s["export_date"]))
        for r in prod["env"]:   # a typo in Deployment would detach the row from its repo (false M1, lost M4)
            if r.get("source") in src_dep and r["deployment"] != src_dep[r["source"]]:
                R.err("%s:%d" % (f, r["line"]), "Deployment %s is not the Deployment of %s (%s)"
                      % (r["deployment"], r["source"], src_dep[r["source"]]))
        seen, digit_ok, token_ok = {}, {}, {}
        keyed = (("env", lambda r: (r["deployment"], r["key"])), ("db", lambda r: (r["table"], r["scope"], r["key"])),
                 ("jobs", lambda r: (r["job"], r["deployment"])))
        for sec, keyf in keyed:
            for r in prod[sec]:
                where = "%s:%d" % (f, r["line"])
                src = r.get("source", "")
                if src not in ids and not (sec == "jobs" and src in ("", "—")):
                    R.err(where, "Source %s is not in the Sources table" % (src or "(empty)"))
                k = (sec,) + keyf(r)
                if k in seen:
                    R.err(where, "duplicate row: %s is already at line %d" % (" / ".join(k[1:]), seen[k]))
                seen.setdefault(k, r["line"])
                if sec in PRODCFG_VALUE_COL:
                    v = r["prod_value"]
                    if prodcfg.real(v):
                        cid = sensitive.client_id(r["key"])   # a client id is shown
                        if cid:
                            token_ok[r["line"]] = PRODCFG_VALUE_COL[sec]
                        why = sensitive.value_problem(v, shape_rule=not cid)
                        if why:
                            R.err(where, "value of `%s`: %s (RS-01)" % (r["key"], why))
                        elif not sensitive.value_allowed(sec, r["key"], v):
                            R.err(where, "`%s` names a credential: write đã che, never the value (RS-01)" % r["key"])
                        elif re.fullmatch(r"-?\d+", v):
                            digit_ok[r["line"]] = PRODCFG_VALUE_COL[sec]
                        elif sensitive.json_value(v) is not None:
                            # a JSON number is an amount; a long digit run in a JSON text may be an account
                            texts = [t for t in json_texts(sensitive.json_value(v)) if PII_WARN[0][0].search(t)]
                            if texts:
                                R.err(where, "value of `%s`: a JSON text field holds a long digit run (an account or "
                                             "ID number?): write đã che in that field (RS-01)" % r["key"])
                            digit_ok[r["line"]] = PRODCFG_VALUE_COL[sec]
                else:
                    for part in r.get("headers", "").split(","):
                        name = part.split(":", 1)[0].strip().lower()
                        if ":" in part and name not in HEADER_VALUE_OK:
                            R.err(where, "header %s shows a value: write the header name only (RS-01)" % name)
        lines = (root / f).read_text(encoding="utf-8-sig", errors="replace").splitlines()
        for i, line in enumerate(lines, 1):
            # a prose line is one cell: the same errors as in the tables (review B4); hosts, IPs and
            # e-mail addresses are written as they are, customer numbers never
            for ci, c in enumerate(cells(line) if line.lstrip().startswith("|") else [line]):
                if PII_WARN[1][0].search(c):
                    R.err("%s:%d" % (f, i), "account-shaped value in a cell: never record a customer number (RS-01)")
                if PII_WARN[0][0].search(c) and digit_ok.get(i) != ci:
                    R.err("%s:%d" % (f, i), "long digit run in a cell: only a PROD value cell may hold a bare number (RS-01)")
                # every cell and prose line, Jobs Calls and Body keys too: a URL only masked, no token
                jv = sensitive.json_value(c.strip().strip("`"))   # a JSON cell, a Note or a prose line too
                why = sensitive.url_problem(c) or (sensitive.json_problem(jv) if jv is not None else sensitive.assign_problem(c))
                if why:
                    R.err("%s:%d" % (f, i), "URL or connection string in a cell holds %s (RS-01)" % why)
                elif sensitive.token_in(c) and token_ok.get(i) != ci:
                    R.err("%s:%d" % (f, i), "token-shaped value in a cell: write đã che (RS-01)")
    texts = {d["path"]: d["text"] for d in store.get("domains", [])}
    res = prodcfg.analyze(cfgref, prod, texts, ["\n".join((store.get(k) or {"lines": []})["lines"]) for k in ("contracts", "wireframes")])
    R.errors += ["%s (fix the page or %s)" % (e, PRODCFG_FILE) for e in res["errors"]]
    R.warnings += res["warnings"]
    A["params"] = res


def check_extracted(root, R):
    """What `ctx.py extract` wrote from a schema dump (the data model, the routines) carries a body hash: a hand edit
    there is lost on the next extract. Every other file of reference/ is yours to edit, one that a version before 5.0.0
    extracted from code included: no run writes it again."""
    ref = root / "reference"
    for f in sorted([*ref.glob("data-model*"), *ref.glob("db-routines*")]):
        for g in [f] if f.is_file() else sorted(f.rglob("*.md")):
            text = g.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
            declared, body = extract.body_of(text)
            if declared and extract.from_dumps(body) and extract.sha(body) != declared:
                R.err(g.relative_to(root).as_posix(), "extract output was edited by hand: run `ctx.py extract` again (RA-03); a "
                      "table the dump does not hold goes in data-model/_<repo>.md")


def registry_lines(A):
    out = []
    def one(s):   # a field on one line: a tab or newline in a name would shift the fields after it
        return " ".join((s or "").split())
    for i, b in sorted(A["brs"].items()):   # a Topic is shared by several BRs: the Rule tells them apart
        out.append("%s\tlive\t%s\t%s" % (i, one(b["Topic"]), one(b["Rule"])))
    for i, s in sorted(A["srs"].items()):
        out.append("%s\tlive\t%s" % (i, one(s["name"])))
    for i, t in sorted(A["tps"].items(), key=lambda kv: int(kv[0][3:]) if kv[0][3:].isdigit() else 0):
        out.append("%s\tlive\t%s" % (i, one(t["Business message"])))
    for i, c in sorted(A["cts"].items(), key=lambda kv: int(kv[0][3:]) if kv[0][3:].isdigit() else 0):
        out.append("%s\tlive\t%s" % (i, one(c["name"])))
    for i, r in sorted(A["retired"].items()):
        out.append("%s\tretired\t→ %s" % (i, r["new"]))
    # BPMN element ids per domain, as <CODE>#<id> (the form of a calledElement), live then retired (RC-14)
    for code in sorted(A["elements"]):
        for i, name in sorted(A["elements"][code].items()):
            out.append("%s#%s\tlive\t%s" % (code, i, name))
        for i, r in sorted(A["retired_el"].get(code, {}).items()):
            out.append("%s#%s\tretired\t→ %s" % (code, i, r["new"]))
    return out


def check_registry(old_text, A, R):
    """IDs are never reused or renumbered: an id that existed must still be live or be retired. A BPMN
    element id (`<CODE>#<id>`) must still be in the flows of its domain or be listed under that page's
    Retired IDs (RC-14)."""
    if old_text is None:
        return
    now_live = set(A["brs"]) | set(A["srs"]) | set(A["tps"]) | set(A["cts"])
    # what each live id says now, as the registry writes it: its name; for a BR its Topic, then its Rule
    now_name = {p[0]: p[2:] for p in (ln.split("\t") for ln in registry_lines(A))
                if len(p) > 2 and p[1] == "live" and "#" not in p[0]}

    def said(fields):
        return " ".join(unicodedata.normalize("NFC", fields).split()).casefold()
    for line in old_text.splitlines():
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        i, status = parts[0], parts[1]
        if "#" in i:
            code, eid = i.split("#", 1)
            if code not in A["elements"]:
                continue   # the domain's flows could not be read in this build; that error is reported already
            now, gone = A["elements"][code], A["retired_el"].get(code, {})
            if status == "live" and eid not in now and eid not in gone:
                R.err("views/id-registry.txt", "BPMN element %s of %s existed in the last build and is gone: list it "
                      "under '### Retired IDs' of %s with its replacement ('- %s → <new id>') or a reason "
                      "(ids never vanish silently, RC-14)" % (eid, code, "the Business process (L0) section of index.md"
                                                              if code == "L0" else "domains/%s.md" % code, eid))
            if status == "retired" and eid in now:
                R.err("views/id-registry.txt", "BPMN element %s of %s was retired in the last build and is back "
                      "(ids are never reused)" % (eid, code))
            continue
        if status == "live" and i not in now_live and i not in A["retired"]:
            R.err("views/id-registry.txt", "%s existed in the last build and is gone; list it as '- %s → <new id or "
                  "reason>' under '### Retired IDs' inside '## 4. System rules' of its domain page (a CT: under "
                  "'## Retired IDs' at the end of contracts.md); ids are never reused or renumbered, RC-14" % (i, i))
        if status == "retired" and i in now_live:
            R.err("views/id-registry.txt", "%s was retired in the last build and is live again (ids are never reused)" % i)
        # an id keeps its meaning: a new name may be new wording, or another thing under an old number.
        # A BR is compared on its Rule once the last build wrote it (4th field), else on its Topic.
        if status == "live" and len(parts) > 2 and i in now_name:
            k = 1 if len(parts) > 3 and parts[3].strip() and len(now_name[i]) > 1 else 0
            old, new = parts[2 + k].strip(), now_name[i][k].strip()
            if old and said(old) != said(new):   # an empty old name cannot be compared
                R.warn("views/id-registry.txt", "%s was '%s' in the last build and is '%s' now: if it is another "
                       "thing, give it a number never used and list %s under 'Retired IDs'; if only the wording "
                       "changed, nothing to do (RC-14)" % (i, old, new, i))
