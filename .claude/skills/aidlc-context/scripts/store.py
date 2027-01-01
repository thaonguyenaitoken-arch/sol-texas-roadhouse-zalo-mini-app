"""Read a project-context store (Markdown + BPMN sources) into plain dicts.

Parsing only: no checks beyond "could this be read at all". Contract checks live in checks.py,
so a page with mistakes still parses far enough for every mistake to be reported in one run.
"""
import re
from pathlib import Path

RULE_ID = r"[A-Z][A-Z0-9]*-(?:BR|SR)\d+"
# not inside a word or a path, but a list written `TP-131/TP-132` gives every id: a slash counts as a
# separator when an id's digit stands before it
REF_RE = re.compile(r"(?<![\w-])(?:(?<!/)|(?<=\d/))(?:[A-Z][A-Z0-9]*-(?:BR|SR)\d+(?:/C\d+)?|TP-\d+|CT-\d+)(?![\w])")
LOCAL_RE = re.compile(r"(?<![\w-])(?:QĐ-\d+|OPEN-\d+|ISS-\d+)(?![\w])")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*```")

DOMAIN_SECTIONS = [
    "Overview", "Process", "Business rules", "System rules", "Data & states",
    "Integrations & touchpoints", "Operations", "Decision cards", "Open questions",
    "Technical pointers",
]
# a domain with no touchpoint row writes no touchpoint section (RP-15 e)
SKIPPABLE_SECTIONS = ["Integrations & touchpoints"]
OPTIONAL_SECTIONS = ["History"]
# The lead sentence (why the product exists) sits under the H1 and has no heading of its own.
INDEX_SECTIONS = ["Products and domains", "Business process (L0)", "System landscape", "Freshness"]
SYSTEM_HEADER = ["System", "Role", "Status", "Zone"]
LABEL_HEADER = ["From", "To", "Label"]
ZONES = ["person", "core", "core-module", "shared", "external"]
# the "we" of the store (4.1.0): a system the project built (core) or built a module in (core-module)
CORE_ZONES = ("core", "core-module")
BR_HEADER = ["ID", "Topic", "Rule", "Reconciliation", "Source"]
# a touchpoint is a property of the Contract it uses: only what differs from it, and the fields the caller uses
TP_HEADER = ["ID", "From → To", "Contract", "Business message", "Differs from contract", "Fields used",
             "On failure", "Source"]
CONTRACTS_FILE = "contracts.md"
CT_META = ("Provider", "Kind", "Operation", "What it does", "Source")
CT_FIELD_HEADER = ["Field", "Direction", "Type", "M/O", "Meaning"]
CODES_RE = re.compile(r"`[^`]+`(?:\s*(?:,|·|/|hoặc)\s*`[^`]+`)+")
CT_ERROR_HEADER = ["Error code", "When", "Chain"]
ANNOTATIONS = ["Running value", "Effective behavior", "Reconciliation"]
LIFECYCLE_HEADER = ["From", "Event", "To", "Value", "Rules"]
# where the state is kept: one line between the 'States of …' heading and its table
# (the label may be bold: **Where in data:**)
STATE_WHERE_RE = re.compile(r"^(?:\*\*)?Where in data:(?:\*\*)?\s*(.*)$")
STATE_WHERE_NAME_RE = re.compile(r"^`([^`]+)`\s*(.*)$")
# Key data concepts = the domain's data dictionary
KDC_HEADER = ["Where in data", "Values", "Description", "Mark", "Defined in"]
KDC_MARKS = {"✓": "defined and present in the data", "○": "defined, no row has it", "⚠": "in the data, defined nowhere",
             "?": "defined, not looked up in the data yet"}
# a column that holds personal data says so in its description, in the store's language
PII_LABELS = ("Dữ liệu cá nhân", "Personal data")
WHERE_RE = re.compile(r"[A-Za-z_][\w$]*(?:\.[A-Za-z_][\w$]*){0,2}")
MARKS_RE = re.compile(r"^Marks:\s*(.+)$")
# product-level sources next to the domain pages
RELATION_HEADER = ["Table", "Relation", "To table", "Field", "Via"]          # reference/data-model*
MODEL_HEADER = ["Column", "Type / reference", "Declared constraints", "Notes"]   # reference/data-model/_<repo>.md
LOGICAL_HEADER = ["Table", "Relation", "To table", "Field", "Source"]        # reference/_relations.md
RELATIONS = ("1-1", "1-N", "N-1", "N-N")
LOGICAL_FILE = "reference/_relations.md"
CALLS_SUFFIX = ".calls.md"                                                   # diagrams/<code>/<flow>.calls.md (4.4.0)
CALLS_HEADER = ["Runs", "Call", "What", "When", "Step", "Source"]
TABLES_FILE = "reference/_tables.md"
TABLES_HEADER = ["Table", "Group", "Why"]
TABLE_GROUPS = ("business", "queue", "config", "log", "temp")
# system parameters: the keys the code reads and their PROD values, both recorded by the agent
CONFIG_FILE = "reference/config.md"
KEYREAD_HEADER = ["Key", "Kind", "Type", "Default", "Required", "Reader", "Source"]
OLD_KEYVALUE_HEADER = ["Key", "Value", "Line"]   # one table per config file, written by `extract` before 5.0.0
PRODCFG_FILE = "reference/_prod-config.md"
SOURCES_HEADER = ["ID", "Kind", "Deployment", "Repo", "From", "Export date", "File"]
ENV_HEADER = ["Deployment", "Key", "PROD value", "Source", "Note"]
DBCFG_HEADER = ["Table", "Scope", "Key", "PROD value", "Source", "Note"]
JOBS_HEADER = ["Job", "Kind", "Deployment", "Schedule", "Time zone", "Suspend", "Calls", "Headers", "Body keys", "Source"]
PRODCFG_SECTIONS = {"Sources": ("sources", SOURCES_HEADER), "Env": ("env", ENV_HEADER),
                    "DB config": ("db", DBCFG_HEADER), "Jobs": ("jobs", JOBS_HEADER)}
WIREFRAMES_FILE = "wireframes.md"
WF_HEADER = ["ID", "Component", "Type", "M/O", "Data type", "Validation", "Rule", "Behavior", "Reconciliation", "Source"]
CARD_LABELS = ["Documents say", "PROD does", "Evidence", "Recommendation", "Question"]
NOT_HERE_RE = re.compile(r"^[>\s-]*\*\*Not here:?\*\*")
TP_READS_RE = re.compile(r"^([^→]+?)\s+reads\s+([^→]+)$", re.I)  # a '→' heading is a call pair, even if a name holds "reads"
TP_PAIR_RE = re.compile(r"^(.+?)\s*→\s*(.+)$")
# The glossary belongs to BA/PM (created from the AI-DLC glossary template); the store reads it, never owns a second one.
GLOSSARY = "shared/glossary.md"
HIT_POLICIES = {"U": "UNIQUE", "F": "FIRST", "P": "PRIORITY", "A": "ANY",
                "C": "COLLECT", "R": "RULE ORDER", "O": "OUTPUT ORDER"}


def cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    parts = re.split(r"(?<!\\)\|", s)
    return [p.strip().replace("\\|", "|") for p in parts]


def is_sep(line):
    return bool(re.match(r"^\s*\|?\s*:?-{3,}", line))


def strip_num(title):
    """'3. Business rules' -> 'Business rules'."""
    return re.sub(r"^\d+(\.\d+)*\.?\s+", "", title).strip()


def lead_paragraph(lines, start, end, skip=None):
    """First paragraph of lines[start:end] before the next heading, one string ('' when there is none).
    A leading '>' is dropped; `skip(text)` drops lines that belong to an old form."""
    para = []
    for k in range(start, end):
        if HEAD_RE.match(lines[k]):
            break
        t = lines[k].strip()
        if t and skip and skip(t):
            continue
        if not t:
            if para:
                break
            continue
        para.append(t.lstrip(">").strip())
    return " ".join(x for x in para if x)


def heading_line(lines, ln):
    """1-based line of the heading above line `ln` (1-based), or ln itself when there is none."""
    for i in range(ln - 2, -1, -1):
        if HEAD_RE.match(lines[i]):
            return i + 1
    return ln


def split_sections(lines, level):
    """Return [(title, start, end)] for headings of exactly `level` (outside fences)."""
    heads = []
    fence = False
    for i, line in enumerate(lines):
        if FENCE_RE.match(line):
            fence = not fence
            continue
        if fence:
            continue
        m = HEAD_RE.match(line)
        if m and len(m.group(1)) <= level:
            heads.append((len(m.group(1)), strip_num(m.group(2)), i))
    out = []
    for k, (lv, title, start) in enumerate(heads):
        if lv != level:
            continue
        end = next((h[2] for h in heads[k + 1:] if h[0] <= level), len(lines))
        out.append((title, start, end))
    return out


def read_tables(lines, start, end):
    """All Markdown tables in lines[start:end] -> [(line_no, header, rows, heading_above)]."""
    out, i, heading = [], start, ""
    fence = False
    while i < end:
        line = lines[i]
        if FENCE_RE.match(line):
            fence = not fence
            i += 1
            continue
        if fence:
            i += 1
            continue
        m = HEAD_RE.match(line)
        if m:
            heading = strip_num(m.group(2))
        if line.lstrip().startswith("|") and i + 1 < end and is_sep(lines[i + 1]):
            header = cells(line)
            rows, j = [], i + 2
            while j < end and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, cells(lines[j])))
                j += 1
            out.append((i + 1, header, rows, heading))
            i = j
            continue
        i += 1
    return out


def first_fence(lines, start, end, lang):
    fence_open = None
    for i in range(start, end):
        m = re.match(r"^\s*```\s*([A-Za-z0-9_-]*)", lines[i])
        if m and fence_open is None:
            fence_open = (i, m.group(1).lower())
        elif m and fence_open is not None:
            if fence_open[1] == lang:
                return "\n".join(lines[fence_open[0] + 1:i]).strip()
            fence_open = None
    return None


def split_list(text, sep="·"):
    return [x.strip() for x in text.split(sep) if x.strip()]


def parse_sr_block(code, sid, name, lines, start, end, line_no):
    sr = {"id": sid, "name": name, "line": line_no, "applies": [], "applies_raw": "",
          "implements": [], "implements_raw": "", "inputs": [], "outputs": [],
          "annotations": [], "decl_ok": False, "hit": "", "header": [], "rows": [],
          "source": "", "domain": code, "problems": []}
    i = start
    while i < end and not lines[i].lstrip().startswith("|"):
        t = lines[i].strip()
        if t.startswith("Applies at:"):
            sr["applies_raw"] = t[len("Applies at:"):].strip()
            sr["applies"] = re.findall(r"[\"“]([^\"”]+)[\"”]", sr["applies_raw"])
        elif t.startswith("Implements:"):
            raw = t[len("Implements:"):].strip()
            sr["implements_raw"] = raw
            sr["implements"] = [x.strip() for x in re.split(r"[,·]", raw) if x.strip() not in ("", "—", "-")]
        elif t.startswith("Inputs:"):
            m = re.match(r"Inputs:(.*?)—\s*Outputs:(.*?)—\s*Annotations:(.*)$", t)
            if m:
                sr["inputs"] = split_list(m.group(1))
                sr["outputs"] = split_list(m.group(2))
                sr["annotations"] = split_list(m.group(3))
                sr["decl_ok"] = True
            else:
                sr["problems"].append("declaration line must read 'Inputs: a · b — Outputs: x — Annotations: "
                                      "Running value · Effective behavior · Reconciliation'")
        i += 1
    if i < end:
        sr["table_line"] = i + 1
        sr["header"] = cells(lines[i])
        sr["hit"] = sr["header"][0] if sr["header"] else ""
        j = i + 2 if i + 1 < end and is_sep(lines[i + 1]) else i + 1
        while j < end and lines[j].lstrip().startswith("|"):
            sr["rows"].append({"line": j + 1, "cells": cells(lines[j])})
            j += 1
        i = j
    while i < end:
        t = lines[i].strip()
        if t.startswith("Source:"):
            sr["source"] = t[len("Source:"):].strip()
        i += 1
    # input names: 'Channel ← PT-SR06' -> name 'Channel', producer 'PT-SR06'
    sr["input_names"], sr["input_from"] = [], {}
    for raw in sr["inputs"]:
        name, _, frm = raw.partition("←")
        name = name.strip()
        sr["input_names"].append(name)
        if frm.strip():
            sr["input_from"][name] = frm.strip()
    return sr


def where_parts(where):
    """'`wallet_txn.status`' -> ('wallet_txn', 'status'); '`allowed_client`' -> ('allowed_client', '');
    '`acct.client_info.account_id`' -> ('acct.client_info', 'account_id'); None when it is not a name."""
    w = where.strip().strip("`").strip()
    if not WHERE_RE.fullmatch(w):
        return None
    parts = w.split(".")
    if len(parts) == 1:
        return parts[0], ""
    return ".".join(parts[:-1]), parts[-1]


def state_where(lines, ln):
    """The 'Where in data: …' line between a 'States of …' heading and its table (ln: 1-based line of the
    table header) -> {line, text, table, column, note} or None. table is '' when the line names no
    `table.column` (e.g. '⚠ OPEN-n')."""
    k = ln - 2
    while k >= 0 and not HEAD_RE.match(lines[k]):
        m = STATE_WHERE_RE.match(lines[k].strip())
        if m:
            text = m.group(1).strip()
            nm = STATE_WHERE_NAME_RE.match(text)
            parts = where_parts(nm.group(1)) if nm else None
            return {"line": k + 1, "text": text, "table": parts[0] if parts else "",
                    "column": parts[1] if parts else "", "note": nm.group(2).strip() if parts else ""}
        k -= 1
    return None


def parse_kdc(lines, ln, header, rows):
    """Key data concepts: the domain's data dictionary. One group of rows
    per field, the field row (Where in data · empty Values or the value type · Description · — · Defined in)
    then one row per value (empty Where in data · value · its meaning · ✓ / ○ / ⚠). ln: 1-based line of
    the header."""
    out = {"line": ln, "header": header,
           "span": (ln - 1, (rows[-1][0] if rows else ln + 1)), "fields": [], "orphans": [], "marks": None}
    # the provenance of the marks: a 'Marks: …' line between the heading and the table
    k = ln - 2
    while k >= 0 and not HEAD_RE.match(lines[k]):
        if MARKS_RE.match(lines[k].strip()):
            out["marks"] = {"line": k + 1, "text": MARKS_RE.match(lines[k].strip()).group(1).strip()}
        k -= 1
    for rl, r in rows:
        c = (r + [""] * len(KDC_HEADER))[:len(KDC_HEADER)]
        row = {"line": rl, "cells": r, "where": c[0], "value": c[1], "desc": c[2], "mark": c[3], "defined": c[4]}
        if c[0].strip():
            parts = where_parts(c[0])
            row.update(table=parts[0] if parts else "", column=parts[1] if parts else "", values=[], ok=bool(parts))
            out["fields"].append(row)
        elif out["fields"]:
            out["fields"][-1]["values"].append(row)
        else:
            out["orphans"].append(row)
    return out


def parse_domain(path: Path, rel: str):
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    code = path.stem
    title = next((HEAD_RE.match(l).group(2) for l in lines if HEAD_RE.match(l) and l.startswith("# ")), code)
    secs = split_sections(lines, 2)
    sec = {t: (s, e) for t, s, e in secs}
    d = {"code": code, "path": rel, "title": title, "text": text, "lines": lines,
         "section_order": [t for t, _, _ in secs], "sections": sec,
         "brs": [], "br_header": None, "srs": [], "retired": [], "tps": [], "tp_tables": [],
         "lifecycles": [], "stray_states": [], "kdc": None, "cards": [], "opens": [], "bpmn_ref": None, "bpmn_refs": [],
         "why": "", "good_to_know": [], "truth_line": None, "tp_headings": []}

    if "Overview" in sec:
        s, e = sec["Overview"]
        good = False
        for k in range(s + 1, e):
            t = lines[k].strip()
            if re.search(r"\*\*Truth\s*=\s*PROD", t):
                d["truth_line"] = k + 1
            h = HEAD_RE.match(lines[k])
            if h:
                good = strip_num(h.group(2)).lower() == "good to know"
            elif good and re.match(r"^\s*[-*]\s+", lines[k]):
                d["good_to_know"].append(k + 1)
        d["why"] = lead_paragraph(lines, s + 1, e, skip=NOT_HERE_RE.match)

    if "Process" in sec:
        # one .bpmn per flow, one path per line, in the order the view lists the flows
        block = first_fence(lines, *sec["Process"], "bpmn")
        d["bpmn_refs"] = [x.strip() for x in (block or "").splitlines() if x.strip()]
        d["bpmn_ref"] = d["bpmn_refs"][0] if d["bpmn_refs"] else None

    if "Business rules" in sec:
        for ln, header, rows, _ in read_tables(lines, *sec["Business rules"]):
            if header and header[0] == "ID":
                d["br_header"] = (ln, header)
                for rl, r in rows:
                    d["brs"].append({"line": rl, "cells": r,
                                     **{h: (r[k] if k < len(r) else "") for k, h in enumerate(BR_HEADER)}})

    if "System rules" in sec:
        s, e = sec["System rules"]
        sub = [x for x in split_sections(lines[:e], 3) if x[1] > s] + \
              [x for x in split_sections(lines[:e], 4) if x[1] > s]
        sub.sort(key=lambda x: x[1])
        for title_, bs, be in sub:
            m = re.match(rf"^({RULE_ID})\s+[—–-]\s+(.+)$", title_)
            if m:
                # block ends at the next heading of any level
                nxt = next((k for k in range(bs + 1, be) if HEAD_RE.match(lines[k])), be)
                d["srs"].append(parse_sr_block(code, m.group(1), m.group(2).strip(), lines, bs + 1, nxt, bs + 1))
            elif title_.lower().startswith("retired ids"):
                d["retired"] += parse_retired(lines, bs + 1, be)

    if "Integrations & touchpoints" in sec:
        s, e = sec["Integrations & touchpoints"]
        for title_, bs, be in split_sections(lines[:e], 3):
            if bs > s:
                d["tp_headings"].append((bs + 1, title_, any(r for _, h, r, _ in read_tables(lines, bs + 1, be) if h and h[0] == "ID")))
        for ln, header, rows, heading in read_tables(lines, *sec["Integrations & touchpoints"]):
            if not header or header[0] != "ID":
                continue
            d["tp_tables"].append((ln, header))
            reads = not TP_PAIR_RE.match(heading) and bool(TP_READS_RE.match(heading))
            for rl, r in rows:
                row = {"line": rl, "cells": r, "reads": reads, "domain": code, "heading": heading,
                       **{h: (r[k] if k < len(r) else "") for k, h in enumerate(TP_HEADER)}}
                frm, arrow, to = row["From → To"].partition("→")
                row["from"], row["to"], row["arrow_ok"] = frm.strip(), to.strip(), bool(arrow)
                d["tps"].append(row)

    if "Data & states" in sec:
        s, e = sec["Data & states"]
        for ln, header, rows, heading in read_tables(lines, s, e):
            if header and (header[0] == KDC_HEADER[0] or not d["kdc"] and heading.lower() == "key data concepts"):
                d["kdc"] = parse_kdc(lines, ln, header, rows)
            elif heading.lower().startswith("states of "):
                name = heading[len("states of "):].strip()
                d["lifecycles"].append({"name": name, "line": ln, "where": state_where(lines, ln),
                                        "header": header, "rows": [{"line": rl, "cells": r} for rl, r in rows]})
            elif header[:3] == LIFECYCLE_HEADER[:3]:
                d["stray_states"].append(ln)

    if "Decision cards" in sec:
        s, e = sec["Decision cards"]
        for title_, bs, be in split_sections(lines[:e], 3):
            if bs <= s:
                continue
            m = re.match(r"^(QĐ-\d+)\s*[·—–:-]\s*(.+)$", title_)
            if not m:
                continue
            labels = {}
            for k in range(bs + 1, be):
                lm = re.match(r"^\s*[-*]\s+\*\*([^*:]+?)(?:\s*\([^)]*\))?:?\*\*:?\s*(.*)$", lines[k])
                if lm:
                    labels[lm.group(1).strip()] = lm.group(2).strip()
            d["cards"].append({"id": m.group(1), "title": m.group(2).strip(), "line": bs + 1,
                               "labels": labels, "md": "\n".join(lines[bs + 1:be]).strip()})

    if "Open questions" in sec:
        for ln, header, rows, _ in read_tables(lines, *sec["Open questions"]):
            for rl, r in rows:
                m = re.search(r"OPEN-\d+", r[0] if r else "")
                if m:
                    d["opens"].append({"id": m.group(0), "line": rl, "question": r[1] if len(r) > 1 else "",
                                       "where": r[2] if len(r) > 2 else ""})
    return d


def parse_index(path: Path):
    text = path.read_text(encoding="utf-8-sig")  # Notepad / PowerShell 5 write a BOM; it would hide the H1
    lines = text.splitlines()
    title = next((HEAD_RE.match(l).group(2) for l in lines if l.startswith("# ")), "Project context")
    product = re.sub(r"\s*[—–-]\s*(System map|Overview).*$", "", title) or title
    secs = split_sections(lines, 2)
    idx = {"title": title, "product": product, "text": text, "lines": lines, "freshness": [], "systems": [], "domains": [],
           "labels": [], "system_header": None, "label_header": None, "bpmn_ref": None, "why": "", "products": [],
           "section_order": [t for t, _, _ in secs], "sections": {t: (s, e) for t, s, e in secs},
           "unread_retired": [], "lead": "", "retired": []}
    for t, (s, e) in idx["sections"].items():
        for ln, header, rows, _ in read_tables(lines, s, e):
            key = header[0] if header else ""
            target = {"Repo": "freshness", "System": "systems", "Code": "domains", "From": "labels"}.get(key)
            if target == "systems":
                idx["system_header"] = (ln, header)
            if target == "labels":
                idx["label_header"] = (ln, header)
            if target:
                for rl, r in rows:
                    idx[target].append({"line": rl, "cells": r, **{h: (r[k] if k < len(r) else "") for k, h in enumerate(header)}})
    h1 = next((i for i, l in enumerate(lines) if l.startswith("# ")), -1)
    idx["lead"] = lead_paragraph(lines, h1 + 1, len(lines)) if h1 >= 0 else ""
    idx["why"] = idx["lead"]
    pd = idx["sections"].get("Products and domains")
    if pd:
        s, e = pd
        for k in range(s + 1, e):
            m = re.match(r"^\s*[-*]\s+\*\*(.+?):?\*\*:?\s*(.*)$", lines[k])
            if m:
                idx["products"].append({"line": k + 1, "name": m.group(1).strip().rstrip(":"), "desc": m.group(2).strip()})
    if "Business process (L0)" in idx["sections"]:
        s, e = idx["sections"]["Business process (L0)"]
        idx["bpmn_ref"] = first_fence(lines, s, e, "bpmn")
        # element ids of overview.bpmn that are gone, under '### Retired IDs' of this section (RC-14)
        h = next((k for k in range(s + 1, e) if re.match(r"^###\s+retired ids", lines[k], re.I)), None)
        if h is not None:
            nxt = next((k for k in range(h + 1, e) if HEAD_RE.match(lines[k])), e)
            idx["retired"] = parse_retired(lines, h + 1, nxt)
    L0 = idx["sections"].get("Business process (L0)", (-1, -1))
    for k, l in enumerate(lines):
        if re.match(r"^###\s+retired ids", l, re.I) and not L0[0] < k < L0[1]:
            idx["unread_retired"].append(k + 1)
    return idx


def parse_retired(lines, s, e):
    """Bullets '- <old id>[, <old id>] → <new id or reason>' (several joined by ·) between lines s and e.
    Read loosely, so a gone id is not lost to a writing habit: ids may sit in backticks, the arrow may be
    '->' or ':', and a bullet of ids alone is kept with no reason (the checks then ask for one)."""
    out = []
    for k in range(s, e):
        t = lines[k].strip()
        if not t.startswith(("-", "*")):
            continue
        for part in t.lstrip("-* ").split("·"):
            # the first separator of the bullet is its arrow: a reason may hold a `→` of its own (`NEW → ACTIVE`)
            seps = [(part.find(s), s) for s in ("→", "->", ":") if s in part]
            sep = min(seps)[1] if seps else None   # no separator: a bare list of ids, or prose
            left, arrow, right = part.partition(sep) if sep else (part, "", "")
            olds = [o.strip("`*") for o in re.split(r"[,\s]+", (left if arrow else part).strip())]
            if sep != "→" and not all(re.search(r"[\d_]", o) for o in olds if o):   # an id has a digit or a `_`
                continue   # prose (`Ghi chú: …`), not a list of ids: only `→` may follow a word id
            for old in olds:
                if old:
                    out.append({"old": old, "new": right.strip() if arrow else "", "line": k + 1})
    return out


def parse_simple_table(path: Path, first_col=None):
    """First table whose first header cell is first_col (any table when None)."""
    if not path.exists():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    for ln, header, rows, _ in read_tables(lines, 0, len(lines)):
        if header and (first_col is None or header[0] == first_col):
            return {"header": header, "rows": [{"line": rl, **{h: (r[k] if k < len(r) else "") for k, h in enumerate(header)}}
                                               for rl, r in rows]}
    return {"header": [], "rows": []}


# a JPA entity with no @Table gets a name derived from its class, marked `\*` after the heading
TABLE_HEAD_RE = re.compile(r"^#{2,4}\s+`([^`]+)`(?:\\\*)?\s*$")
# the line under a table heading: 'Table · `dump.sql:42` · schema `public`', 'Entity `Cls` · `repo/Cls.java:9`',
# 'Ecto schema `Mod` · `repo/mod.ex:3` · prefix `p`'
COL_SOURCE_RE = re.compile(r"`([^`]+:\d+)`")
COL_SCHEMA_RE = re.compile(r"·\s*(?:schema|prefix)\s+`([^`]+)`")
NOT_NULL_DECL_RE = re.compile(r"nullable\s*=\s*false|null:\s*false|@NotNull|@NonNull", re.I)


def column_table(lines, ln, header, rows, rel):
    """The column table of one data-model heading -> {name, file, source, schema, dump, cols} or None when
    no table heading is above it. Each column: n name, t type, nn not null, df default, k key (pk, uq: it is
    or holds PK, unique), c comment.
    The schema-dump form (| Column | Type | Not null | Default | Key / reference | Comment |) gives all of
    them; the model forms (| Column | Type / reference | Declared … | Notes |) give name, type, notes, and
    not null when the declaration says so (JPA `nullable=false`, Ecto `null: false`). Backticks are dropped:
    the view shows plain text."""
    h0 = next((k for k in range(ln - 2, -1, -1) if HEAD_RE.match(lines[k])), None)
    m = TABLE_HEAD_RE.match(lines[h0]) if h0 is not None else None
    if not m:
        return None
    meta = " ".join(lines[h0 + 1:ln - 1])
    src, sch = COL_SOURCE_RE.findall(meta), COL_SCHEMA_RE.search(meta)
    hdr = [x.lower() for x in header]

    def val(row, *names):
        for n in names:
            if n in hdr:
                v = (row[hdr.index(n)] if hdr.index(n) < len(row) else "").replace("`", "").strip()
                return "" if v in ("—", "-") else v
        return ""
    cols = []
    for _, r in rows:
        k = val(r, "key / reference")
        keys = [x.strip() for x in k.split(",")]    # 'PK, → t.id': a key can be PK and a reference at once
        cols.append({"n": val(r, "column").replace("\\*", ""), "t": val(r, "type", "type / reference"),
                     "nn": val(r, "not null") == "yes" or bool(NOT_NULL_DECL_RE.search(
                         val(r, "declared constraints", "declared options"))),
                     "df": val(r, "default"), "k": k, "pk": "PK" in keys, "uq": "unique" in keys,
                     "c": val(r, "comment", "notes")})
    return {"name": m.group(1).strip(), "file": rel, "source": src[0] if src else "",
            "schema": sch.group(1) if sch else "", "dump": "not null" in hdr, "cols": cols}


def parse_relations(root: Path):
    """What the generated data model declares (reference/data-model.md and reference/data-model/**):
    {"tables": {name: file}, "views": {name: file}, "relations": [{table, relation, to, field, via, file, line}],
    "columns": {name: [{file, source, schema, dump, cols}]}}. Relations come from Ecto associations, JPA
    relations and foreign keys of schema dumps; all are declared, not guessed. A table can be declared in
    more than one file (a schema dump and a model), so its columns are a list of candidates. Views are the
    rows of a `| View | Columns | … |` table of a schema dump."""
    out = {"tables": {}, "views": {}, "relations": [], "columns": {}, "problems": []}
    ref = root / "reference"
    files = ([ref / "data-model.md"] if (ref / "data-model.md").is_file() else []) + \
        (sorted((ref / "data-model").rglob("*.md")) if (ref / "data-model").is_dir() else [])
    for f in files:
        rel = f.relative_to(root).as_posix()
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        for i, line in enumerate(lines):
            m = TABLE_HEAD_RE.match(line)
            if m:
                out["tables"].setdefault(m.group(1).strip(), rel)
        for ln, header, rows, _ in read_tables(lines, 0, len(lines)):
            cand = column_table(lines, ln, header, rows, rel) if header[:1] == ["Column"] else None
            if cand:
                out["columns"].setdefault(cand.pop("name"), []).append(cand)
            if f.name.startswith("_") and header != RELATION_HEADER and (header != MODEL_HEADER or not cand):
                out["problems"].append(("%s:%d" % (rel, ln), "nothing reads this table: write | %s |, or | %s | under a '### `<table>`' heading "
                                        "(output-contract §6)" % (" | ".join(RELATION_HEADER), " | ".join(MODEL_HEADER))))
                continue
            if header[:2] == ["View", "Columns"]:
                for _, r in rows:
                    m = re.match(r"\s*`([^`]+)`", r[0]) if r else None
                    if m:
                        out["views"].setdefault(m.group(1).strip(), rel)
                continue
            if header != RELATION_HEADER:
                if header[:2] == RELATION_HEADER[:2]:
                    out["problems"].append(("%s:%d" % (rel, ln), "the relation table's header must be | %s |, or the ERD draws none of its lines" % " | ".join(RELATION_HEADER)))
                continue
            for rl, r in rows:
                c = [x.strip().strip("`").strip() for x in (r + [""] * 5)[:5]]
                out["relations"].append({"table": c[0], "relation": c[1], "to": c[2], "field": c[3], "via": c[4],
                                         "file": rel, "line": rl})
    return out


def parse_logical(root: Path):
    """reference/_relations.md: references between tables that the application keeps without a key in
    the database, written by the agent when a source states them (drawn dashed on the ERD)."""
    f = root / LOGICAL_FILE
    if not f.is_file():
        return None
    lines = f.read_text(encoding="utf-8-sig").splitlines()
    out = {"header": None, "rows": []}
    for ln, header, rows, _ in read_tables(lines, 0, len(lines)):
        if header and header[0] == "Table":
            out["header"] = (ln, header)
            for rl, r in rows:
                c = (r + [""] * 5)[:5]
                out["rows"].append({"line": rl, "cells": r, "table": c[0].strip().strip("`"), "relation": c[1].strip(),
                                    "to": c[2].strip().strip("`"), "field": c[3].strip().strip("`"), "source": c[4].strip()})
            break
    return out


def snake(header_cell):
    return re.sub(r"\W+", "_", header_cell.strip().lower()).strip("_")


def bare_cell(c):
    return c.strip().strip("`").strip()


def source_ref(c):
    """'`internal/x.go:12`' → ('internal/x.go', 12); no line → (text, None)."""
    m = re.match(r"^(.*?):(\d+)$", bare_cell(c))
    return (m.group(1), int(m.group(2))) if m else (bare_cell(c), None)


KEY_KINDS = ("env", "db")
KEY_TYPES = ("int", "float", "bool", "duration", "string", "không rõ")


def old_extract(lines) -> bool:
    """The file still carries the marker `ctx.py extract` wrote before 5.0.0: it may hold tables nothing reads any more."""
    return bool(lines) and "generated by ctx.py extract" in lines[0]


def first_section(lines) -> int:
    return next((i for i, l in enumerate(lines) if l.startswith("## ")), len(lines))


def own_table(title, headers) -> str:
    """What is wrong with a table of a reference file the agent writes: unread, it would leave the page without a word."""
    if not title:
        return "the table sits under no '## <repo>' heading, so nothing reads it"
    return "nothing reads this table: its header must be %s (output-contract §6)" % " or ".join("| %s |" % " | ".join(h) for h in headers)


def unread(lines, empty):
    """A file with table lines of which no row was read (a missing `|---|` line hides the whole table)."""
    ln = next((i for i, l in enumerate(lines, 1) if l.lstrip().startswith("|")), 0)
    return [(ln, "no row of this file could be read: each table needs its header, the |---| line and a row")] if empty and ln else []


def parse_config_ref(root: Path):
    """reference/config.md, the config keys the code reads that a rule or a page depends on: {"repos": {repo: [{key, kind,
    type, default, reader, file, line}]}}, from the Key reads table of each `## <repo>`. None when there is no config.md."""
    f = root / CONFIG_FILE
    if not f.is_file():
        return None
    lines = f.read_text(encoding="utf-8-sig").splitlines()
    own = not old_extract(lines)
    out = {"repos": {}, "problems": [], "own": own}   # own: every key is there because a rule or a page depends on it
    for title, s, e in [("", 0, first_section(lines))] + split_sections(lines, 2):
        for ln, header, rows, _ in read_tables(lines, s, e):
            if header != KEYREAD_HEADER or not title:
                # in a file the old extractor wrote, a table that opens with Key is a Key reads table gone wrong,
                # except the per-file key tables that extractor wrote itself
                if own or (header[:1] == KEYREAD_HEADER[:1] and header != OLD_KEYVALUE_HEADER):
                    out["problems"].append((ln, own_table(title, [KEYREAD_HEADER])))
                continue
            for rl, r in rows:
                if own and (len(r) != 7 or r[1].strip() not in KEY_KINDS or r[2].strip() not in KEY_TYPES):
                    out["problems"].append((rl, "a Key reads row has 7 cells, Kind is %s and Type is %s" % (" or ".join(KEY_KINDS), ", ".join(KEY_TYPES))))
                r = (r + [""] * 7)[:7]
                file, line = source_ref(r[6])
                d = bare_cell(r[3])
                out["repos"].setdefault(title, []).append(dict(
                    key=bare_cell(r[0]), kind=r[1].strip(), type=r[2].strip(), default=None if d in ("—", "") else d,
                    reader=bare_cell(r[5]), file=file, line=line))
    out["problems"] += unread(lines, own and not out["repos"])
    return out


def parse_prodcfg(root: Path):
    """reference/_prod-config.md, written by the agent from what SRE sent: Sources, Env, DB config, Jobs.
    Rows are dicts keyed by the snake_case header (export_date, prod_value, …) plus `line`; backticks
    stripped. A section with another header goes to `problems` as (line, message). None when absent."""
    f = root / PRODCFG_FILE
    if not f.is_file():
        return None
    lines = f.read_text(encoding="utf-8-sig").splitlines()
    out = {"sources": [], "env": [], "db": [], "jobs": [], "problems": []}
    for title, s, e in split_sections(lines, 2):
        tables = read_tables(lines, s, e)
        if not tables:
            continue
        ln, header, rows, _ = tables[0]
        if title not in PRODCFG_SECTIONS:
            out["problems"].append((ln, "nothing reads a table under '## %s': the sections are %s" % (title, ", ".join(PRODCFG_SECTIONS))))
            continue
        key, want = PRODCFG_SECTIONS[title]
        if header != want:
            out["problems"].append((ln, "%s: the table header must be | %s |" % (title, " | ".join(want))))
            continue
        names = [snake(h) for h in want]
        for rl, r in rows:
            r = (r + [""] * len(want))[:len(want)]
            out[key].append(dict(zip(names, [bare_cell(c) for c in r]), line=rl))
    return out


CALLS_ONLY_TITLE = "repos read for their calls only"   # written before 5.0.0: no check needs it, skipped


def parse_wireframes(root: Path):
    """wireframes.md (L0): one '## WF-nn · <screen>' section per screen running on PROD, with the lines
    '- **Used in:** …' and '- **Code:** …' (and optionally '- **Spec:** …' and '- **Calls:** …'), then the control table;
    an optional '## Open questions' table for screens whose code is not in the store's sources."""
    f = root / WIREFRAMES_FILE
    if not f.is_file():
        return None
    text = f.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    h1 = next((i for i, l in enumerate(lines) if l.startswith("# ")), -1)
    out = {"text": text, "lines": lines, "lead": lead_paragraph(lines, h1 + 1, len(lines)) if h1 >= 0 else "",
           "screens": [], "opens": []}
    for title, s, e in split_sections(lines, 2):
        if title.lower() == CALLS_ONLY_TITLE:
            continue
        if title.lower() == "open questions":
            for ln, header, rows, _ in read_tables(lines, s, e):
                for rl, r in rows:
                    m = re.search(r"OPEN-\d+", r[0] if r else "")
                    if m:
                        out["opens"].append({"id": m.group(0), "line": rl, "question": r[1] if len(r) > 1 else "",
                                             "where": r[2] if len(r) > 2 else ""})
            out["opens_span"] = (s, e)
            continue
        m = re.match(r"^(WF-\d+)\s*[·—–:-]\s*(.+)$", title)
        sc = {"id": m.group(1) if m else "", "name": m.group(2).strip() if m else title, "title": title, "line": s + 1,
              "meta": {}, "header": None, "rows": [], "ok": bool(m)}
        for k in range(s + 1, e):
            mm = re.match(r"^\s*[-*]\s+\*\*([^*:]+?):?\*\*:?\s*(.*)$", lines[k])
            if mm and mm.group(1).strip() in ("Used in", "Code", "Spec", "Calls"):
                val, j = mm.group(2).strip(), k + 1
                # an indented line that is not a list item or a table row continues the line above (a long Calls line)
                while j < e and lines[j][:1] in (" ", "\t") and lines[j].strip() and lines[j].lstrip()[:1] not in ("-", "*", "|"):
                    val, j = val + " " + lines[j].strip(), j + 1
                sc["meta"][mm.group(1).strip()] = (k + 1, val)
        for ln, header, rows, _ in read_tables(lines, s, e):
            if header and header[0] == "ID":
                sc["header"] = (ln, header)
                sc["rows"] = [{"line": rl, "cells": r, **{h: (r[i].strip() if i < len(r) else "") for i, h in enumerate(WF_HEADER)}}
                              for rl, r in rows]
                break
        out["screens"].append(sc)
    return out


def parse_contracts(root: Path):
    """contracts.md (L0, 4.0.0): one '## CT-nn · <name>' section per operation a system provides, with the
    lines '- **Provider:**', '**Kind:**', '**Operation:**' (several keys separated by ';'), '**What it
    does:**', '**Source:**', then a field table and an error-code table; '## Retired IDs' last. None when
    the file does not exist."""
    f = root / CONTRACTS_FILE
    if not f.is_file():
        return None
    lines = f.read_text(encoding="utf-8-sig").splitlines()
    out = {"lines": lines, "contracts": [], "retired": [], "problems": []}
    for title, s, e in split_sections(lines, 2):
        if title.lower().startswith("retired ids"):
            out["retired"] += parse_retired(lines, s + 1, e)
            continue
        m = re.match(r"^(CT-\d+)\s*[·—–:-]\s*(.+)$", title)
        if not m:
            out["problems"].append((s + 1, "section '%s' is no Contract: write '## CT-nn · <name>'" % title))
            continue
        ct = {"id": m.group(1), "name": m.group(2).strip(), "line": s + 1, "meta_line": {},
              "provider": "", "kind": "", "operations": [], "what": "", "source": "", "fields": [], "errors": []}
        for k in range(s + 1, e):
            mm = re.match(r"^\s*[-*]\s+\*\*([^*:]+?):?\*\*:?\s*(.*)$", lines[k])
            if mm and mm.group(1).strip() in CT_META:
                label, val = mm.group(1).strip(), mm.group(2).strip()
                ct["meta_line"][label] = k + 1
                if label == "Operation":
                    ct["operations"] += [x.strip().strip("`").strip() for x in val.split(";") if x.strip()]
                else:
                    ct[{"Provider": "provider", "Kind": "kind", "What it does": "what", "Source": "source"}[label]] = val
        for ln, header, rows, _ in read_tables(lines, s, e):
            if header == CT_FIELD_HEADER:
                ct["fields"] += [{"line": rl, "field": r[0].strip().strip("`"), "direction": r[1].strip() if len(r) > 1 else "",
                                  "type": r[2].strip() if len(r) > 2 else "", "mo": r[3].strip() if len(r) > 3 else "",
                                  "meaning": r[4].strip() if len(r) > 4 else ""} for rl, r in rows]
            elif header == CT_ERROR_HEADER:
                # several codes in one cell (`430`, `530`) are one row each; any other text is one code as written
                ct["errors"] += [{"line": rl, "code": code, "when": r[1].strip() if len(r) > 1 else "",
                                  "chain": r[2].strip() if len(r) > 2 else ""} for rl, r in rows
                                 for code in (re.findall(r"`([^`]+)`", r[0]) if CODES_RE.fullmatch(r[0].strip()) else [r[0].strip().strip("`")])]
            elif header:
                out["problems"].append((ln, "%s: table header must be %s or %s" % (
                    ct["id"], " | ".join(CT_FIELD_HEADER), " | ".join(CT_ERROR_HEADER))))
        out["contracts"].append(ct)
    return out


def parse_calls(root: Path):
    """The calls tables: {"diagrams/<code>/<flow>.bpmn": {path, title, trace, rows, problems}} for every
    diagrams/**/<flow>.calls.md. A row is {line, runs, new, call, what, when, step, source}; `—` in What, When and
    Step reads as "", and Runs `background (new)` as `background` with new set. Problems are (line, message)."""
    out = {}
    for f in sorted((root / "diagrams").rglob("*" + CALLS_SUFFIX)) if (root / "diagrams").is_dir() else []:
        rel = f.relative_to(root).as_posix()
        lines = f.read_text(encoding="utf-8-sig").splitlines()
        got = {"path": rel, "title": "", "trace": "", "rows": [], "problems": []}
        for line in lines:
            m = HEAD_RE.match(line)
            if m and not got["title"]:
                got["title"] = m.group(2).strip()
            if line.startswith("Trace:") and not got["trace"]:
                got["trace"] = line[len("Trace:"):].strip()
        tables = read_tables(lines, 0, len(lines))
        if not tables:
            got["problems"].append((1, "no calls table: write one with the header " + " | ".join(CALLS_HEADER)))
        for ln, header, rows, _ in tables:
            if header != CALLS_HEADER:
                got["problems"].append((ln, "the header must be " + " | ".join(CALLS_HEADER)))
                continue
            for rl, r in rows:
                if len(r) != len(CALLS_HEADER):
                    got["problems"].append((rl, "the row has %d cells, not %d (write a `|` inside a cell as `\\|`)" % (
                        len(r), len(CALLS_HEADER))))
                    continue
                row = dict(zip(("runs", "call", "what", "when", "step", "source"), (x.strip() for x in r)), line=rl)
                for k in ("what", "when", "step"):
                    if row[k] in ("—", "-"):
                        row[k] = ""
                row["new"] = row["runs"] == "background (new)"
                if row["new"]:
                    row["runs"] = "background"
                got["rows"].append(row)
        if not got["rows"] and not got["problems"]:
            got["problems"].append((1, "the calls table has no row"))
        out[rel[:-len(CALLS_SUFFIX)] + ".bpmn"] = got
    return out


def parse_tables(root: Path):
    """reference/_tables.md: what kind of data each database table holds, approved once by the Tech Lead:
    {"rows": {table: {group, why, line}}, "approved": "<who>, YYYY-MM-DD", "problems": [(line, message)]},
    or None when the store has none."""
    f = root / TABLES_FILE
    if not f.is_file():
        return None
    lines = f.read_text(encoding="utf-8-sig").splitlines()
    out = {"rows": {}, "approved": "", "problems": []}
    for line in lines:
        m = re.match(r"^\s*(?:\*\*)?Approved:(?:\*\*)?\s*(.+)$", line)
        if m:
            out["approved"] = m.group(1).strip()
            break
    for ln, header, rows, _ in read_tables(lines, 0, len(lines)):
        if header != TABLES_HEADER:
            out["problems"].append((ln, "the header must be " + " | ".join(TABLES_HEADER)))
            continue
        for rl, r in rows:
            r = (r + [""] * 3)[:3]
            table, group = bare_cell(r[0]), r[1].strip().lower()
            if group not in TABLE_GROUPS:
                out["problems"].append((rl, "`%s`: Group must be one of %s" % (table, ", ".join(TABLE_GROUPS))))
                continue
            out["rows"][table] = {"group": group, "why": r[2].strip(), "line": rl}
    return out


ERRORS_FILE = "reference/error-codes.md"
ERR_HEADER = ["Code", "Name", "Title (vi)", "Message (vi)", "Message (en)", "Source"]
ERR_MAP_HEADER = ["From", "To", "Source"]


def parse_error_codes(root: Path):
    """reference/error-codes.md: {"codes": {code: [{repo, name, title, vi, en, source}, …]},
    "maps": [{from, to, repo, source}]}, or None when there is none. A code keeps every row: the same
    code in several repos, or several messages of one code in one repo."""
    f = root / ERRORS_FILE
    if not f.is_file():
        return None
    lines = f.read_text(encoding="utf-8-sig").splitlines()
    out, own = {"codes": {}, "maps": [], "problems": []}, not old_extract(lines)
    for title, s, e in [("", 0, first_section(lines))] + split_sections(lines, 2):
        for ln, header, rows, _ in read_tables(lines, s, e):
            if header not in (ERR_HEADER, ERR_MAP_HEADER) or not title:
                if own or header[:1] in (ERR_HEADER[:1], ERR_MAP_HEADER[:1]):
                    out["problems"].append((ln, own_table(title, [ERR_HEADER, ERR_MAP_HEADER])))
                continue
            if own:
                out["problems"] += [(rl, "the row has %d cells, the table has %d columns" % (len(r), len(header))) for rl, r in rows if len(r) != len(header)]
            if header == ERR_HEADER:
                for _, r in rows:
                    r = (r + [""] * 6)[:6]
                    code = r[0].strip().strip("`")
                    out["codes"].setdefault(code, []).append({"repo": title, "name": bare_cell(r[1]), "title": r[2].strip(),
                                                              "vi": r[3].strip(), "en": r[4].strip(), "source": bare_cell(r[5])})
            elif header == ERR_MAP_HEADER:
                out["maps"] += [{"from": r[0].strip().strip("`"), "to": r[1].strip().strip("`"), "repo": title,
                                 "source": bare_cell(r[2])} for _, r in rows if len(r) >= 3]
    out["problems"] += unread(lines, own and not out["codes"] and not out["maps"])
    return out


def load_store(root: Path):
    store = {"root": root, "index": None, "domains": [], "glossary": None, "issues": None, "bpmn": {}}
    if (root / "index.md").exists():
        store["index"] = parse_index(root / "index.md")
    ddir = root / "domains"
    if ddir.is_dir():
        for p in sorted(ddir.glob("*.md")):
            store["domains"].append(parse_domain(p, p.relative_to(root).as_posix()))
    store["glossary"] = parse_simple_table(root / GLOSSARY)
    store["issues"] = parse_simple_table(root / "issues.md", "ID")
    store["datamodel"] = parse_relations(root)
    store["logical"] = parse_logical(root)
    store["wireframes"] = parse_wireframes(root)
    store["cfgref"] = parse_config_ref(root)
    store["prodcfg"] = parse_prodcfg(root)
    store["contracts"] = parse_contracts(root)
    store["errors"] = parse_error_codes(root)
    store["calls"] = parse_calls(root)
    store["tables"] = parse_tables(root)
    return store


def resolve(base_rel, ref):
    import posixpath
    return posixpath.normpath(posixpath.join(posixpath.dirname(base_rel), ref))


def source_files(root: Path):
    """Every hand-written source file of the store (what the views are built from)."""
    out = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if not p.is_file() or rel.startswith(("views/", ".")) or "/." in rel:
            continue
        if rel in ("index.html", "llms.txt"):
            continue
        if rel.startswith("shared/") and rel != GLOSSARY:  # other BA/PM files are not store sources
            continue
        if p.suffix.lower() in (".md", ".bpmn", ".svg"):
            out.append(p)
    return out
