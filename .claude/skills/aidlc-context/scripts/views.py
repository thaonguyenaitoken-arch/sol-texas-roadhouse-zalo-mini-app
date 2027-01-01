"""Generate every view of the store from its sources. Pure function of the sources: same input,
same bytes out (no timestamps), so `ctx.py check` can compare files on disk with a fresh render
and report a stale view (RV-05)."""
import hashlib
import html
import json
import re
import unicodedata
from pathlib import Path

import bpmnlib
import checks
import contracts
import dmnlib
import flowcalls
import mdhtml
import prodcfg
import svglib
from store import GLOSSARY, KDC_MARKS, PII_LABELS, WIREFRAMES_FILE, LOGICAL_FILE, heading_line, source_files

ASSETS = Path(__file__).resolve().parent.parent / "assets"
BPMN_JS = "https://cdn.jsdelivr.net/npm/bpmn-js@17.11.1/dist"
DMN_JS = "https://cdn.jsdelivr.net/npm/dmn-js@17.12.2/dist"


def source_hash(root):
    h = hashlib.sha256()
    for f in source_files(root):
        h.update(f.relative_to(root).as_posix().encode())
        h.update(b"\0")
        h.update(f.read_bytes().replace(b"\r\n", b"\n"))
        h.update(b"\0")
    return h.hexdigest()[:16]


def section_md(d, name):
    if name not in d["sections"]:
        return ""
    s, e = d["sections"][name]
    return "\n".join(d["lines"][s + 1:e])


def fname(s):
    """File-name slug: accents dropped ('Mã quà' -> 'ma-qua')."""
    s = unicodedata.normalize("NFKD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower() or "x"


def marker_id(path):
    """Arrowhead marker id of one generated SVG: index.html shows many SVGs inline, and url(#id) takes the
    first match in the page, which may sit in a hidden view."""
    return "m-" + fname(Path(path).stem)


def rec_class(v):
    v = v.strip()
    if v.startswith(("lệch", "chỉ tài liệu")):
        return "bad"
    if v.startswith("chỉ code"):
        return "warn"
    return "ok" if v.startswith("khớp") else ""


def steps_name(rel):
    """views/<name>.steps.md of one BPMN: its path under diagrams/ with '/' as '-'
    (diagrams/dep/nap-tien.bpmn -> dep-nap-tien)."""
    p = Path(rel)
    parts = list(p.parent.parts)
    if parts and parts[0] == "diagrams":
        parts = parts[1:]
    return "-".join(parts + [p.stem])


def flows_table(code, rows):
    """The Flows table of a domain's Overview: the domain's capabilities, one row per flow, generated
    from its flow files: Flow (the collaboration's name; opens the flow in
    Process) · Who takes part (role › interface) · What it does (the collaboration's documentation)."""
    if not rows:
        return '<p class="muted">No flow file is listed in this domain\'s Process block.</p>'
    body = "".join(
        '<tr><td><a class="ref" href="#%s/process/%s" data-flow="%s" data-domain="%s">%s</a></td><td>%s</td><td>%s</td></tr>' % (
            html.escape(code), html.escape(r["id"]), html.escape(r["id"]), html.escape(code), html.escape(r["name"]),
            "<br>".join(html.escape(x) for x in r["people"]) or '<span class="muted">no person</span>',
            html.escape(r["desc"]) or '<span class="muted">—</span>')
        for r in rows)
    return ('<div class="tw"><table class="t flows"><thead><tr><th>Flow</th><th>Who takes part</th><th>What it does</th>'
            "</tr></thead><tbody>%s</tbody></table></div>" % body)


def split_lead(md):
    """(lead paragraph, rest) of the Overview section: the Flows table goes right after the lead."""
    lines = md.splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].lstrip().startswith(("#", "**Not here")):
        return "", md   # no lead paragraph: the check reports it
    j = i
    while j < len(lines) and lines[j].strip() and not lines[j].lstrip().startswith("#"):
        j += 1
    return "\n".join(lines[:j]), "\n".join(lines[j:])


MARK_CLASS = {"✓": "ok", "○": "", "⚠": "bad"}


def pii(html_text):
    """The personal-data label of a description, shown as a chip."""
    for lab in PII_LABELS:
        html_text = html_text.replace("<strong>%s</strong>" % lab, '<span class="pii">%s</span>' % lab)
    return html_text


def kdc_table(k, inl):
    """Key data concepts in the new form as one table: a group of rows per field, the field row first
    (Where in data and Defined in span the group), then one row per value with its mark."""
    rows = []
    for f in k["fields"]:
        n = len(f["values"])
        span = ' rowspan="%d"' % (n + 1) if n else ""
        where = f["where"].strip().strip("`")
        rows.append('<tr class="fld" id="kdc-%s"><td class="where"%s><code>%s</code></td><td>%s</td><td>%s</td><td></td>'
                    '<td class="muted"%s>%s</td></tr>' % (html.escape(where), span, html.escape(where),
                                                          inl(f["value"]) if not n else "", pii(inl(f["desc"])), span,
                                                          inl(f["defined"])))
        for v in f["values"]:
            m = v["mark"].strip()
            rows.append('<tr class="val"><td>%s</td><td>%s</td><td class="mark"><span class="mk %s" title="%s">%s</span></td></tr>'
                        % (inl(v["value"]), inl(v["desc"]), MARK_CLASS.get(m, ""), html.escape(KDC_MARKS.get(m, "")),
                           html.escape(m)))
    legend = " · ".join("%s %s" % (m, t) for m, t in KDC_MARKS.items())
    marks = '<p class="muted">Marks: %s</p>' % inl(k["marks"]["text"]) if k["marks"] else ""
    return ('%s<p class="muted">%s</p><div class="tw"><table class="t kdc"><thead><tr><th>Where in data</th><th>Values</th>'
            '<th>Description</th><th>Mark</th><th>Defined in</th></tr></thead><tbody>%s</tbody></table></div>'
            % (marks, html.escape(legend), "".join(rows)))


def state_table(lc, rows, inl, erd_tables):
    """The transition table under a state diagram: where in the data the state is kept (table, column and
    note; table is the ERD's name of it when the ERD has it, so the view can open its panel; whereHtml when
    the line names no table, e.g. an OPEN) and the value of each From and To state there, read from the
    Value column (the value of a To state; a From state takes the value of the row that leads to it)."""
    wh = lc.get("where")
    vals = {}
    for r in rows:
        v = r.get("Value", "").strip()
        if r.get("To") != "(end)" and v and v not in ("—", "-"):
            vals.setdefault(r.get("To"), inl(v))
    table = column = note = ""
    if wh and wh["table"]:
        table, column = wh["table"], wh["column"]
        if table not in erd_tables:
            hits = [t for t in erd_tables if t.split(".")[-1] == table.split(".")[-1]]
            table = hits[0] if len(hits) == 1 else table
        note = wh["note"].replace("`", "")      # shown as plain text
    return {"table": table, "column": column, "note": note, "whereHtml": inl(wh["text"]) if wh and not table else "",
            "rows": [{"from": r.get("From", ""), "event": inl(r.get("Event", "")), "to": r.get("To", ""),
                      "rules": inl(r.get("Rules", "")), "fromVal": vals.get(r.get("From"), ""),
                      "toVal": vals.get(r.get("To"), "")} for r in rows]}


def data_section(d, ctx):
    """Data & states of a domain: the page's Markdown, with Key data concepts drawn as
    the grouped data dictionary. The state tables are left out: the view draws each under its diagram
    (heading, 'Where in data:' line and table; other text around them stays)."""
    k = d["kdc"]
    s0, e0 = d["sections"]["Data & states"]
    skip = set()
    for lc in d["lifecycles"]:
        skip.add(heading_line(d["lines"], lc["line"]) - 1)
        if lc.get("where"):
            skip.add(lc["where"]["line"] - 1)
        skip.update(range(lc["line"] - 1, (lc["rows"][-1]["line"] if lc["rows"] else lc["line"] + 1)))
    if not k:
        return mdhtml.render("\n".join(l for i, l in enumerate(d["lines"][s0 + 1:e0], s0 + 1) if i not in skip), ctx)
    a, b = k["span"]
    if k["marks"]:
        skip.add(k["marks"]["line"] - 1)
    before = "\n".join(l for i, l in enumerate(d["lines"][s0 + 1:a], s0 + 1) if i not in skip)
    after = "\n".join(l for i, l in enumerate(d["lines"][b:e0], b) if i not in skip)
    return mdhtml.render(before, ctx) + kdc_table(k, lambda s: mdhtml.inline(s, ctx)) + mdhtml.render(after, ctx)


def wireframes_data(wf, known, svgs):
    """The Wireframes page (L0): one entry per screen with its controls; ids and links as chips."""
    local = {o["id"] for o in wf["opens"]}
    ctx = mdhtml.Ctx(WIREFRAMES_FILE, "WF", known, local, svgs)
    inl = lambda s: mdhtml.inline(s, ctx)
    out = {"lead": inl(wf["lead"]) if wf["lead"] else "", "screens": [],
           "opens": {o["id"]: {"question": inl(o["question"]), "where": inl(o["where"])} for o in wf["opens"]}}
    for sc in wf["screens"]:
        if not sc["ok"]:
            continue
        rows = []
        for r in sc["rows"]:
            rec = inl(r.get("Reconciliation", ""))
            if r.get("card"):
                code, card = r["card"]
                rec = rec.replace(card, '<a class="ref" data-ref="%s" data-domain="%s">%s</a>' % (card, code, card), 1)
            rows.append({"cells": [inl(r.get(h, "")) for h in ("ID", "Component", "Type", "M/O", "Data type", "Validation",
                                                                 "Rule", "Behavior")],
                         "rec": rec, "recClass": rec_class(r.get("Reconciliation", "")), "source": inl(r.get("Source", ""))})
        out["screens"].append({"id": sc["id"], "name": sc["name"], "used": sc.get("used", []), "open": sc.get("open", False),
                               "code": inl(sc["meta"].get("Code", (0, ""))[1]), "spec": inl(sc["meta"].get("Spec", (0, ""))[1]),
                               "calls": inl(sc["meta"].get("Calls", (0, ""))[1]),
                               "rows": rows})
    return out


def systems_table(idx):
    rows = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % tuple(
        html.escape(s.get(k, "")) for k in ("System", "Role", "Status", "Zone")) for s in idx["systems"])
    return ('<div class="tw"><table class="t"><thead><tr><th>System</th><th>Role</th><th>Status</th><th>Zone</th></tr>'
            "</thead><tbody>%s</tbody></table></div>" % rows)


def generate(store, A, R):
    """Return {relative path: text} for every generated file. Geometry problems of the script-drawn
    diagrams go to R.warnings (RV-01 b): a picture the script could not place well never fails the build,
    so the content is never bent to fit it; crossings and bends to R.info."""
    root = store["root"]
    idx = store["index"]
    out = {}
    svgs = {f.relative_to(root).as_posix(): f.read_text(encoding="utf-8")
            for f in root.rglob("*.svg") if not f.relative_to(root).as_posix().startswith("views/")}

    L = A.get("landscape") or {"nodes": [], "edges": [], "node_of": {}, "product": "Product"}
    svg, problems, stats = svglib.landscape("System landscape: %s" % L["product"], L,
                                           "People and one box per system, coloured by zone (core, core-module, shared, "
                                           "external); one line per pair, labelled. Solid: calls; dashed: reads data.",
                                           mid=marker_id("views/system-map.svg"))
    people = A.get("people", frozenset())
    out["views/system-map.svg"] = svg
    R.warnings.extend("views/system-map.svg: " + p for p in problems)
    size = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    R.info.append("System landscape: %d crossing(s), %d bend(s), line length %d px, %s px"
                  % (stats["crossings"], stats["bends"], stats["length"], "×".join(size.groups()) if size else "?"))
    known = A["known"]
    data = {"title": idx["product"] if idx else "Project context", "hash": source_hash(root),
            "freshness": idx["freshness"] if idx else [], "domains": [], "notBuilt": [],
            "ids": {}, "systems": [{"name": s["System"], "role": s.get("Role", ""), "status": s.get("Status", ""),
                                    "zone": s.get("Zone", "")} for s in (idx["systems"] if idx else [])]}
    for i in A["brs"]:
        data["ids"][i] = ["br", A["brs"][i]["domain"]]
    for i in A["srs"]:
        data["ids"][i] = ["sr", A["srs"][i]["domain"]]
    for i, s in A["cases"].items():
        data["ids"][i] = ["case", s["domain"]]
    for i, t in A["tps"].items():
        data["ids"][i] = ["tp", t["domain"]]
    for i in A.get("cts", {}):
        data["ids"][i] = ["ct", "L0"]
    data["contracts"], data["errors"] = contracts_data(store, A, inl_of(store, A))

    svgs["views/system-map.svg"] = out["views/system-map.svg"]
    data["systemMap"] = out["views/system-map.svg"]
    # one product-wide ERD; #ERD/<CODE> highlights the tables of one domain
    data["erd"] = None
    E = A.get("erd")
    if E:
        p = "views/erd.svg"
        out[p], problems, st = svglib.erd("Data model: %s" % E["product"], E,
                                          "Tables named in the domains' Key data concepts. Solid: a relation the code or "
                                          "the database declares; dashed: a logical reference the store states. Crow's "
                                          "foot: many; bar: one; label: the joining column.", mid=marker_id(p))
        R.warnings.extend(p + ": " + x for x in problems)
        size = re.search(r'viewBox="0 0 (\d+) (\d+)"', out[p])
        R.info.append("ERD: %d table(s), %d line(s) (%d dashed), %d crossing(s), %d bend(s), line length %d px, %s px%s"
                      % (len(E["tables"]), len(E["edges"]), sum(1 for e in E["edges"] if e["dashed"]), st["crossings"],
                         st["bends"], st["length"], "×".join(size.groups()) if size else "?",
                         ", %d label(s) left out for want of room" % st["unlabeled"] if st["unlabeled"] else ""))
        doms = {}
        for t in E["tables"]:
            for c in t["domains"]:
                doms.setdefault(c, []).append(t["name"])
        data["erd"] = {"svg": out[p], "domains": doms, "tables": E["detail"]}
    issue_ids = {r["ID"] for r in (store["issues"] or {"rows": []})["rows"]}
    data["wf"] = wireframes_data(store["wireframes"], known, svgs) if store.get("wireframes") else None
    if idx:
        ctx = mdhtml.Ctx("index.md", "", known, issue_ids, svgs)
        # the lead sentence under the H1 has no heading of its own
        parts = ["<p>%s</p>" % mdhtml.inline(idx["lead"], ctx)] if idx["lead"] else []
        for name in idx["section_order"]:
            s, e = idx["sections"][name]
            if name == "System landscape":
                parts.append("<h2>System landscape</h2><!--LANDSCAPE-->" + systems_table(idx))
                continue
            parts.append("<h2>%s</h2>" % html.escape(name) + mdhtml.render("\n".join(idx["lines"][s + 1:e]), ctx))
        data["l0"] = "".join(parts)
        ob = A.get("overview_bpmn")
        if ob:
            out["views/%s.steps.md" % steps_name(ob["rel"])] = bpmnlib.steps_md(ob["rel"], ob["root"], Path(ob["rel"]).name)
            data["l0bpmn"] = ob["text"]
            data["l0elements"] = bpmnlib.element_info(ob["root"])
            for el in ob["root"].iter(bpmnlib.B + "callActivity"):
                if el.get("id") in data["l0elements"]:
                    data["l0elements"][el.get("id")]["called"] = el.get("calledElement") or ""
        listed = {d["code"] for d in store["domains"]}
        data["notBuilt"] = [{"code": r.get("Code"), "title": r.get("Domain", r.get("Code"))}
                            for r in idx["domains"] if r.get("Code") not in listed]
    for name, rel in (("glossary", GLOSSARY), ("issues", "issues.md")):
        f = root / rel
        data[name] = mdhtml.render(f.read_text(encoding="utf-8"), mdhtml.Ctx(rel, "", known, issue_ids, svgs)) if f.exists() else ""

    llms_domains = []
    for d in store["domains"]:
        code = d["code"]
        local = {c["id"] for c in d["cards"]} | {o["id"] for o in d["opens"]}
        ctx = mdhtml.Ctx(d["path"], code, known, local, svgs)
        inl = lambda s: mdhtml.inline(s, ctx)
        dd = {"code": code, "title": d["title"], "sections": {}, "brs": [], "srs": [], "tps": [],
              "cards": {}, "opens": {}, "sequences": [], "lifecycles": [], "elements": {}, "files": [],
              "dmn": "", "subprocesses": [], "flows": []}
        for name in ("Overview", "Business rules", "System rules", "Data & states", "Integrations & touchpoints",
                     "Operations", "Decision cards", "Open questions", "Technical pointers", "History"):
            md = section_md(d, name)
            if name in ("Business rules", "Integrations & touchpoints", "System rules"):
                # keep only prose before the first table / block: the tables are drawn from data
                md = re.split(r"^\s*\||^###", md, maxsplit=1, flags=re.M)[0]
            if name == "Overview":
                ov_md = md   # the Flows table is added after the flow files are read
                continue
            dd["sections"][name] = data_section(d, ctx) if name == "Data & states" else mdhtml.render(md, ctx)
        if "System rules" in d["sections"]:
            s0, e0 = d["sections"]["System rules"]
            sub = d["lines"][s0:e0]
            k = next((i for i, l in enumerate(sub) if re.match(r"^#{3,4}\s+Retired IDs", l)), None)
            dd["retiredHtml"] = mdhtml.render("\n".join(sub[k + 1:]), ctx) if k is not None else ""
        for b in d["brs"]:
            dd["brs"].append({"id": b["ID"], "topic": b["Topic"], "rule": inl(b["Rule"]), "rec": b["Reconciliation"],
                              "recHtml": inl(b["Reconciliation"]), "recClass": rec_class(b["Reconciliation"]),
                              "source": inl(b["Source"])})
        for s in d["srs"]:
            ni, no = len(s["inputs"]), len(s["outputs"])
            dd["srs"].append({
                "id": s["id"], "name": s["name"], "applies": s["applies"], "appliesIds": s.get("applies_ids", []),
                "implements": s["implements"], "inputs": s["input_names"], "inputFrom": s["input_from"],
                "outputs": s["outputs"], "annotations": s["annotations"], "hit": s["hit"],
                "rows": [{"case": r["cells"][0], "in": [inl(x) for x in r["cells"][1:1 + ni]],
                          "out": [inl(x) for x in r["cells"][1 + ni:1 + ni + no]],
                          "ann": [inl(x) for x in r["cells"][1 + ni + no:]],
                          "recClass": rec_class(r["cells"][-1])} for r in s["rows"]],
                "source": inl(s["source"])})
        for t in d["tps"]:
            dd["tps"].append({"id": t["ID"], "from": t["from"], "to": t["to"], "reads": t["reads"],
                              "caller": contracts.caller_of(t, A["cts"].get(t.get("Contract", "").strip())),
                              "message": t["Business message"],
                              "contract": t.get("Contract", "").strip(),
                              "fieldsUsed": contracts.fields_used(t.get("Fields used", "")),
                              "cells": {h: inl(t.get(h, "")) for h in ("Business message", "Differs from contract", "Fields used",
                                                                      "On failure", "Source")}})
        for c in d["cards"]:
            dd["cards"][c["id"]] = {"title": c["title"], "html": mdhtml.render(c["md"], ctx)}
        for o in d["opens"]:
            dd["opens"][o["id"]] = {"question": inl(o["question"]), "where": inl(o["where"])}
        for lc in d["lifecycles"]:
            rows =[dict(zip(lc["header"], r["cells"])) for r in lc["rows"]]
            p = "views/%s-lifecycle-%s.svg" % (code, fname(lc["name"]))
            out[p], problems, st = svglib.lifecycle(lc["name"], rows, mid=marker_id(p))
            R.warnings.extend(p + ": " + x for x in problems)
            size = re.search(r'viewBox="0 0 (\d+) (\d+)"', out[p])
            R.info.append("%s: %d crossing(s), %d bend(s), line length %d px, %s px"
                          % (p, st["crossings"], st["bends"], st["length"], "×".join(size.groups()) if size else "?"))
            dd["lifecycles"].append({"name": lc["name"], "svg": out[p], "path": p, "trans": state_table(lc, rows, inl, (data["erd"] or {}).get("tables") or {})})
        b = A["bpmn"].get(code)
        dd["files"], flow_rows = [], []
        if b:
            steps = []
            for k, f in enumerate(b["files"]):
                broot = f["root"]
                stem = steps_name(f["rel"])
                out["views/%s.steps.md" % stem] = bpmnlib.steps_md(f["rel"], broot, Path(f["rel"]).name)
                steps.append("views/%s.steps.md" % stem)
                # a flow is named by its collaboration's name, else after its start event
                flows = [{"id": i, "name": bpmnlib.flow_name(broot) or n, "file": k} for i, n in f["flows"]]
                dd["files"].append({"rel": f["rel"], "name": Path(f["rel"]).name, "xml": f["text"],
                                    "title": flows[0]["name"] if flows else Path(f["rel"]).stem})
                dd["flows"] += flows
                desc = bpmnlib.flow_description(broot)
                for fl in flows:
                    flow_rows.append(dict(bpmnlib.flow_summary(broot, f["M"], fl["id"], people), id=fl["id"], name=fl["name"],
                                          desc=desc))
                info = bpmnlib.element_info(broot)
                for eid, inf in info.items():
                    refs = inf.get("refs", [])
                    brs = {r for r in refs if "-BR" in r}
                    srs = {r.split("/")[0] for r in refs if "-SR" in r}
                    # marker when a rule named here, or any case of an SR named here, is lệch / chỉ tài liệu
                    lech = any(rec_class(v) == "bad" for kk, v in A["rec"].items()
                               if kk in refs or kk.split("/")[0] in srs & set(refs))
                    inf["badge"] = {"br": len(brs), "sr": len(srs), "lech": lech}
                    inf["file"] = k
                dd["elements"].update(info)
                nodes = f["M"]["nodes"]
                dd["subprocesses"] += [{"id": i, "name": nodes[i]["el"].get("name") or i, "file": k}
                                       for i in bpmnlib.collapsed_subprocesses(broot) if i in nodes]
                rows = flowcalls.rows(A, code, f["rel"]) if flows and f["rel"] in A["calls"] else []
                if rows:   # a flow with no calls table has no sequence
                    fl = flows[0]
                    p = "views/%s-seq-%s.svg" % (code, fname(fl["id"]))
                    out[p], problems = svglib.draw_rows("Calls: " + fl["name"], rows, mid=marker_id(p))
                    R.warnings.extend(p + ": " + x for x in problems)
                    dd["sequences"].append({"id": fl["id"], "name": fl["name"], "svg": out[p], "calls": seq_calls(rows, inl)})
        llms_domains.append((d, steps if b else [], [(r["name"], r["desc"]) for r in flow_rows]))
        lead, rest = split_lead(ov_md)
        dd["sections"]["Overview"] = (mdhtml.render(lead, ctx) + '<h3 id="flows">Flows</h3>' + flows_table(code, flow_rows) +
                                      mdhtml.render(rest, ctx))
        out["views/%s.dmn" % code] = dmnlib.build(d, A["brs"], A["srs"])
        dd["dmn"] = out["views/%s.dmn" % code]
        data["domains"].append(dd)

    P = A.get("params")
    if P:  # System parameters: what the code reads joined with the PROD values (prodcfg.analyze, run by check)
        data["params"] = {k: P[k] for k in ("params", "jobs", "mismatches", "ask", "sources")}
        data["params"]["rows"] = data["params"].pop("params")
        out["views/params.md"] = prodcfg.params_md(P, data["title"])
    out["llms.txt"] = llms_txt(store, A, llms_domains)
    out["views/id-registry.txt"] = "\n".join(checks.registry_lines(A)) + "\n"
    out["index.html"] = render_html(data)
    return out


def inl_of(store, A):
    """The inline Markdown renderer the domain pages use, for product-wide text (contracts.md)."""
    ctx = mdhtml.Ctx("contracts.md", "", A["known"], set(), {})
    return lambda text: mdhtml.inline(text or "", ctx)


def contracts_data(store, A, inl):
    """Contracts with the touchpoints that use them, and the
    error codes with the Contracts that return them and the pages that name them."""
    C = A.get("contracts") or {"tps_by_ct": {}}
    src = store.get("contracts") or {"contracts": []}
    tps = A["tps"]
    out = []
    for c in src["contracts"]:
        ids = C["tps_by_ct"].get(c["id"], [])
        out.append({"id": c["id"], "name": c["name"], "provider": c["provider"], "kind": c["kind"],
                    "operations": c["operations"], "what": inl(c["what"]), "source": inl(c["source"]),
                    "fields": [{"field": f["field"], "direction": f["direction"], "type": f["type"], "mo": f["mo"],
                                "meaning": inl(f["meaning"])} for f in c["fields"]],
                    "errors": [{"code": e["code"], "when": inl(e["when"]), "chain": e["chain"]} for e in c["errors"]],
                    "tps": ids, "domains": sorted({tps[i]["domain"] for i in ids if i in tps}), "unknown": not ids})
    E = store.get("errors")
    errs = []
    if E:
        returned = {}
        for c in src["contracts"]:
            for e in c["errors"]:
                for code in [e["code"]] + [x.strip().strip("`") for x in contracts.CHAIN_SPLIT_RE.split(e["chain"])]:
                    returned.setdefault(code, set()).add(c["id"])
        pages = {}
        for d in store.get("domains", []):
            for code in E["codes"]:
                # a code made of digits only (`2001`) would match an amount or a year on the page
                if len(code) > 3 and not code.isdigit() and "`%s`" % code in d["text"]:
                    pages.setdefault(code, []).append(d["code"])

        def maps(code, side, other):
            return sorted({m[other] for m in E["maps"] if m[side] == code})
        # one row per declaration: a code in several repos, or with several messages, keeps each
        for code, rows in sorted(E["codes"].items()):
            for v in rows:
                errs.append({"code": code, "repo": v["repo"], "name": v["name"], "title": v["title"], "vi": v["vi"],
                             "en": v["en"], "source": v["source"], "contracts": sorted(returned.get(code, ())),
                             "pages": pages.get(code, []), "mapsTo": maps(code, "from", "to"),
                             "mapsFrom": maps(code, "to", "from")})
        outside = {}
        for m in E["maps"]:   # an outside code is one row of its own, so a search for it lands somewhere
            if m["from"] not in E["codes"]:
                outside.setdefault(m["from"], m)
        for code, m in sorted(outside.items()):
            errs.append({"code": code, "repo": m["repo"], "name": "", "title": "", "vi": "", "en": "",
                         "source": m["source"], "contracts": sorted(returned.get(code, ())), "pages": [],
                         "mapsTo": maps(code, "from", "to"), "mapsFrom": []})
    return out, errs


def seq_calls(rows, inl):
    """What the page shows of each row of a calls table when its arrow is clicked. `i` is the arrow's data-call."""
    out = []
    for i, r in enumerate(rows):
        if r["kind"] != "flow":
            out.append({"i": i, "kind": r["kind"], "el": r["el"], "tp": r["tp"], "dom": r["dom"], "runs": r["runs"], "what": r["what"],
                        "when": r["when"], "source": inl(r["source"]), "self": bool(r.get("self")), "alt": any(f[0] == "alt" for f in r["frames"]),
                        "bg": any(f[0] == "bg" for f in r["frames"])})
    return out


def llms_txt(store, A, doms):
    idx = store["index"]
    title = idx["title"] if idx else "Project context"
    fresh = "; ".join("%s @ %s (%s)" % (f.get("Repo"), f.get("Commit"), f.get("Checked on")) for f in (idx["freshness"] if idx else []))
    out = ["# " + title, "",
           "> As-is project context: what runs on PROD, for BA, PM, Dev, Tech Lead and AI. Built from: %s." % (fresh or "unknown"),
           "> Read the Markdown pages and the *.steps.md files. index.html is the human view; do not read it.", "",
           "## Start here", "",
           "- [Overview](index.md): why the product exists, products and domains, the L0 process, system landscape, freshness",
           ] + (["- [L0 process steps as text](views/%s.steps.md)" % steps_name(A["overview_bpmn"]["rel"])]
                if A.get("overview_bpmn") else []) + [
           "- [Glossary](%s): one meaning per term (owned by BA/PM)" % GLOSSARY,
           "- [Store issues](issues.md): gaps found between releases (%d open)" % A.get("open_issues", 0),
           ] + (["- [Wireframes](%s): the controls of every screen running on PROD, reconciled with the code" % WIREFRAMES_FILE]
                if store.get("wireframes") else []) + (
           ["- [System parameters](views/params.md): config keys a rule or page depends on, PROD values (credentials hidden), "
            "mismatches, what to ask SRE"] if A.get("params") else []) + (
           ["- [Logical references](%s): references between tables that the database does not declare" % LOGICAL_FILE]
           if store.get("logical") else []) + (
           ["- Data model: each domain's Key data concepts is its data dictionary; reference/ holds the tables and the "
            "declared relations; views/erd.svg draws them"] if A.get("erd") else []) + ["",
           "## Domains", ""]
    for d, steps, flows in doms:
        n_cases = sum(len(s["rows"]) for s in d["srs"])
        out.append("- [%s](%s) (`%s`): %s — %d BR, %d SR (%d cases), %d TP, %d decision cards, %d open questions"
                   % (d["title"], d["path"], d["code"], d.get("why") or "see Overview", len(d["brs"]), len(d["srs"]),
                      n_cases, len(d["tps"]), len(d["cards"]), len(d["opens"])))
        for name, desc in flows:
            out.append("  - Flow: %s%s" % (name, " — " + desc if desc else ""))
        for f in (A["bpmn"].get(d["code"]) or {"files": []})["files"]:
            if f["rel"] in A["calls"]:
                names = [x["name"] for x in A["flow_at"].values() if x["rel"] == f["rel"]]
                out.append("  - [Calls in order: %s](%s)" % (", ".join(names), A["calls"][f["rel"]]["path"]))
        for s in steps:
            out.append("  - [Process steps as text: %s](%s)" % (Path(s).name[:-len(".steps.md")], s))
        out.append("  - [Rules as DMN](views/%s.dmn) (generated from the page; the page is the source)" % d["code"])
    if idx:
        listed = {d["code"] for d, _, _ in doms}
        rest = [r for r in idx["domains"] if r.get("Code") not in listed]
        if rest:
            out += ["", "## Domains not built yet", ""]
            out += ["- %s (`%s`)" % (r.get("Domain", ""), r.get("Code")) for r in rest]
    ref = store["root"] / "reference"
    tops = sorted(p.name for p in ref.glob("*.md") if not p.name.startswith("_")) if ref.is_dir() else []
    if tops:
        out += ["", "## Technical reference (data model, routines, config keys, error codes)", ""]
        out += ["- [%s](reference/%s)" % (n[:-3], n) for n in tops]
    src = store.get("contracts")
    if src and src["contracts"]:
        tps_by_ct = (A.get("contracts") or {}).get("tps_by_ct", {})
        out += ["", "## Contracts (contracts.md: one operation a system provides; a TP is a caller's use of it)", ""]
        for c in src["contracts"]:
            callers = ", ".join("%s (%s)" % (i, contracts.caller_of(A["tps"][i], c)) for i in tps_by_ct.get(c["id"], [])
                                if i in A["tps"])
            out.append("- `%s` — %s — %s — callers: %s" % (c["id"], c["name"], c["provider"], callers or "chưa rõ ai gọi"))
    if store.get("errors"):
        out += ["", "## Error codes", "", "- [reference/error-codes.md](reference/error-codes.md): the codes the Contracts "
                "return, with the message users see, and the mapping between codes"]
    out += ["", "## Ids", "",
            "- `<D>-BRnn` business rule (one sentence) · `<D>-SRnn` system rule (DMN table) · `<D>-SRnn/Cn` case",
            "- `CT-nn` Contract (contracts.md), unique in the store · `TP-nn` touchpoint, unique in the store · `QĐ-n` decision card and `OPEN-n` open question, per page · `ISS-nn` store issue",
            "- Reconciliation: khớp · lệch → QĐ-n · chỉ code · chỉ tài liệu → QĐ-n", ""]
    return "\n".join(out)


def render_html(data):
    page = (ASSETS / "view.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, sort_keys=True).replace("<", "\\u003c")
    return (page.replace("__TITLE__", html.escape(data["title"]))
                .replace("__HASH__", data["hash"])
                .replace("__BPMN_JS__", BPMN_JS).replace("__DMN_JS__", DMN_JS)
                .replace("__DATA__", payload))
