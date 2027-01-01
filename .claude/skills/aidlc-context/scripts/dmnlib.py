"""One DMN 1.3 file per domain: a decision table per SR plus a DRD.

The DRD holds every BR of the domain as a knowledge source (also BRs no SR implements yet),
every SR as a decision, SR -> SR chains as information requirements between decisions, other
inputs as input data. A BR or SR of another domain that this domain points to is drawn too, so
no edge dangles. The .dmn is a view: it is regenerated on every build and never edited by hand.
"""
import re
from xml.sax.saxutils import escape, quoteattr

from store import HIT_POLICIES

D_W, D_H, KS_W, KS_H, IN_W, IN_H, GAP_X, ROW_H = 220, 80, 200, 64, 170, 50, 40, 150


def xid(s):
    return re.sub(r"[^A-Za-z0-9_]", "_", s)


def build(domain, all_brs, all_srs):
    """domain: parsed domain dict. all_brs / all_srs: id -> dict over the whole store."""
    code = domain["code"]
    srs = domain["srs"]
    brs = [b for b in domain["brs"] if b["ID"]]
    ks = [b["ID"] for b in brs]
    for s in srs:
        for b in s["implements"]:
            if b in all_brs and b not in ks:
                ks.append(b)
    decisions = [s["id"] for s in srs]
    for s in srs:
        for frm in s["input_from"].values():
            if frm in all_srs and frm not in decisions:
                decisions.append(frm)
    inputs = []
    for s in srs:
        for n in s["input_names"]:
            if n not in s["input_from"] and n not in inputs:
                inputs.append(n)
    in_id = {n: "in_%d" % (k + 1) for k, n in enumerate(inputs)}

    # level: an SR fed by other SRs sits above them
    level = {}

    def lv(d, seen=()):
        if d in level:
            return level[d]
        if d in seen or d not in all_srs:
            return 0
        prods = [p for p in all_srs[d]["input_from"].values() if p in all_srs]
        level[d] = 1 + max((lv(p, seen + (d,)) for p in prods), default=-1)
        return level[d]

    for d in decisions:
        lv(d)
    max_lv = max(level.values(), default=0)
    # rows top to bottom: knowledge sources, decisions by level (consumers above producers);
    # an input sits in the row just under the highest decision that reads it, so its edge is short
    nrows = 1 + (max_lv + 1) + 1
    rows = [[] for _ in range(nrows)]
    rows[0] = [("ks", b) for b in ks]
    for d in decisions:
        rows[1 + (max_lv - level.get(d, 0))].append(("dec", d))
    consumers = {n: [s["id"] for s in srs if n in s["input_names"] and n not in s["input_from"]] for n in inputs}
    for n in inputs:
        top = max((level.get(c, 0) for c in consumers[n]), default=0)
        rows[1 + (max_lv - top) + 1].append(("in", n))
    rows = [r for r in rows if r]
    size = {"ks": (KS_W, KS_H), "dec": (D_W, D_H), "in": (IN_W, IN_H)}

    def row_w(r):
        return sum(size[k][0] for k, _ in r) + GAP_X * (len(r) - 1)

    total = max([row_w(r) for r in rows] or [D_W])
    # neighbours above, used to order each row by barycentre (fewer crossing edges)
    above = {}
    for s in srs:
        for b in s["implements"]:
            above.setdefault(("dec", s["id"]), []).append(("ks", b))
        for n in s["input_names"]:
            frm = s["input_from"].get(n)
            key = ("dec", frm) if frm else ("in", n)
            above.setdefault(key, []).append(("dec", s["id"]))
    pos = {}
    y = 30
    for r in rows:
        def want(item):
            xs = [pos[a][0] + pos[a][2] / 2 for a in above.get(item, []) if a in pos]
            return sum(xs) / len(xs) if xs else float("inf")
        if y > 30:
            r = sorted(r, key=want)
        x = 30 + (total - row_w(r)) / 2
        for kind, it in r:
            w, h = size[kind]
            pos[(kind, it)] = (x, y + (D_H - h) / 2, w, h)
            x += w + GAP_X
        y += ROW_H

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<definitions xmlns="https://www.omg.org/spec/DMN/20191111/MODEL/" '
           'xmlns:dmndi="https://www.omg.org/spec/DMN/20191111/DMNDI/" '
           'xmlns:dc="http://www.omg.org/spec/DMN/20180521/DC/" '
           'xmlns:di="http://www.omg.org/spec/DMN/20180521/DI/" '
           'id=%s name=%s namespace="urn:project-context:%s">'
           % (quoteattr("defs_" + xid(code)), quoteattr(domain["title"] + " — rules"), xid(code))]
    edges = []
    for did in decisions:
        s = all_srs[did]
        x = xid(did)
        external = s["domain"] != code
        label = did + " — " + s["name"] + (" (%s)" % s["domain"] if external else "")
        out.append('  <decision id="%s" name=%s>' % (x, quoteattr(label)))
        if external:
            out.append('    <description>Defined in domain %s</description>' % escape(s["domain"]))
            out.append('  </decision>')
            continue
        for n in s["input_names"]:
            frm = s["input_from"].get(n)
            if frm:
                if frm not in all_srs:
                    continue
                rid = "ir_%s_%s" % (x, xid(frm))
                out.append('    <informationRequirement id="%s"><requiredDecision href="#%s"/></informationRequirement>' % (rid, xid(frm)))
                edges.append((rid, ("dec", frm), ("dec", did), "up"))
            else:
                rid = "ir_%s_%s" % (x, in_id[n])
                out.append('    <informationRequirement id="%s"><requiredInput href="#%s"/></informationRequirement>' % (rid, in_id[n]))
                edges.append((rid, ("in", n), ("dec", did), "up"))
        for b in s["implements"]:
            if b not in all_brs:
                continue
            rid = "ar_%s_%s" % (x, xid(b))
            out.append('    <authorityRequirement id="%s"><requiredAuthority href="#ks_%s"/></authorityRequirement>' % (rid, xid(b)))
            edges.append((rid, ("ks", b), ("dec", did), "down"))
        hp = HIT_POLICIES.get(s["hit"], "UNIQUE")
        out.append('    <decisionTable id="dt_%s" hitPolicy="%s">' % (x, hp))
        for k, n in enumerate(s["input_names"]):
            out.append('      <input id="%s_i%d" label=%s><inputExpression id="%s_ie%d" typeRef="string"><text>%s</text></inputExpression></input>'
                       % (x, k, quoteattr(s["inputs"][k]), x, k, escape(n)))
        for k, n in enumerate(s["outputs"]):
            out.append('      <output id="%s_o%d" label=%s name=%s typeRef="string"/>' % (x, k, quoteattr(n), quoteattr(n)))
        for n in s["annotations"]:
            out.append('      <annotation name=%s/>' % quoteattr(n))
        ni, no = len(s["inputs"]), len(s["outputs"])
        for r in s["rows"]:
            c = r["cells"]
            rid = "%s_%s" % (x, xid(c[0]))
            out.append('      <rule id="%s">' % rid)
            notes = ["%s: %s" % (n, v) for n, v in zip(s["annotations"], c[1 + ni + no:]) if v not in ("", "—", "-")]
            out.append('        <description>%s</description>' % escape("\n".join([c[0]] + notes)))
            for k, v in enumerate(c[1:1 + ni]):
                out.append('        <inputEntry id="%s_i%d"><text>%s</text></inputEntry>' % (rid, k, escape(v)))
            for k, v in enumerate(c[1 + ni:1 + ni + no]):
                out.append('        <outputEntry id="%s_o%d"><text>%s</text></outputEntry>' % (rid, k, escape(v)))
            for v in c[1 + ni + no:]:
                out.append('        <annotationEntry><text>%s</text></annotationEntry>' % escape(v))
            out.append('      </rule>')
        out.append('    </decisionTable>')
        out.append('  </decision>')
    for n, iid in in_id.items():
        out.append('  <inputData id="%s" name=%s/>' % (iid, quoteattr(n)))
    for b in ks:
        br = all_brs[b]
        out.append('  <knowledgeSource id="ks_%s" name=%s/>' % (xid(b), quoteattr(b + " — " + (br.get("Topic") or ""))))
    out.append('  <dmndi:DMNDI><dmndi:DMNDiagram id="drd_%s">' % xid(code))

    def ref_id(kind, it):
        return {"ks": "ks_" + xid(it), "dec": xid(it), "in": in_id.get(it, "")}[kind]

    for (kind, it), (x0, y0, w, h) in pos.items():
        rid = ref_id(kind, it)
        out.append('    <dmndi:DMNShape id="s_%s" dmnElementRef="%s"><dc:Bounds x="%.0f" y="%.0f" width="%d" height="%d"/></dmndi:DMNShape>'
                   % (rid, rid, x0, y0, w, h))
    for rid, src, dst, _ in edges:
        if src not in pos or dst not in pos:
            continue
        sx, sy, sw, sh = pos[src]
        dx, dy, dw, dh = pos[dst]
        if sy > dy:   # source below target: leave from top, enter at bottom
            pts = [(sx + sw / 2, sy), (dx + dw / 2, dy + dh)]
        else:
            pts = [(sx + sw / 2, sy + sh), (dx + dw / 2, dy)]
        wps = "".join('<di:waypoint x="%.0f" y="%.0f"/>' % p for p in pts)
        out.append('    <dmndi:DMNEdge id="e_%s" dmnElementRef="%s">%s</dmndi:DMNEdge>' % (rid, rid, wps))
    out.append('  </dmndi:DMNDiagram></dmndi:DMNDI>')
    out.append('</definitions>')
    return "\n".join(out) + "\n"
