"""Minimal reader of a project-context store (`project-hub/project-context/`) for `bpmn.py check --store`.

Reads only what the checks need: the person roles and system names of the System table in
`index.md`, the rule/touchpoint/contract ids written in the store pages, and the BPMN flow
files per domain. No contract checks (that is `aidlc-context`'s job).

The table-reading helpers (`cells`, `is_sep`) are copied from
the store skill `aidlc-context` (scripts/store.py): nothing is
imported from that skill. The people rule (System rows with Zone `person`) follows checks.py
(lines 176-181). The id pattern `REF_RE` comes from bpmnlib.py.
"""
import re
from collections import namedtuple
from pathlib import Path

from bpmnlib import REF_RE

HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")  # store.py
FENCE_RE = re.compile(r"^\s*```")

Store = namedtuple("Store", "root people systems known flows names", defaults=(None,))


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


def _clean(cell):
    return cell.strip().strip("`").strip()


def _read(path):
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as e:
        raise ValueError("%s: not UTF-8 (%s)" % (path, e))


def _first_system_table(text):
    """The first table outside code fences whose header has `System` and `Zone`, or, when none has,
    the first one with `System`. Returns ([(system, zone)], has_zone); later tables are ignored."""
    lines = text.splitlines()
    fenced, found = False, {}
    i = 0
    while i < len(lines) - 1:
        if FENCE_RE.match(lines[i]):
            fenced = not fenced
        if not fenced and lines[i].lstrip().startswith("|") and is_sep(lines[i + 1]):
            header = [h.strip() for h in cells(lines[i])]
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            if "System" in header:
                s = header.index("System")
                z = header.index("Zone") if "Zone" in header else None
                names = [(_clean(r[s]), _clean(r[z]) if z is not None and z < len(r) else "") for r in rows if s < len(r)]
                names = [(n, zone) for n, zone in names if n]
                key = "zone" if z is not None else "plain"
                found.setdefault(key, (names, z is not None))
        else:
            i += 1
    names, has_zone = found.get("zone") or found.get("plain") or ([], False)
    return names, has_zone


def _without_retired(text):
    """`text` minus every `Retired IDs` block (its heading up to the next heading of the same or a
    higher level): a retired id is not known, so `check --store` reports it as unknown."""
    out, skip, fenced = [], None, False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        m = None if fenced else HEAD_RE.match(line)
        if m:
            level = len(m.group(1))
            if skip is not None and level <= skip:
                skip = None
            if skip is None and re.sub(r"^\d+(\.\d+)*\.?\s+", "", m.group(2)).lower().startswith("retired ids"):
                skip = level
        if skip is None:
            out.append(line)
    return "\n".join(out)


def _case_ids(text):
    """`<SR id>/<first cell>` for each row of the first table under a `### <CODE>-SRnn` heading: the
    case ids `aidlc-context` builds from the decision table (store.py parse_sr_block, checks.py ~201)
    when the literal `CODE-SRnn/Cn` is never written in the text."""
    lines = text.splitlines()
    out, fenced, sid, state = set(), False, None, 0  # state 0 before table, 1 in table, 2 after
    for i, line in enumerate(lines):
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        m = HEAD_RE.match(line)
        if m:
            h = re.match(r"([A-Z][A-Z0-9]*-SR\d+)(?!\w)", m.group(2))
            sid, state = (h.group(1) if h else None), 0
        elif sid and state < 2:
            if line.lstrip().startswith("|"):
                if state == 0:
                    state = 1  # header row; the separator and the rows follow
                elif not is_sep(line):
                    first = _clean(cells(line)[0])
                    if first:
                        out.add("%s/%s" % (sid, first))
            elif state == 1:
                state = 2
    return out


def load(store_dir):
    """Read `store_dir` into a Store. A store without `index.md` raises ValueError naming the path;
    so does a file that is not UTF-8. `people` and `systems` are frozensets; ids under a `Retired IDs`
    heading are not in `known` unless the id is live elsewhere. A System table without a Zone column
    gives all its System values in `systems` and no `people`."""
    root = Path(store_dir)
    index = root / "index.md"
    if not index.is_file():
        raise ValueError("not a project-context store: %s not found" % index)
    index_text = _read(index)
    rows, has_zone = _first_system_table(index_text)
    people = frozenset(s for s, z in rows if has_zone and z == "person")
    systems = frozenset(s for s, _ in rows)

    pages = [index_text]
    domains = root / "domains"
    if domains.is_dir():
        pages += [_read(p) for p in sorted(domains.glob("*.md"))]
    contracts = root / "contracts.md"
    if contracts.is_file():
        pages.append(_read(contracts))
    live = [_without_retired(text) for text in pages]
    known = frozenset({m for text in live for m in REF_RE.findall(text)}.union(*(_case_ids(text) for text in live)))

    flows = {}
    diagrams = root / "diagrams"
    if diagrams.is_dir():
        for d in sorted(p for p in diagrams.iterdir() if p.is_dir()):
            files = sorted(d.glob("*.bpmn"))
            if files:
                flows[d.name.upper()] = files
    return Store(root, people, systems, known, flows, _names(root / "views" / "id-registry.txt"))


def _names(registry):
    """{id: [names]} of the live rule, touchpoint and Contract ids in the registry `ctx.py build` writes
    (`<id>\tlive\t<name>[\t<rule>]`). A BR is named by its Rule sentence (the fourth field), since several
    BRs share a Topic; a BR of a registry written before AI-DLC 2.1 has no Rule and
    is left out, so its cited name is not compared. None when the store has no registry."""
    if not registry.is_file():
        return None
    out = {}
    for line in _read(registry).splitlines():
        parts = line.split("\t")
        if len(parts) < 3 or parts[1] != "live" or "#" in parts[0]:
            continue
        if re.search(r"-BR\d+$", parts[0]):
            if len(parts) > 3 and parts[3].strip():
                out[parts[0]] = [parts[3]]
        elif parts[2].strip():
            out[parts[0]] = [parts[2]]
    return out
