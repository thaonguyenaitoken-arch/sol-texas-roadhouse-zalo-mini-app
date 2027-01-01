"""`bpmn.py layout`: write the diagram interchange (DI) of a .bpmn from the agent's hints.

Derived from the store skill `aidlc-context` (scripts/bpmnlayout.py); the copies differ.
Changed from the source: `apply` writes exporter="aidlc-next" on bpmn:definitions and, unless force
is true, refuses a file that already has a picture, whatever its `exporter` (a modeler may keep this
skill's own), and a file whose `exporter` is another tool's; main="true" is read but not painted,
since a to-be diagram has no colour on its main path; the command name in messages is `bpmn.py`, not
`ctx.py`. The geometry is unchanged.

The agent writes the logical position: the lane of a node is its flowNodeRef in the laneSet (a data
object or data store with none takes the lane of its associated node, else the first lane); its
column and row (from 0, inside its lane) go in
    <bpmn:extensionElements><ctx:layout col="3" row="0" /></bpmn:extensionElements>
with xmlns:ctx="urn:project-context:layout". A column may end in .5 to sit between two columns (a
gateway that joins the error branches of two steps side by side). A text annotation takes the
same hint, in the lane of the node its association links it to, with w="<columns>" for its width
(default 2). A black-box pool may say side="top" (default: below the process pools); main="true" on
a node or a sequence flow marks the main path for the store and has no effect here. A sequence flow
named Y is painted green and one named N (or "N, …") red; tone="ok" or tone="bad" on a sequence flow
paints it so whatever its name (the exception branches: failure, refusal, waiting for a person).

Each pool is as wide as its own content and the message flows that reach it, and a pool joins the
row of pools above it when their widths do not overlap and no message flow joins them; every node
keeps the x its column gives it, so a message flow between two pools stays vertical. A run of empty
columns is cut to one, and empty columns before the first are dropped. A sequence flow to a node on
its left leaves its source on the left (or the bottom) and enters the target on the right.

This module computes sizes and waypoints and replaces every <bpmndi:BPMNDiagram> of the file; the
semantic part of the file is kept byte for byte. `build` and `check` never call it, so an edit of
the DI made with the modeler stays until the next `bpmn.py layout --force`.
"""
import math
import re
import xml.etree.ElementTree as ET

from bpmnlib import B, BDI, NS, local, model

CTX_NS = "urn:project-context:layout"
CTX = "{%s}" % CTX_NS
COLOR_NS = {"bioc": "http://bpmn.io/schema/bpmn/biocolor/1.0", "color": "http://www.omg.org/spec/BPMN/non-normative/color/1.0"}
SIZE = {"event": (36, 36), "gateway": (50, 50), "task": (100, 80), "data": (36, 50), "store": (50, 50)}
CW, ROW_H, LANE_PAD, BAND, POOL_GAP, BOX_H, MARGIN = 150, 110, 15, 30, 40, 60, 20
# a black-box pool reaches BOX_PAD past each x where a message flow lands on it; BOX_MIN_W is its least width;
# XGAP the gap between pools of one row
BOX_PAD, BOX_MIN_W, XGAP = 60, 240, 40
TONE = {"ok": "#2b8a3e", "bad": "#c92a2a"}
NOTE_LINE_H, NOTE_CHAR_W = 16, 6            # text annotation: line height, average width of one character
EXPORTER = "aidlc-next"
EVENTS = {"startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent"}


def kind_of(tag):
    t = local(tag)
    if t in EVENTS:
        return "event"
    if t.endswith("Gateway"):
        return "gateway"
    if t == "dataObjectReference":
        return "data"
    if t == "dataStoreReference":
        return "store"
    return "task"


def hint(el):
    ext = el.find(B + "extensionElements")
    h = ext.find(CTX + "layout") if ext is not None else None
    return h.attrib if h is not None else None


def leaves_of(cel):
    """Lane tree of a process or subprocess -> (lanes [(id, depth, parent)], leaf ids in order, node -> leaf)."""
    lanes, leaves, where = [], [], {}

    def walk(lset, depth, parent):
        for ln in lset.findall(B + "lane"):
            lanes.append((ln.get("id"), depth, parent))
            child = ln.find(B + "childLaneSet")
            kids = child.findall(B + "lane") if child is not None else []
            if kids:
                walk(child, depth + 1, ln.get("id"))
            else:
                leaves.append(ln.get("id"))
                for r in ln.findall(B + "flowNodeRef"):
                    where[(r.text or "").strip()] = ln.get("id")
    ls = cel.find(B + "laneSet")
    if ls is not None:
        walk(ls, 0, None)
    return lanes, leaves, where


def parse_col(v):
    """A column hint: a whole number from 0, or one ending in .5. None when it is neither."""
    try:
        c = float(v)
    except (TypeError, ValueError):
        return None
    return c if c >= 0 and (2 * c).is_integer() else None


def col_of(el):
    c = parse_col((hint(el) or {}).get("col"))
    return c if c is not None else 0


def tone_of(fl):
    """The colour of a sequence flow: tone="ok|bad", else Y (ok) and N (bad) by its name; None otherwise."""
    t = (hint(fl) or {}).get("tone")
    if t in TONE:
        return t
    name = (fl.get("name") or "").strip()
    if name == "Y" or name.startswith("Y,"):
        return "ok"
    if name == "N" or name.startswith("N,"):
        return "bad"
    return None


def note_link(node, note):
    """A straight association from a node to its note when one fits: down or up from the node's centre when the note
    spans that x, across from its middle when the note spans that y; else None."""
    nx, ny, nw, nh = node
    tx, ty, tw, th = note
    cx, cy = nx + nw / 2, ny + nh / 2
    if tx < cx < tx + tw:
        return [(cx, ny + nh), (cx, ty)] if ty >= ny + nh else [(cx, ny), (cx, ty + th)] if ty + th <= ny else None
    if ty < cy < ty + th:
        return [(nx + nw, cy), (tx, cy)] if tx >= nx + nw else [(nx, cy), (tx + tw, cy)] if tx + tw <= nx else None
    return None


def note_lines(text, w):
    """How many lines a text annotation of width w takes, wrapping at about NOTE_CHAR_W px a character."""
    per = max(8, int((w - 10) / NOTE_CHAR_W))
    return sum(max(1, math.ceil(len(line.strip()) / per)) for line in (text or "").strip().splitlines() or [""])


def _hits(pts, box, m=2):
    x, y, w, h = box
    for a, b in zip(pts, pts[1:]):
        lx, hx = sorted((a[0], b[0]))
        ly, hy = sorted((a[1], b[1]))
        if lx < x + w - m and hx > x + m and ly < y + h - m and hy > y + m:
            return True
    return False


class Plane:
    """Everything drawn on one BPMNPlane: lanes, nodes, flows."""

    def __init__(self, element_id):
        self.element_id = element_id
        self.shapes = []          # (bpmnElement, (x, y, w, h), extra attributes)
        self.edges = []           # (bpmnElement, points, extra attributes)
        self.box = {}             # node id -> box, for routing
        self.ybounds = set()      # free horizontal channels (row and lane borders)
        self.cell_w = {}          # node id -> (cell left, cell right)
        self.lane_depth = {}      # lane id -> depth in its lane tree (0: a lane of the pool itself)
        self.notes = set()        # text annotations drawn here


def text_associations(root):
    """bpmn:association elements -> {annotation id: [(association id, other end)]}, from anywhere in the file."""
    notes = {el.get("id") for el in root.iter(B + "textAnnotation")}
    out = {}
    for a in root.iter(B + "association"):
        s, t = a.get("sourceRef"), a.get("targetRef")
        if t in notes:
            out.setdefault(t, []).append((a.get("id"), s))
        elif s in notes:
            out.setdefault(s, []).append((a.get("id"), t))
    return out


class Layouter:
    def __init__(self, root):
        self.root, self.M = root, model(root)
        self.errors, self.warnings = [], []
        self.planes, self.coloured = [], False
        self.colmap = None        # top-level column -> column after cutting empty runs (set by run)
        self.note_links = text_associations(root)
        self.drawn_notes = set()
        self.pairs = {(f["el"].get("sourceRef"), f["el"].get("targetRef")) for f in self.M["flows"]}

    def el(self, n):
        return (self.M["nodes"].get(n) or self.M["data"][n])["el"]

    def top_col(self, col):
        """The column a top-level node is drawn in, once runs of empty columns are cut."""
        if self.colmap is None:
            return col
        base = math.floor(col)
        return self.colmap.get(base, base) + (col - base)

    # ------------------------------------------------------------------ one container (pool or subprocess)
    def place(self, plane, cid, x0, y0, pool_band, ncols):
        """Lanes and nodes of one container from (x0, y0). Returns the height used."""
        M = self.M
        cel = M["containers"][cid]["el"]
        lanes, leaves, where = leaves_of(cel)
        depth = max((d for _, d, _ in lanes), default=-1) + 1
        content_x = x0 + (BAND if pool_band else 0) + BAND * depth + MARGIN
        mine = [n for n, v in M["nodes"].items() if v["container"] == cid and local(v["el"].tag) != "boundaryEvent"]
        mine += [n for n, v in M["data"].items() if v["container"] == cid]
        pos, cells, inferred = {}, {}, set()

        def here(o):
            # a node inside a subprocess counts as the subprocess drawn in this container
            while o in M["nodes"] and M["nodes"][o]["container"] != cid:
                o = M["nodes"][o]["container"]
            return o
        for n in mine:
            el = (M["nodes"].get(n) or M["data"][n])["el"]
            h = hint(el)
            lane = where.get(n)
            if leaves and lane is None and n in M["data"]:
                # BPMN 2.0 puts only flow nodes in a lane: a data object takes the lane of the node it is
                # associated with (the first association in the file), else the first lane
                linked = [where[here(o)] for _, s, t, _ in M["assocs"] for o in ((t,) if s == n else (s,) if t == n else ())
                          if here(o) in where]
                lane = linked[0] if linked else leaves[0]
                inferred.add(n)
            if leaves and lane is None:
                self.errors.append("%s (%s) is in no lane: add a flowNodeRef to the lane it belongs to" % (n, el.get("name")))
                continue
            if h is None or "col" not in h or "row" not in h:
                self.errors.append("%s (%s) has no <ctx:layout col=… row=…/> in extensionElements" % (n, el.get("name")))
                continue
            col, row = parse_col(h["col"]), h["row"]
            if col is None or not str(row).isdigit():
                self.errors.append("%s: col must be a whole number from 0 or end in .5, row a whole number from 0; got %r, %r"
                                   % (n, h.get("col"), h.get("row")))
                continue
            row = int(row)
            if M["containers"][cid]["parent"] is None:
                col = self.top_col(col)
            key = (lane, col, row)
            # a node fills [col, col + 1) of the grid: one at 3 and one at 3.5 in a row overlap too
            other = next((m for (ln, c, r), m in cells.items() if ln == lane and r == row and abs(c - col) < 1), None)
            if other:
                self.errors.append("%s and %s share lane %s, col %s / %s, row %d: one node per cell, and two nodes of a "
                                   "row stand a whole column apart%s" % (
                                       other, n, lane or "-", (hint(self.el(other)) or {}).get("col"), h["col"], row,
                                       "".join(" (%s has no flowNodeRef: its lane is that of its associated node, else "
                                               "the first lane)" % x for x in (other, n) if x in inferred)))
                continue
            cells[key] = n
            pos[n] = (lane, col, row)
        notes = self.place_notes(cid, pos, cells)
        rows = {}
        for lane, col, row in pos.values():
            rows[lane] = max(rows.get(lane, 0), row + 1)
        for lane, col, row, wcols, w, nh, nrows in notes.values():
            rows[lane] = max(rows.get(lane, 0), row + nrows)
        width = content_x - x0 + ncols * CW + MARGIN
        leaf_y, y = {}, y0
        order = leaves or [None]
        for lf in order:
            h = 2 * LANE_PAD + max(1, rows.get(lf, 1)) * ROW_H
            leaf_y[lf] = (y, h)
            for k in range(max(1, rows.get(lf, 1)) + 1):
                plane.ybounds.add(y + LANE_PAD + k * ROW_H)
            plane.ybounds.add(y)
            y += h
        total = y - y0
        # lane boxes: a parent spans its children
        span = {}
        for lf in leaves:
            span[lf] = leaf_y[lf]
        for lid, d, parent in reversed(lanes):
            if lid not in span:
                kids = [span[k] for k, _, p in lanes if p == lid and k in span]
                if kids:
                    span[lid] = (kids[0][0], sum(k[1] for k in kids))
        for lid, d, parent in lanes:
            if lid in span:
                lx = x0 + (BAND if pool_band else 0) + BAND * d
                plane.shapes.append((lid, (lx, span[lid][0], x0 + width - lx, span[lid][1]), ' isHorizontal="true"'))
                plane.lane_depth[lid] = d
        for n, (lane, col, row) in pos.items():
            el = (M["nodes"].get(n) or M["data"][n])["el"]
            w, h = SIZE[kind_of(el.tag)]
            ly, _ = leaf_y[lane]
            cx = content_x + col * CW + CW / 2
            cy = ly + LANE_PAD + row * ROW_H + ROW_H / 2
            plane.box[n] = (round(cx - w / 2), round(cy - h / 2), w, h)
            plane.cell_w[n] = (content_x + col * CW, content_x + (col + 1) * CW)
        for tid, (lane, col, row, wcols, w, nh, nrows) in notes.items():
            ly, _ = leaf_y[lane]
            top = ly + LANE_PAD + row * ROW_H
            y = top + (nrows * ROW_H - nh) / 2      # centred on its rows
            plane.box[tid] = (round(content_x + col * CW + 10), round(y), w, nh)
            plane.cell_w[tid] = (content_x + col * CW, content_x + (col + wcols) * CW)
            plane.notes.add(tid)
            plane.shapes.append((tid, plane.box[tid], ""))
        # boundary events sit on the bottom edge of their host, from its right corner
        per_host = {}
        for n, v in M["nodes"].items():
            if v["container"] == cid and local(v["el"].tag) == "boundaryEvent":
                host = v["el"].get("attachedToRef")
                if host not in plane.box:
                    self.errors.append("boundary event %s is attached to %r, which is not drawn here" % (n, host))
                    continue
                i = per_host.get(host, 0)
                per_host[host] = i + 1
                hx, hy, hw, hh = plane.box[host]
                cx = hx + hw - 20 - 40 * i
                plane.box[n] = (cx - 18, hy + hh - 18, 36, 36)
                plane.cell_w[n] = plane.cell_w[host]
        for n in list(pos) + [n for n in plane.box if n not in pos and self.M["nodes"].get(n, {}).get("container") == cid]:
            el = (M["nodes"].get(n) or M["data"][n])["el"]
            t = local(el.tag)
            extra = ""
            if t == "subProcess":
                extra += ' isExpanded="false"'
            if t == "exclusiveGateway":
                extra += ' isMarkerVisible="true"'
            plane.shapes.append((n, plane.box[n], extra))
        self.route_flows(plane, cid)
        return total, width

    def place_notes(self, cid, pos, cells):
        """Text annotations linked to a node of this container -> {id: (lane, col, row, columns, w, h, rows)}."""
        M, out = self.M, {}
        for ta in self.root.iter(B + "textAnnotation"):
            tid = ta.get("id")
            if tid in self.drawn_notes:
                continue
            node = None
            for _, o in self.note_links.get(tid, []):
                # the note goes on the plane of the node it explains: a step inside a subprocess claims it there,
                # not on the parent plane where the subprocess is drawn collapsed
                v = M["nodes"].get(o)
                if v and local(v["el"].tag) == "boundaryEvent" and v["container"] == cid:
                    o = v["el"].get("attachedToRef")
                if o in pos:
                    node = o
                    break
            if node is None:
                continue
            h = hint(ta)
            if h is None or "col" not in h or "row" not in h:
                continue        # warned once in run(): it gets no DI
            col, row = parse_col(h["col"]), h["row"]
            try:
                wcols = float(h.get("w", 2))
            except ValueError:
                wcols = -1
            if col is None or not str(row).isdigit() or wcols <= 0:
                self.errors.append("text annotation %s: col must be a whole number from 0 or end in .5, row a whole number "
                                   "from 0, w a number of columns above 0; got %r, %r, %r"
                                   % (tid, h.get("col"), h.get("row"), h.get("w")))
                continue
            row = int(row)
            if M["containers"][cid]["parent"] is None:
                col = self.top_col(col)
            lane = pos[node][0]
            w = round(wcols * CW - 20)
            nh = max(40, note_lines((ta.findtext(B + "text") or ""), w) * NOTE_LINE_H + 16)
            # whole rows: a taller note reaching into the row padding would meet a boundary event of the step above
            nrows = max(1, math.ceil(nh / ROW_H))
            # a node in column c fills [c, c + 1) of the grid; the note fills [col, col + wcols)
            clash = [n for (ln, c, r), n in cells.items()
                     if ln == lane and row <= r < row + nrows and col - 1 < c < col + wcols]
            clash += [k for k, (ln, c, r, wc, _, _, nr) in out.items()
                      if ln == lane and r < row + nrows and row < r + nr and c < col + wcols and col < c + wc]
            if clash:
                self.errors.append("text annotation %s (lane %s, col %s, row %d, %s columns wide) covers %s: give it cells "
                                   "no node and no other note uses" % (tid, lane or "-", h["col"], row, h.get("w", 2), ", ".join(clash)))
                continue
            out[tid] = (lane, col, row, wcols, w, nh, nrows)
            self.drawn_notes.add(tid)
        return out

    # ------------------------------------------------------------------ routing
    def candidates(self, plane, s, t, src_kind):
        sx, sy, sw, sh = plane.box[s]
        tx, ty, tw, th = plane.box[t]
        scx, scy, tcx, tcy = sx + sw / 2, sy + sh / 2, tx + tw / 2, ty + th / 2
        sl, sr = plane.cell_w[s]
        tl, tr = plane.cell_w[t]
        out = []
        below = sorted(b for b in plane.ybounds if b > max(sy + sh, ty + th))
        above = sorted((b for b in plane.ybounds if b < min(sy, ty)), reverse=True)
        between = sorted(plane.ybounds, key=lambda b: abs(b - scy) + abs(b - tcy))
        if src_kind == "boundary":
            if tcy > sy + sh and (tx > scx or tx + tw < scx):
                out.append([(scx, sy + sh), (scx, tcy), (tx if tx > scx else tx + tw, tcy)])
            for yc in below[:2]:
                out.append([(scx, sy + sh), (scx, yc), (tcx, yc), (tcx, ty + th)])
        if abs(scy - tcy) < 1 and tx > sx + sw:
            out.append([(sx + sw, scy), (tx, tcy)])
        if abs(scx - tcx) < 1:
            out.append([(scx, sy + sh), (tcx, ty)] if tcy > scy else [(scx, sy), (tcx, ty + th)])
        if tx > sx + sw:
            if src_kind == "gateway":
                out.append([(scx, sy + sh if tcy > scy else sy), (scx, tcy), (tx, tcy)])
            out.append([(sx + sw, scy), (tl, scy), (tl, tcy), (tx, tcy)])
            out.append([(sx + sw, scy), (sr, scy), (sr, tcy), (tx, tcy)])
            out.append([(sx + sw, scy), (tcx, scy), (tcx, ty if tcy > scy else ty + th)])
            for yc in between[:6]:
                out.append([(sx + sw, scy), (sr, scy), (sr, yc), (tl, yc), (tl, tcy), (tx, tcy)])
        else:
            if tx + tw < sx:
                # to the left: out of the source's left side (or bottom), into the target's right side (or bottom)
                if abs(scy - tcy) < 1:
                    if (t, s) not in self.pairs:    # else it would lie on the flow t -> s
                        out.append([(sx, scy), (tx + tw, tcy)])
                elif tcy > scy:
                    out.append([(scx, sy + sh), (scx, tcy), (tx + tw, tcy)])
                else:
                    out.append([(sx, scy), (tcx, scy), (tcx, ty + th)])
            for yc in below[:2]:
                out.append([(scx, sy + sh), (scx, yc), (tcx, yc), (tcx, ty + th)])
            for yc in above[:2]:
                out.append([(scx, sy), (scx, yc), (tcx, yc), (tcx, ty)])
            for yc in between[:6]:
                out.append([(sx + sw, scy), (sr, scy), (sr, yc), (tl, yc), (tl, tcy), (tx, tcy)])
        return out

    def route(self, plane, s, t, src_kind):
        ignore = {s, t}
        for n, v in self.M["nodes"].items():
            if local(v["el"].tag) == "boundaryEvent" and v["el"].get("attachedToRef") in ignore:
                ignore.add(n)
            if n in (s, t) and local(v["el"].tag) == "boundaryEvent":
                ignore.add(v["el"].get("attachedToRef"))
        others = [b for n, b in plane.box.items() if n not in ignore]
        best = None
        for pts in self.candidates(plane, s, t, src_kind):
            hits = sum(1 for b in others if _hits(pts, b))
            score = (hits, len(pts))
            if best is None or score < best[0]:
                best = (score, pts)
            if hits == 0:
                return pts
        return best[1] if best else None

    def route_flows(self, plane, cid):
        M = self.M
        for f in M["flows"]:
            if f["container"] != cid:
                continue
            fl = f["el"]
            s, t = fl.get("sourceRef"), fl.get("targetRef")
            if s not in plane.box or t not in plane.box:
                continue
            sk = "boundary" if local(M["nodes"][s]["el"].tag) == "boundaryEvent" else kind_of(M["nodes"][s]["el"].tag)
            pts = self.route(plane, s, t, sk)
            tone = tone_of(fl)
            extra = ' bioc:stroke="%s" color:border-color="%s"' % (TONE[tone], TONE[tone]) if tone else ""
            if extra:
                self.coloured = True
            plane.edges.append((fl.get("id"), pts, extra))
        for aid, s, t, _ in M["assocs"]:
            node = s if s in M["nodes"] else t
            if aid and s in plane.box and t in plane.box and M["nodes"].get(node, {}).get("container") == cid:
                plane.edges.append((aid, self.route(plane, s, t, "task"), ""))
        for tid in sorted(plane.notes):
            for aid, other in self.note_links.get(tid, []):
                if other in plane.box and not any(e == aid for e, _, _ in plane.edges):
                    pts = note_link(plane.box[other], plane.box[tid])
                    if pts and any(_hits(pts, b) for n, b in plane.box.items() if n not in (other, tid)):
                        pts = None
                    plane.edges.append((aid, pts or self.route(plane, other, tid, "task"), ""))

    # ------------------------------------------------------------------ whole file
    def run(self):
        M, root = self.M, self.root
        collab = root.find(B + "collaboration")
        if collab is None:
            self.errors.append("no <bpmn:collaboration>: a file holds one collaboration, the pools and the message flows between "
                               "them (bpmn-rules.md §2)")
            return None
        parts = collab.findall(B + "participant")
        top = [k for k, v in list(M["nodes"].items()) + list(M["data"].items()) if M["containers"][v["container"]]["parent"] is None]
        top_notes = [ta for ta in root.iter(B + "textAnnotation")
                     if any(o in top for _, o in self.note_links.get(ta.get("id"), []))]
        ncols = self.cut_empty_columns([self.el(k) for k in top] + top_notes)
        main = Plane(collab.get("id"))
        self.planes.append(main)
        tops = [p for p in parts if not p.get("processRef") and (hint(p) or {}).get("side") == "top"]
        bottoms = [p for p in parts if not p.get("processRef") and p not in tops]
        procs = []
        for p in parts:
            if not p.get("processRef"):
                continue
            if p.get("processRef") not in M["containers"]:
                self.errors.append("participant %s: process %s does not exist" % (p.get("id"), p.get("processRef")))
                continue
            procs.append(p)
        # a trial run of each process pool, for its height and the x of its nodes (x does not depend on y)
        e0, w0, trial = len(self.errors), len(self.warnings), {}
        for p in procs:
            pl = Plane(p.get("id"))
            trial[p.get("id")] = (pl,) + tuple(self.place(pl, p.get("processRef"), 0, 0, True, ncols))
        del self.errors[e0:], self.warnings[w0:]
        self.drawn_notes.clear()
        xr, node_pool = self.pool_ranges(parts, procs, trial)
        bands = self.pack(tops + procs + bottoms, xr, node_pool, set(p.get("id") for p in tops))
        height = {p.get("id"): trial[p.get("id")][1] for p in procs}
        pool_box, y = {}, 0
        for band in bands:
            for pid in band:
                pool_box[pid] = (xr[pid][0], y, xr[pid][1] - xr[pid][0], height.get(pid, BOX_H))
            y += max(pool_box[pid][3] for pid in band) + POOL_GAP
        lane_pool = {}
        for p in procs:
            self.place(main, p.get("processRef"), 0, pool_box[p.get("id")][1], True, ncols)
            for lid, _, _ in leaves_of(M["containers"][p.get("processRef")]["el"])[0]:
                lane_pool[lid] = p.get("id")
        for p in parts:
            if p.get("id") in pool_box:
                main.shapes.insert(0, (p.get("id"), pool_box[p.get("id")], ' isHorizontal="true"'))
        # a lane spans its pool, right of the pool's band and of the bands of the lanes above it
        main.shapes = [(e, self.lane_box(b, pool_box[lane_pool[e]], main.lane_depth.get(e, 0)) if e in lane_pool else b, x)
                       for e, b, x in main.shapes]
        self.message_flows(main, pool_box)
        # one plane per subprocess (drawn collapsed on its parent)
        for n, v in M["nodes"].items():
            if local(v["el"].tag) != "subProcess":
                continue
            sub = Plane(n)
            self.planes.append(sub)
            inner = [k for k, x in list(M["nodes"].items()) + list(M["data"].items()) if x["container"] == n]
            _, w = self.place(sub, n, 0, 0, False, max([col_of(self.el(k)) for k in inner] + [0]) + 1)
            sub.shapes = [(e, (b[0], b[1], w - b[0], b[3]) if e in M["lanes"] else b, x) for e, b, x in sub.shapes]
        for el in root.iter():
            t = local(el.tag)
            if t == "textAnnotation" and el.get("id") not in self.drawn_notes:
                self.warnings.append("textAnnotation %s gets no DI from `bpmn.py layout`; it will not be drawn: give it "
                                     "<ctx:layout col=… row=…/> and an association to the node it explains" % el.get("id"))
            elif t == "association" and not any(el.get(k) in self.drawn_notes for k in ("sourceRef", "targetRef")):
                self.warnings.append("association %s gets no DI from `bpmn.py layout`; it will not be drawn" % el.get("id"))
            elif t == "group":
                self.warnings.append("group %s gets no DI from `bpmn.py layout`; it will not be drawn" % el.get("id"))
        return self.planes

    def cut_empty_columns(self, els):
        """Set colmap: a run of top-level columns no element uses keeps one column, and the empty columns before
        the first are dropped. Returns the number of columns left."""
        used = set()
        for el in els:
            h = hint(el) or {}
            c = parse_col(h.get("col"))
            if c is None:
                continue        # a boundary event, or a node the layout reports as having no hint
            try:
                w = float(h.get("w", 2)) if local(el.tag) == "textAnnotation" else 1
            except ValueError:
                w = 1
            used.update(range(math.floor(c), max(math.floor(c) + 1, math.ceil(c + w))))
        self.colmap, new, empty_run = {}, 0, True
        for c in range(max(used, default=-1) + 1):
            if c in used or not empty_run:
                self.colmap[c] = new
                new += 1
            empty_run = c not in used
        return max(new, 1)

    def pool_ranges(self, parts, procs, trial):
        """x range of each pool: a process pool spans its nodes, a black-box pool the message flows that reach it."""
        M = self.M
        proc_of = {p.get("processRef"): p.get("id") for p in procs}
        node_pool = {}
        for n, v in list(M["nodes"].items()) + list(M["data"].items()):
            c = v["container"]
            while M["containers"][c]["parent"] is not None:
                c = M["containers"][c]["parent"]
            if c in proc_of:
                node_pool[n] = proc_of[c]
        def gutter(n):
            """The x of the gutter left of n's column when another shape of any pool stands in that column, so
            message_flows may send n's message flow down the gutter instead of straight; else None."""
            pl = trial[node_pool[n]][0] if n in node_pool else None
            if pl is None or n not in pl.box:
                return None
            x, _, w, _ = pl.box[n]
            cx = x + w / 2
            own = {n} | {b for b, v in M["nodes"].items() if v["el"].get("attachedToRef") == n}
            if any(b[0] < cx < b[0] + b[2] for t in trial.values() for k, b in t[0].box.items() if k not in own):
                return pl.cell_w[n][0]
            return None
        mf_nodes = {e for mf in M["mflows"] for e in (mf.get("sourceRef"), mf.get("targetRef")) if e in M["nodes"]}
        xr = {}
        for p in procs:
            pl, h, w = trial[p.get("id")]
            if pl.box:
                # from the first shape to the last, plus the pool's and lanes' name bands
                depth = max(pl.lane_depth.values(), default=-1) + 1
                xr[p.get("id")] = [min(b[0] for b in pl.box.values()) - BAND - BAND * depth - MARGIN,
                                   max(b[0] + b[2] for b in pl.box.values()) + MARGIN]
                # a flow sent down a gutter stays right of the pool's and lanes' name bands
                gutters = [g for g in (gutter(n) for n in mf_nodes if n in pl.box) if g is not None]
                if gutters:
                    xr[p.get("id")][0] = min(xr[p.get("id")][0], min(gutters) - BAND - BAND * depth - 10)
            else:
                xr[p.get("id")] = [0, w]
        # a gutter may pass through another process pool on its way to a pool above or below: keep it out of that
        # pool's name bands too, by widening the pool to the left when a gutter falls inside them
        all_gutters = sorted({g for g in (gutter(n) for n in mf_nodes) if g is not None}, reverse=True)
        for p in procs:
            pl = trial[p.get("id")][0]
            if not pl.box:
                continue
            bands = BAND + BAND * (max(pl.lane_depth.values(), default=-1) + 1) + 10
            for g in all_gutters:
                if xr[p.get("id")][0] <= g < xr[p.get("id")][0] + bands:
                    xr[p.get("id")][0] = g - bands

        def center(n):
            b = trial[node_pool[n]][0].box.get(n) if n in node_pool else None
            return b[0] + b[2] / 2 if b else None
        reach = {}
        for mf in M["mflows"]:
            s, t = mf.get("sourceRef"), mf.get("targetRef")
            for end, other in ((s, t), (t, s)):
                x = center(other) if end in M["parts"] else None
                if x is not None:
                    reach.setdefault(end, []).append(x)
        for pid, xs in reach.items():
            if pid in xr:
                xr[pid] = [min(xr[pid][0], min(xs) - BOX_PAD), max(xr[pid][1], max(xs) + BOX_PAD)]
        full = [min([r[0] for r in xr.values()] + [0]), max([r[1] for r in xr.values()] + [BAND + 2 * MARGIN + CW])]
        for p in parts:
            pid = p.get("id")
            if pid in xr:
                continue
            xs = reach.get(pid)
            if not xs:
                xr[pid] = list(full)
                continue
            lo, hi = min(xs) - BOX_PAD, max(xs) + BOX_PAD
            if hi - lo < BOX_MIN_W:
                mid = (lo + hi) / 2
                lo, hi = mid - BOX_MIN_W / 2, mid + BOX_MIN_W / 2
            xr[pid] = [lo, hi]
        # a message flow between two whole pools is drawn inside both: make them overlap
        for mf in M["mflows"]:
            s, t = mf.get("sourceRef"), mf.get("targetRef")
            if s in xr and t in xr and min(xr[s][1], xr[t][1]) - max(xr[s][0], xr[t][0]) < 2 * BOX_PAD:
                grow = t if not M["parts"][t].get("processRef") else s
                other = s if grow == t else t
                xr[grow] = [min(xr[grow][0], xr[other][1] - BOX_MIN_W), max(xr[grow][1], xr[other][1])]
        return xr, node_pool

    def pack(self, order, xr, node_pool, top_ids):
        """Rows of pools, in the order given: a pool joins the last row when its range clears every pool of that
        row by XGAP and no message flow joins it to one of them; pools with side="top" never share a row with others."""
        linked = set()
        for mf in self.M["mflows"]:
            ends = [e if e in self.M["parts"] else node_pool.get(e) for e in (mf.get("sourceRef"), mf.get("targetRef"))]
            if all(ends):
                linked.add(frozenset(ends))
        bands = []
        for p in order:
            pid = p.get("id")
            lo, hi = xr[pid]
            last = bands[-1] if bands else None
            if last and (pid in top_ids) == (last[0] in top_ids) and all(
                    (hi + XGAP <= xr[q][0] or lo >= xr[q][1] + XGAP) and frozenset((pid, q)) not in linked for q in last):
                last.append(pid)
            else:
                bands.append([pid])
        return bands

    @staticmethod
    def lane_box(b, pool, depth):
        x = pool[0] + BAND + BAND * depth
        return (x, b[1], pool[0] + pool[2] - x, b[3])

    def message_flows(self, plane, pool_box):
        M = self.M
        top_level = {c for c, v in M["containers"].items() if v["parent"] is None}
        used_x = {}
        k_pool = 0
        for mf in M["mflows"]:
            s, t = mf.get("sourceRef"), mf.get("targetRef")
            ends = []
            for e in (s, t):
                if e in pool_box:
                    ends.append(("pool", pool_box[e]))
                elif e in M["nodes"]:
                    if M["nodes"][e]["container"] not in top_level:
                        self.errors.append("message flow %s ends at %s, inside a collapsed subprocess: point it at the "
                                           "subprocess itself (the line is drawn on its parent plane)" % (mf.get("id"), e))
                        ends = None
                        break
                    ends.append(("node", plane.box.get(e)))
                else:
                    self.errors.append("message flow %s: %s is neither a pool nor a node" % (mf.get("id"), e))
                    ends = None
                    break
            if not ends or any(b is None for _, b in ends):
                continue
            (sk, sb), (tk, tb) = ends
            if sk == "pool" and tk == "pool":
                x = min(sb[0] + sb[2], tb[0] + tb[2]) - 60 - 40 * k_pool
                k_pool += 1
                xs, xt = x, x
            else:
                node = sb if sk == "node" else tb
                base = node[0] + node[2] / 2
                n_used = used_x.get(base, 0)
                used_x[base] = n_used + 1
                xs = xt = base + (n_used % 2 * 2 - 1) * 10 * ((n_used + 1) // 2) if n_used else base
                if sk == "node" and tk == "node":
                    xs, xt = sb[0] + sb[2] / 2, tb[0] + tb[2] / 2
            down = tb[1] > sb[1]
            y1 = sb[1] + sb[3] if down else sb[1]
            y2 = tb[1] if down else tb[1] + tb[3]
            if abs(xs - xt) < 1:
                pts = [(xs, y1), (xt, y2)]
            else:
                ym = (y1 + y2) / 2
                pts = [(xs, y1), (xs, ym), (xt, ym), (xt, y2)]
            node_ids = [e for e in (s, t) if e in plane.box]
            others = [b for n, b in plane.box.items() if n not in node_ids]
            if len(node_ids) == 1 and any(_hits(pts, b) for b in others):
                # down the gutter left of the node's column, which no shape of any pool stands in, then into the
                # node from above or below; at the other end the flow steps back to the node's x in the gap before
                # that pool, so it lands where the pool's range was made for
                n = node_ids[0]
                nx, ny, nw, nh = plane.box[n]
                cx, gx = nx + nw / 2, plane.cell_w[n][0]
                pool = sb if sk == "pool" else tb
                from_above = pool[1] < ny
                yp = pool[1] + pool[3] if from_above else pool[1]
                yn = ny - 10 if from_above else ny + nh + 10
                side = ny if from_above else ny + nh
                ye = yp + POOL_GAP / 2 if from_above else yp - POOL_GAP / 2
                path = [(cx, yp), (cx, ye), (gx, ye), (gx, yn), (cx, yn), (cx, side)]
                if not any(_hits(path, b) for b in others):
                    pts = path if sk == "pool" else list(reversed(path))
            plane.edges.append((mf.get("id"), pts, ""))


def _fmt(v):
    return str(int(round(v)))


def di_xml(planes, nl):
    out = []
    for p in planes:
        out.append('  <bpmndi:BPMNDiagram id="BPMNDiagram_%s">' % p.element_id)
        out.append('    <bpmndi:BPMNPlane id="BPMNPlane_%s" bpmnElement="%s">' % (p.element_id, p.element_id))
        for e, (x, y, w, h), extra in p.shapes:
            out.append('      <bpmndi:BPMNShape id="%s_di" bpmnElement="%s"%s><dc:Bounds x="%s" y="%s" width="%s" height="%s" /></bpmndi:BPMNShape>'
                       % (e, e, extra, _fmt(x), _fmt(y), _fmt(w), _fmt(h)))
        for e, pts, extra in p.edges:
            if not pts:
                continue
            wp = "".join('<di:waypoint x="%s" y="%s" />' % (_fmt(a), _fmt(b)) for a, b in pts)
            out.append('      <bpmndi:BPMNEdge id="%s_di" bpmnElement="%s"%s>%s</bpmndi:BPMNEdge>' % (e, e, extra, wp))
        out.append("    </bpmndi:BPMNPlane>")
        out.append("  </bpmndi:BPMNDiagram>")
    return nl.join(out)


def apply(text, force=False):
    """Return (new text, errors, warnings, summary). The new text is None when there are errors.

    A file that already has a picture (a BPMNShape) is refused unless force is true, whatever its
    `exporter`: a modeler may keep EXPORTER when the BA saves. So is a file with no picture whose
    `exporter` is another tool's; an absent `exporter` is not foreign."""
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        return None, ["not valid XML: %s" % e], [], ""
    if root.tag != B + "definitions":
        return None, ["root element is not bpmn:definitions"], [], ""
    saved_by = root.get("exporter")
    if not force and next(root.iter(BDI + "BPMNShape"), None) is not None:
        return None, ["the file already has a picture%s; layout draws all of it again and loses every position placed "
                      "by hand. Edit it in place, or run again with --force"
                      % (" (last saved by %r)" % saved_by if saved_by is not None else "")], [], ""
    if saved_by is not None and saved_by != EXPORTER and not force:
        return None, ["the file was last saved by %r and has no picture; layout would draw one and mark the file as its own. "
                      "Run again with --force after the BA agrees" % saved_by], [], ""
    L = Layouter(root)
    planes = L.run()
    if L.errors or planes is None:
        return None, L.errors, L.warnings, ""
    nl = "\r\n" if "\r\n" in text else "\n"
    body = re.sub(r"[ \t]*<(\w+:|)BPMNDiagram\b.*?</\1BPMNDiagram>[ \t]*(\r?\n)?", "", text, flags=re.S)
    m = re.search(r"</(\w+:)?definitions>\s*$", body)
    if not m:
        return None, ["no closing definitions tag"], L.warnings, ""
    head_m = re.search(r"<(\w+:)?definitions\b[^>]*>", body)
    tag = head_m.group(0)
    need = {"bpmndi": NS["bpmndi"], "dc": NS["dc"], "di": NS["di"]}
    if L.coloured:
        need.update(COLOR_NS)
    add = ""
    for pfx, uri in need.items():
        m2 = re.search(r'\sxmlns:%s="([^"]*)"' % pfx, tag)
        if m2 and m2.group(1) != uri:
            return None, ["prefix %s: is bound to %s, expected %s" % (pfx, m2.group(1), uri)], L.warnings, ""
        if not m2:
            add += ' xmlns:%s="%s"' % (pfx, uri)
    new_tag = tag[:-1].rstrip("/") + add + ">" if add else tag
    # XML allows spaces around "=": match them, or a second exporter attribute is appended
    exporter_attr = re.compile(r'(\s)exporter\s*=\s*("[^"]*"|\'[^\']*\')')
    if exporter_attr.search(new_tag):
        new_tag = exporter_attr.sub(lambda mm: '%sexporter="%s"' % (mm.group(1), EXPORTER), new_tag, count=1)
    else:
        new_tag = new_tag[:-1] + ' exporter="%s">' % EXPORTER
    if new_tag != tag:
        body = body.replace(tag, new_tag, 1)
        m = re.search(r"</(\w+:)?definitions>\s*$", body)
    new = body[:m.start()].rstrip() + nl + di_xml(planes, nl) + nl + body[m.start():].rstrip() + nl
    try:
        ET.fromstring(new)
    except ET.ParseError as e:
        return None, ["layout produced invalid XML: %s" % e], L.warnings, ""
    n_shapes = sum(len(p.shapes) for p in planes)
    n_edges = sum(len([e for e in p.edges if e[1]]) for p in planes)
    return new, [], L.warnings, "%d plane(s), %d shapes, %d edges" % (len(planes), n_shapes, n_edges)
