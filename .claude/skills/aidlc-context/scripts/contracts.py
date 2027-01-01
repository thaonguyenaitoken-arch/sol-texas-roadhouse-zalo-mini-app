"""Contracts: one operation a system provides to others, written once in contracts.md; a touchpoint is a
caller's use of it. This module checks the Contracts against the store itself (system table, touchpoints, the routines
of the schema dumps); whether a Contract says what the code does is read, not checked."""
import re
from pathlib import Path

from store import read_tables

KEY_RE = re.compile(r"^(?P<src>[^·]+?)\s*·\s*(?P<kind>[a-z]+)\s*·\s*(?P<name>.+)$")
MESSAGE_KINDS = {"kafka", "file", "email"}   # a message may be written from its provider (checks.py)


def key_of(text: str):
    """(source, kind, name) of an Operation key `core_bank_go · http · GET /banking/v1/banks`, or None."""
    m = KEY_RE.match(text.strip().strip("`"))
    return (m.group("src").strip(), m.group("kind").lower(), m.group("name").strip()) if m else None


def routines(root: Path) -> set:
    """Names of the functions and procedures the schema dumps declare (reference/db-routines*)."""
    out = set()
    ref = root / "reference"
    for f in sorted(list(ref.glob("db-routines.md")) + list(ref.glob("db-routines/*/*.md"))) if ref.is_dir() else []:
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        for _, header, rows, _ in read_tables(lines, 0, len(lines)):
            if header[:1] == ["Routine"]:
                out |= {r[0].strip().strip("`") for _, r in rows if r}
    return out


def fields_used(cell: str) -> list:
    """Field names in a `Fields used` cell: backticked or comma-separated; `—` and OPEN notes are none."""
    c = (cell or "").strip()
    if c in ("", "—", "-") or "OPEN" in c:
        return []
    names = re.findall(r"`([^`]+)`", c)
    return names if names else [x.strip() for x in c.split(",") if x.strip()]


CHAIN_SPLIT_RE = re.compile(r"\s*(?:→|->)\s*")


def check_contracts(store, A, R, systems, zones):
    """contracts.md against the skeleton and the touchpoints; fills A["contracts"]."""
    root = store["root"]
    src = store.get("contracts") or {"contracts": [], "retired": [], "problems": []}
    cts, rts = A["cts"], routines(root)
    f = "contracts.md"
    for ln, msg in src["problems"]:
        R.err("%s:%d" % (f, ln), msg)
    for r in src["retired"]:
        if r["old"] in cts:
            R.err("%s:%d" % (f, r["line"]), "%s is listed as retired but is still a live Contract (ids are never reused)"
                  % r["old"])
        if r.get("new", "").strip() in ("", "—", "-"):
            R.err("%s:%d" % (f, r["line"]), "retired %s: write its replacement or a reason ('- %s → <new id or reason>', RC-14)"
                  % (r["old"], r["old"]))
        for new in re.findall(r"CT-\d+", r.get("new", "")):
            if new not in cts:
                R.warn("%s:%d" % (f, r["line"]), "retired %s points to %s, which does not exist" % (r["old"], new))
    taken = {}
    for c in src["contracts"]:
        w = "%s:%d" % (f, c["line"])
        for label in ("Provider", "Kind", "Operation", "What it does", "Source"):
            if label not in c["meta_line"]:
                R.err(w, "%s: no '- **%s:** …' line" % (c["id"], label))
        if c["provider"] and systems and c["provider"] not in systems:
            R.err(w, "%s: Provider %r is not in the system table of index.md" % (c["id"], c["provider"]))
        partner = zones.get(c["provider"]) == "external"
        for op in c["operations"]:
            k = key_of(op)
            if not k:
                R.err(w, "%s: Operation %r is not '<repo> · <kind> · <name>'" % (c["id"], op))
                continue
            if op in taken:
                R.err(w, "%s: Operation %s is already %s; one operation, one Contract" % (c["id"], op, taken[op]))
            taken[op] = c["id"]
            if not partner and k[1] in ("procedure", "function") and rts and k[2] not in rts:
                R.err(w, "%s: Operation %s is not in reference/db-routines" % (c["id"], op))
        names = [x["field"] for x in c["fields"]]
        for x in c["fields"]:
            if x["direction"] not in ("sent", "received", "both", "—"):
                R.err("%s:%d" % (f, x["line"]), "%s: Direction of %s is %r; write sent, received or both"
                      % (c["id"], x["field"], x["direction"]))
        if len(set(names)) != len(names):
            R.err(w, "%s: a field is listed twice" % c["id"])
    errors = store.get("errors")
    if errors:   # two files of the store: a code with no row is a typo, or its words are still to be copied from the code
        known = set(errors["codes"]) | {m[k] for m in errors["maps"] for k in ("from", "to")}
        lost = {}
        for c in src["contracts"]:
            for e in c["errors"] if zones.get(c["provider"]) != "external" else ():
                if e["code"] not in known and e["code"] not in ("", "—", "-"):
                    lost.setdefault(e["code"], c["id"])
        if lost:
            R.warn(f, "%d error code(s) have no row in reference/error-codes.md (a typo, or the words users see are not copied "
                   "from the code yet): %s" % (len(lost), ", ".join("%s (%s)" % x for x in lost.items())))
    tps_by_ct = {}
    for t in A["tps"].values():
        tps_by_ct.setdefault(t["Contract"].strip(), []).append(t["ID"])
    for c in src["contracts"]:
        if not tps_by_ct.get(c["id"]):
            R.info.append("%s (%s): no touchpoint uses it — shown as 'chưa rõ ai gọi'" % (c["id"], c["name"]))
    A["contracts"] = {"by_id": cts, "tps_by_ct": tps_by_ct}


def caller_of(t, ct) -> str:
    """The system that uses a Contract through touchpoint t: its From, or its To when a message (Kafka, File,
    Email) is written the way the data flows, from the Provider."""
    if ct and ct["kind"].strip().lower() in MESSAGE_KINDS and t["from"] == ct["provider"]:
        return t["to"]
    return t["from"]


def seq_cells(t, ct):
    """A touchpoint as a sequence diagram reads it (touchpoints-and-diagrams.md §2): the API cell is
    the Contract's Kind then the Differs cell (`Kafka` is asynchronous, `(async)`, `(ack)`), the Fields
    received are the received fields the touchpoint uses — every received field of the Contract when
    Fields used names none."""
    if not ct:
        return t
    rec = [x["field"] for x in ct["fields"] if x["direction"] in ("received", "both")]
    used = fields_used(t.get("Fields used", ""))
    got = [x for x in rec if x in used] if used else rec
    differs = t.get("Differs from contract", "").strip()
    return dict(t, **{"API / RPC / procedure": ct["kind"] + ("" if differs in ("", "—", "-") else " " + differs),
                      "Fields received": ", ".join(got) or "—"})
