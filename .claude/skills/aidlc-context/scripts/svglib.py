"""Script-drawn SVG for the diagrams that have no standard notation library: the System landscape
(boxes placed by the script, lines routed on a grid), lifecycle (state) diagrams, the product-wide ERD
and the sequence diagrams.

Visual language follows the diagram-design style guide (semantic tokens, one accent, 4px grid,
orthogonal rounded connectors, never a diagonal line), with one change for Vietnamese: every label
is sans at 12px or more, because diacritics are unreadable in the 7–9px mono slots.

Each SVG starts with <title> and <desc>, styles itself through classes (light and dark; a page that
embeds it on a light background sets data-theme="light"), and carries the data-* attributes the
HTML view uses for clicks (data-system, data-tps, data-tp, data-step, data-ref).
"""
import functools
import heapq
import math
import re
from xml.sax.saxutils import escape, quoteattr

STYLE = """<style>
  .cx { font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; color: #2d3142;
        --paper: #ffffff; --node: #ffffff; --muted: #4f5d75; --soft: #7a8399; --rule: rgba(45,49,66,.16);
        --wash: rgba(45,49,66,.035); --ac: #eb6c36; --act: rgba(235,108,54,.09); --acs: rgba(235,108,54,.28); --link: #2e5aa8; }
  @media (prefers-color-scheme: dark) {
    .cx:not([data-theme="light"]) { color: #f5f5f5; --paper: #2d3142; --node: #393e53; --muted: #bfc0c0;
        --soft: #8e98ac; --rule: rgba(245,245,245,.18); --wash: rgba(245,245,245,.04); --ac: #f08a59;
        --act: rgba(240,138,89,.12); --acs: rgba(240,138,89,.32); --link: #6a95d8; }
  }
  .cx text { fill: currentColor; font-size: 13px; }
  .cx .nm { font-size: 14px; font-weight: 600; }
  .cx .sub { font-size: 12px; fill: var(--muted); }
  .cx .lbl { font-size: 12px; fill: var(--muted); }
  .cx .mono { font-family: ui-monospace, "Cascadia Mono", Consolas, monospace; font-size: 12px; }
  .cx .num { font-size: 11px; font-weight: 600; fill: var(--paper); }
  .cx .box { fill: var(--node); stroke: currentColor; stroke-width: 1; }
  .cx .box.ext { fill: var(--wash); stroke: var(--soft); }
  .cx .box.core { fill: var(--acs); stroke: var(--ac); stroke-width: 1.4; }
  .cx .box.cmod { fill: var(--act); stroke: var(--ac); stroke-width: 1.4; }
  .cx .retired { stroke-dasharray: 4 3; opacity: .55; }
  .cx .edge { fill: none; stroke: var(--muted); stroke-width: 1.2; }
  .cx .edge.d { stroke-dasharray: 4 3; stroke-width: 1; }
  .cx .edge.r { stroke-dasharray: 1.5 3; stroke-width: 1.2; stroke-linecap: round; }
  .cx .act { fill: var(--paper); stroke: var(--muted); stroke-width: 1; }
  .cx .frame, .cx .sep { fill: none; stroke: var(--soft); stroke-width: 1; }
  .cx .sep { stroke-dasharray: 6 4; }
  .cx .ah { fill: var(--muted); }
  .cx .aho { fill: none; stroke: var(--muted); stroke-width: 1.2; }
  .cx .cf { fill: none; stroke: var(--muted); stroke-width: 1.4; }
  .cx .life { stroke: var(--muted); stroke-dasharray: 4 3; stroke-width: 1.2; }
  .cx g.lifeline:hover .life { stroke: var(--link); stroke-width: 2.5; stroke-dasharray: none; }
  .cx .badge { fill: var(--muted); }
  .cx .mask { fill: var(--paper); }
  .cx .dot { fill: currentColor; }
  .cx .ring { fill: none; stroke: currentColor; stroke-width: 1.2; }
  .cx .hit { stroke: transparent; stroke-width: 14; fill: none; }
  .cx .leg { font-size: 12px; fill: var(--soft); }
  .cx .zone { fill: none; stroke: var(--soft); stroke-width: 1.2; stroke-dasharray: 6 4; }
  .cx .zone.ext { fill: var(--wash); }
  .cx .zt { font-size: 13px; font-weight: 600; fill: var(--muted); }
  .cx .person { fill: #08427b; stroke: none; }
  .cx .pn { font-size: 14px; font-weight: 600; fill: #fff; }
  .cx [data-tp], .cx [data-system], .cx [data-ref], .cx [data-tps] { cursor: pointer; }
  .cx g.ln:hover .edge, .cx g.arrow:hover .edge { stroke: var(--link); stroke-width: 2; }
  .cx g.ln:hover text, .cx g.arrow:hover text:not(.num) { fill: var(--link); }
  .cx .hl .edge, .cx .hl .box { stroke: var(--link); stroke-width: 2.5; }
</style>"""
DEFS = ('<defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
        'orient="auto-start-reverse"><path class="ah" d="M0 0L10 5L0 10z"/></marker>'
        '<marker id="%s-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
        'orient="auto-start-reverse"><path class="aho" d="M1 1L9 5L1 9"/></marker></defs>')
G = 4  # every coordinate on the 4px grid


def snap(v):
    return int(round(v / G)) * G


def text_w(s, px):
    """Estimated rendered width of s at font size px (sans; capitals and wide letters cost more)."""
    return sum(0.66 if c.isupper() or c in "MWmw@%" else 0.32 if c in " .,:;'|!il()[]" else 0.55 for c in s) * px


def wrap_px(text, max_w, px, max_lines=2):
    """Lines of text no wider than max_w; the last line is clipped with … when it overflows."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and text_w(t, px) > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    lines = lines or [""]
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip() + " …"
    while text_w(lines[-1], px) > max_w and len(lines[-1]) > 2:
        lines[-1] = lines[-1][:-2].rstrip() + "…"
    return lines


def head(w, h, title, desc, mid):
    return ['<svg xmlns="http://www.w3.org/2000/svg" class="cx" viewBox="0 0 %d %d" width="%d" height="%d" role="img">' % (w, h, w, h),
            "  <title>%s</title>" % escape(title), "  <desc>%s</desc>" % escape(desc), STYLE, DEFS % (mid, mid)]


def sgn(v):
    return (v > 0) - (v < 0)


def ortho_path(pts, r=8):
    """Rounded right-angle path through pts (consecutive points share x or y)."""
    clean = [pts[0]]
    for p in pts[1:]:
        if p != clean[-1]:
            clean.append(p)
    pts = [clean[0]]
    for i in range(1, len(clean) - 1):  # drop collinear middle points
        (x0, y0), (x1, y1), (x2, y2) = pts[-1], clean[i], clean[i + 1]
        if not ((x0 == x1 == x2) or (y0 == y1 == y2)):
            pts.append(clean[i])
    if len(clean) > 1:
        pts.append(clean[-1])
    d = "M%g %g" % pts[0]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        rr = min(r, (abs(x1 - x0) + abs(y1 - y0)) / 2, (abs(x2 - x1) + abs(y2 - y1)) / 2)
        ux, uy, vx, vy = sgn(x1 - x0), sgn(y1 - y0), sgn(x2 - x1), sgn(y2 - y1)
        d += " L%g %g Q%g %g %g %g" % (x1 - ux * rr, y1 - uy * rr, x1, y1, x1 + vx * rr, y1 + vy * rr)
    if len(pts) > 1:
        d += " L%g %g" % pts[-1]
    return d


# --------------------------------------------------------------------------- layered layout
def layers_of(nodes, edges):
    """Layer index per node, left to right along the edges (cycles broken in node order)."""
    adj = {n: [] for n in nodes}
    for a, b in edges:
        if a != b and b not in adj[a]:
            adj[a].append(b)
    state, dag = {}, {n: [] for n in nodes}

    def dfs(n):
        state[n] = 1
        for m in adj[n]:
            if state.get(m) == 1:
                continue  # back edge: ignored for layering
            dag[n].append(m)
            if m not in state:
                dfs(m)
        state[n] = 2
    for n in nodes:
        if n not in state:
            dfs(n)
    indeg = {n: 0 for n in nodes}
    for n in nodes:
        for m in dag[n]:
            indeg[m] += 1
    layer = {n: 0 for n in nodes}
    order = [n for n in nodes if indeg[n] == 0]
    i = 0
    while i < len(order):
        n = order[i]
        i += 1
        for m in dag[n]:
            layer[m] = max(layer[m], layer[n] + 1)
            indeg[m] -= 1
            if indeg[m] == 0:
                order.append(m)
    return layer


def order_layers(nodes, layer, edges):
    """Nodes per layer, ordered by the barycenter of their neighbours (fewer crossings)."""
    cols = {}
    for n in nodes:
        cols.setdefault(layer[n], []).append(n)
    nb = {n: set() for n in nodes}
    for a, b in edges:
        if a != b:
            nb[a].add(b)
            nb[b].add(a)
    for sweep in range(6):
        pos = {n: i for c in cols.values() for i, n in enumerate(c)}
        rng = sorted(cols) if sweep % 2 == 0 else sorted(cols, reverse=True)
        for L in rng:
            ref = L - 1 if sweep % 2 == 0 else L + 1
            def bary(n):
                xs = [pos[m] for m in nb[n] if layer[m] == ref]
                return sum(xs) / len(xs) if xs else pos[n]
            cols[L].sort(key=bary)
            for i, n in enumerate(cols[L]):
                pos[n] = i
    return cols


def node_box(out, x, y, w, h, cls, name, sub, extra="", geo=None, key=None, dy=0):
    out.append('    <rect class="%s" x="%g" y="%g" width="%d" height="%d" rx="6"%s/>' % (cls, x - w / 2, y - h / 2, w, h, extra))
    if geo is not None:
        geo.box(key, x - w / 2, y - h / 2 + dy, w, h)
    lines = wrap_px(name, w - 16, 14, 2)
    subl = wrap_px(sub, w - 16, 12, 2) if sub else []
    total = 18 * len(lines) + 16 * len(subl)
    ty = y - total / 2 + 13
    for ln in lines:
        out.append('    <text class="nm" x="%g" y="%g" text-anchor="middle">%s</text>' % (x, ty, escape(ln)))
        if geo is not None:
            geo.text(x, ty, ln, 14, "middle", owner=key, dy=dy)
        ty += 18
    for ln in subl:
        out.append('    <text class="sub" x="%g" y="%g" text-anchor="middle">%s</text>' % (x, ty, escape(ln)))
        if geo is not None:
            geo.text(x, ty, ln, 12, "middle", owner=key, dy=dy)
        ty += 16


# --------------------------------------------------------------------------- geometry check
def _hit(r, s, m=0.0):
    """Rectangles (x, y, w, h) overlap by more than m on both axes."""
    return r[0] < s[0] + s[2] - m and s[0] < r[0] + r[2] - m and r[1] < s[1] + s[3] - m and s[1] < r[1] + r[3] - m


def _seg_hits(a, b, r, m=0.0):
    """Axis-parallel segment a-b passes through the inside of rectangle r (shrunk by m)."""
    lx, hx = sorted((a[0], b[0]))
    ly, hy = sorted((a[1], b[1]))
    return lx < r[0] + r[2] - m and hx > r[0] + m and ly < r[1] + r[3] - m and hy > r[1] + m


class Geo:
    """What a drawing put where, so the script can measure it (RV-01 b): text over text, text over a
    box, text cut by a line and a line through a box are errors; crossings and bends are counted.

    Text sizes are estimates (text_w), the same estimates the drawing used to size its boxes."""

    def __init__(self, name):
        self.name, self.boxes, self.texts, self.edges = name, {}, [], []
        self.masked = set()   # indexes of texts drawn on a mask: a line under them is hidden, not a cut

    def box(self, key, x, y, w, h):
        self.boxes[key] = (x, y, w, h)

    def text(self, x, y, s, px, anchor="start", owner=None, dy=0, masked=False):
        w = text_w(s, px)
        x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
        if masked:
            self.masked.add(len(self.texts))
        self.texts.append(((x0, y + dy - px * 0.8, w, px * 1.05), s, owner))

    def edge(self, pts, ends=(), owner=None):
        self.edges.append((pts, set(ends), owner))

    def problems(self):
        out = []
        T = self.texts
        for i in range(len(T)):
            for j in range(i + 1, len(T)):
                if _hit(T[i][0], T[j][0], 1):
                    out.append("%s: text %r overlaps text %r" % (self.name, T[i][1], T[j][1]))
        for i, (r, s, owner) in enumerate(T):
            for k, b in self.boxes.items():
                if k == owner:
                    if not (r[0] >= b[0] + 1 and r[0] + r[2] <= b[0] + b[2] - 1):
                        out.append("%s: text %r runs out of its box %r" % (self.name, s, k))
                elif _hit(r, b, 1):
                    out.append("%s: text %r overlaps box %r" % (self.name, s, k))
            for pts, _, eo in self.edges:
                if i in self.masked or eo is not None and eo == owner:
                    continue
                if any(_seg_hits(a, c, r, 1) for a, c in zip(pts, pts[1:])):
                    out.append("%s: text %r is cut by a line" % (self.name, s))
                    break
        for pts, ends, _ in self.edges:
            for k, b in self.boxes.items():
                if k not in ends and any(_seg_hits(a, c, b, 1) for a, c in zip(pts, pts[1:])):
                    out.append("%s: a line from %s runs through box %r" % (self.name, " to ".join(sorted(map(str, ends))) or "?", k))
        return out

    def stats(self):
        cross = 0
        segs = [list(zip(p, p[1:])) for p, _, _ in self.edges]
        for i in range(len(segs)):
            for j in range(i + 1, len(segs)):
                for a, b in segs[i]:
                    for c, d in segs[j]:
                        if a[1] == b[1] and c[0] == d[0]:
                            h, v = (a, b), (c, d)
                        elif a[0] == b[0] and c[1] == d[1]:
                            h, v = (c, d), (a, b)
                        else:
                            continue
                        x, y = v[0][0], h[0][1]
                        if min(h[0][0], h[1][0]) < x < max(h[0][0], h[1][0]) and min(v[0][1], v[1][1]) < y < max(v[0][1], v[1][1]):
                            cross += 1
        return {"crossings": cross, "bends": sum(max(0, len(p) - 2) for p, _, _ in self.edges),
                "length": int(sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for p, _, _ in self.edges for a, b in zip(p, p[1:])))}


def wrap_all(text, max_w, px):
    """Lines of text no wider than max_w, never cut: a single word wider than max_w stays whole."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and text_w(t, px) > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur] if cur else lines or [""]


# --------------------------------------------------------------------------- landscape (C4) and system maps
S = 8          # routing grid
RING = 2       # free cells around a box (16 px)
NEAR = 20      # a label this close to another box or line reads as belonging to it
BEND, CROSS = 10, 6
GAPX, GAPY = 152, 104      # room between grid cells for lines and labels
PAD, TITLE = 24, 24        # zone frame padding, room for the zone title at the bottom of a frame


def _snap8(v):
    return int(v // S * S)


def _box_size(n, lines=0):
    """Width, height and sub-lines of a landscape box. A box with more than six lines grows 8 px a side
    for each one more: its lines leave it 16 px apart, and a hub the size of any box (one core system
    that every other system calls) leaves no free stretch for their labels."""
    if n["zone"] == "person":
        return _snap8(max(112, text_w(n["name"], 14) + 40) + S - 1), 48, []
    grow = 8 * max(0, lines - 6)
    w = max(128, text_w(n["name"], 14) + 40) + grow
    return _snap8(w + S - 1), _snap8(56 + grow + S - 1), []


def _ports(box, outward):
    """Grid cells just outside each side of box, 16 px apart, with the direction away from (or toward) it."""
    x, y, w, h = box
    gx0, gy0, gx1, gy1 = x // S - RING, y // S - RING, (x + w) // S + RING, (y + h) // S + RING
    res = []
    # a box too small for ports 16 px apart (a lifecycle start or end dot) gets one port in the middle of each side
    xs = list(range((x // S + 3) // 2 * 2, (x + w) // S - 1, 2)) or [(x + w // 2) // S]
    ys = list(range((y // S + 3) // 2 * 2, (y + h) // S - 1, 2)) or [(y + h // 2) // S]
    for gx in xs:
        res.append(((gx, gy0), (0, -1)))
        res.append(((gx, gy1), (0, 1)))
    for gy in ys:
        res.append(((gx0, gy), (-1, 0)))
        res.append(((gx1, gy), (1, 0)))
    if not outward:
        res = [(c, (-d[0], -d[1])) for c, d in res]
    return res


def _astar(B, a, b, blocked, used, Wc, Hc, sides=None, meter=None):
    """Cheapest orthogonal route on the 8 px grid from any side of box a to any side of box b:
    cost = length + bends + crossings; never along another line; a free lane kept beside lines.
    sides: (directions out of a, directions into b) allowed, for a loop from a box back to itself.
    meter: {"work": n}, increased by the grid cells visited (see WORK_BUDGET)."""
    src, dst = _ports(B[a], True), _ports(B[b], False)
    if sides:
        src = [p for p in src if p[1] in sides[0]]
        dst = [p for p in dst if p[1] in sides[1]]
    goal = {c: d for c, d in dst}
    tx, ty = B[b][0] // S + B[b][2] // S // 2, B[b][1] // S + B[b][3] // S // 2
    pq, best, prev, k = [], {}, {}, 0
    for c, d in src:
        if used.get(c):
            continue
        st = (c, d)
        best[st] = 0
        heapq.heappush(pq, (abs(c[0] - tx) + abs(c[1] - ty), 0, k, st))
        k += 1
    end, visited = None, 0
    while pq:
        _, g, _, st = heapq.heappop(pq)
        visited += 1
        if g > best.get(st, 1e18):
            continue
        c, d = st
        if c in goal and goal[c] == d:
            end = st
            break
        for nd in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if nd == (-d[0], -d[1]):
                continue
            nc = (c[0] + nd[0], c[1] + nd[1])
            if not (0 <= nc[0] < Wc and 0 <= nc[1] < Hc):
                continue
            if nc in blocked and nc not in goal:
                continue
            o = "h" if nd[1] == 0 else "v"
            u = used.get(nc, set())
            if o in u or (nc in goal and u):
                continue
            cost = 1 + (BEND if nd != d else 0) + (CROSS if u else 0)
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                if o in used.get((nc[0] + dx, nc[1] + dy), set()) and (dx == 0) == (o == "h"):
                    cost += 3
            ns, ng = (nc, nd), g + cost
            if ng < best.get(ns, 1e18):
                best[ns] = ng
                prev[ns] = st
                heapq.heappush(pq, (ng + abs(nc[0] - tx) + abs(nc[1] - ty), ng, k, ns))
                k += 1
    if meter is not None:
        meter["work"] = meter.get("work", 0) + 4 * visited   # four neighbours tried per cell
    if end is None:
        return None
    path = [end]
    while path[-1] in prev:
        path.append(prev[path[-1]])
    path.reverse()
    (sx, sy), (sdx, sdy) = path[0]
    (ex, ey), (edx, edy) = path[-1]
    pts = [(sx * S - sdx * RING * S, sy * S - sdy * RING * S)] + [(c[0] * S, c[1] * S) for c, _ in path] + \
          [(ex * S + edx * RING * S, ey * S + edy * RING * S)]
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = out[-1], pts[i], pts[i + 1]
        if not ((x0 == x1 == x2) or (y0 == y1 == y2)):
            out.append(pts[i])
    out.append(pts[-1])
    return _straighten(out, a, b, B, used)


def _straighten(pts, a, b, B, used):
    """A route that only jogs a few px sideways (two parallel runs joined by a short step) becomes one
    straight run, by sliding one end along the side of its box, when nothing is in the way."""
    if len(pts) != 4:
        return pts
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    vert = x0 == x1 and x2 == x3 and y1 == y2 and abs(x2 - x1) <= 2 * S
    horiz = y0 == y1 and y2 == y3 and x1 == x2 and abs(y2 - y1) <= 2 * S
    if not (vert or horiz):
        return pts
    others = [r for k, r in B.items() if k not in (a, b)]
    k = 1 if vert else 0  # the axis that runs straight; the other one is moved
    for end, box, val in ((0, B[a], pts[3][1 - k]), (3, B[b], pts[0][1 - k])):
        lo, hi = (box[0], box[0] + box[2]) if vert else (box[1], box[1] + box[3])
        if not lo + S <= val <= hi - S:
            continue
        line = [(val, y0), (val, y3)] if vert else [(x0, val), (x3, val)]
        if any(_seg_hits(line[0], line[1], (r[0] - RING * S, r[1] - RING * S, r[2] + 2 * RING * S, r[3] + 2 * RING * S)) for r in others):
            continue
        o = "v" if vert else "h"
        if any(o in used.get(c, ()) for c, _ in _cells_of(line)):
            continue
        return line
    return pts


def _cells_of(pts):
    res = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        o = "h" if y0 == y1 else "v"
        n = max(abs(x1 - x0), abs(y1 - y0)) // S
        for k in range(n + 1):
            res.append(((int((x0 + (x1 - x0) * k / max(n, 1)) // S), int((y0 + (y1 - y0) * k / max(n, 1)) // S)), o))
    return res


def _place_labels(B, edges, W, H, keepout, walls=(), meter=None):
    """Each label on a free straight segment of its own line, above/below or beside it; two lines
    allowed; the edge with the fewest free spots is placed first. Walls (zone frame borders) cost
    like another line. meter: {"work": n}, increased by the candidate spots scored (see WORK_BUDGET)."""
    rects, boxes_r = [], list(B.values()) + list(keepout)

    def seg_hits(r, me):
        k = sum(1 for p, q in walls if _seg_hits(p, q, (r[0] - 4, r[1] - 3, r[2] + 8, r[3] + 6)))
        for e in edges:
            if e is me or not e.get("pts"):
                continue
            for (x0, y0), (x1, y1) in zip(e["pts"], e["pts"][1:]):
                if min(x0, x1) < r[0] + r[2] + 4 and max(x0, x1) > r[0] - 4 and min(y0, y1) < r[1] + r[3] + 3 and max(y0, y1) > r[1] - 3:
                    k += 1
                elif min(x0, x1) < r[0] + r[2] + NEAR and max(x0, x1) > r[0] - NEAR and \
                        min(y0, y1) < r[1] + r[3] + NEAR and max(y0, y1) > r[1] - NEAR:
                    k += 0.25   # another line close by: the reader may take the label for that line's
        return k

    def near_boxes(r):
        # a box close to the label (not under it) makes the label read as the box's
        return sum(1 for b in boxes_r if not _hit(r, b, -2) and _hit(r, b, -NEAR))

    def candidates(e):
        one = [e["text"]]
        two = wrap_all(e["text"], text_w(e["text"], 12) / 2 + 24, 12)
        out = []
        for lines, pen in ((one, 0), (two, 0.5)) if len(two) == 2 else ((one, 0),):
            tw = max(text_w(t, 12) for t in lines) + 8
            th = 16 * len(lines)
            for (x0, y0), (x1, y1) in zip(e["pts"], e["pts"][1:]):
                L = abs(x1 - x0) + abs(y1 - y0)
                if y0 == y1 and L >= tw + 20:
                    for lx in range(int(min(x0, x1) + 10), int(max(x0, x1) - 10 - tw) + 1, 8):
                        for ly in (y0 - th - 4, y0 + 4):
                            out.append(((lx, ly, tw, th), lines, pen + abs(lx + tw / 2 - (x0 + x1) / 2) * 0.001))
                elif x0 == x1 and L >= th + 16:
                    # beside a vertical stretch the label reads less clearly than on a horizontal one
                    for ly in range(int(min(y0, y1)) + 8, int(max(y0, y1)) - th - 7, 8):
                        for lx in (x0 + 6, x0 - 6 - tw):
                            out.append(((lx, ly, tw, th), lines, pen + 3 + abs(ly + th / 2 - (y0 + y1) / 2) * 0.001))
        return [c for c in out if c[0][0] >= 4 and c[0][0] + c[0][2] <= W - 4 and c[0][1] >= 4 and c[0][1] + c[0][3] <= H - 4]

    todo = [e for e in edges if e.get("pts") and e["text"]]
    # boxes, lines and walls do not move while labels are placed: score them once per candidate; only
    # the labels already placed change the score, and each one is added to it once (same result as
    # scoring everything again each round, many times faster)
    cand = {}
    for e in todo:
        cand[id(e)] = [[sum(100 for b in boxes_r if _hit(r, b, -2)) + 20 * seg_hits(r, e) + 6 * near_boxes(r), r, lines, tb]
                       for r, lines, tb in candidates(e)]
    if meter is not None:
        meter["work"] = meter.get("work", 0) + sum(len(c) for c in cand.values()) * (len(edges) + len(boxes_r))
    while todo:
        ranked = []
        for e in todo:
            cs = [(c[0] + c[3], c[1], c[2]) for c in cand[id(e)]]
            ranked.append((sum(1 for c in cs if c[0] < 1), todo.index(e), e, min(cs, key=lambda c: c[0]) if cs else None))
        ranked.sort(key=lambda t: (t[0], t[1]))
        _, _, e, best = ranked[0]
        todo.remove(e)
        e["lab"], e["lines"] = (best[1], best[2]) if best else (None, None)
        if best:
            rects.append(best[1])
            for o in todo:
                for c in cand[id(o)]:
                    if _hit(c[1], best[1], -2):
                        c[0] += 100


@functools.lru_cache(maxsize=None)
def _segs_cross(p, q, r, s):
    """Proper intersection of segments p-q and r-s (shared end points do not count). Cached: the
    placement search asks the same question about the same grid cells many times."""
    def o(a, b, c):
        v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (v > 1e-9) - (v < -1e-9)
    if len({p, q, r, s}) < 4:
        return False
    return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0


# Placements tried, in this order: (bend, box in the way, crossing, extra columns) weights of the proxy
# cost. The first MIN_TRIES are always drawn, the next ones up to FIRST_TRIES while the work budget
# lasts, later ones only while none is free of text problems and the budget lasts.
PORTFOLIO = [(0.6, 6, 5, -1), (1.5, 6, 5, -1), (0.6, 6, 5, 0), (1.5, 3, 2, -1),
             (0.6, 3, 2, -1), (1.5, 6, 2, -1), (0.6, 3, 5, 0), (1.5, 3, 2, 0),
             (0.6, 6, 2, 0), (1.5, 6, 5, 0), (0.6, 3, 2, 0), (0.6, 6, 5, 1)]
MIN_TRIES, FIRST_TRIES = 2, 4
# Work budget of one picture, counted, never timed, so the same sources always give the same picture.
# Units: one pair cost or crossing test of the placement search, four per grid cell the router visits,
# one per candidate label spot and line or box it is scored against. A picture of about 22 boxes and
# 30 lines spends about 0.5 million per placement; one of 40 boxes and 55 lines about 1.7 million, so it
# gets MIN_TRIES placements. The local search of one placement stops after _search_rounds rounds.
WORK_BUDGET = 3_000_000
SEARCH_ROUNDS = 40


def _search_rounds(n):
    """Rounds of local search for n boxes: 40 up to 24 boxes, then fewer (at least 8); each round
    already tries every box in every free cell of its zone."""
    return max(8, min(SEARCH_ROUNDS, SEARCH_ROUNDS * 24 // max(n, 1)))


def _l_routes(P, a, b):
    """The two L-shaped routes between the cells of a and b (cells after a, up to the corner and on
    to b), as two lists of cells."""
    (ca, ra), (cb, rb) = P[a], P[b]
    dx, dy = abs(ca - cb), abs(ra - rb)
    sx, sy = (1 if cb > ca else -1), (1 if rb > ra else -1)
    h1 = [(c, ra) for c in range(ca + sx, cb + sx, sx)] if dx else []
    v1 = [(cb, r) for r in range(ra + sy, rb, sy)] if dy else []
    v2 = [(ca, r) for r in range(ra + sy, rb + sy, sy)] if dy else []
    h2 = [(c, rb) for c in range(ca + sx, cb, sx)] if dx else []
    return h1 + v1, v2 + h2


class _GridCost:
    """Cheap proxy of the router's cost for a placement {name: (col, row)}: grid length of each linked
    pair, a bend when they share no row or column, boxes in the way of the cheaper of the two L-shaped
    routes, and crossings of the straight centre lines. Weights are tenths, so every cost is an exact
    integer. A trial move is priced incrementally: only the pairs of the boxes that move, the pairs
    whose L-routes cross the cells that change, and the crossings of the moved centre lines are
    computed again. `work` counts the pair costs and crossing tests done."""

    def __init__(self, pairs, weights):
        self.pairs = list(pairs)
        self.wb, self.ww, self.wc = (int(round(w * 10)) for w in weights)
        self.inc = {}
        for i, (a, b) in enumerate(self.pairs):
            self.inc.setdefault(a, []).append(i)
            self.inc.setdefault(b, []).append(i)
        self.work = 0

    def _pair(self, i, P, occ):
        """(segment or None, cost of pair i without crossings, cells of its two L-routes)."""
        a, b = self.pairs[i]
        self.work += 1
        if a not in P or b not in P:
            return None, 0, ()
        (ca, ra), (cb, rb) = P[a], P[b]
        dx, dy = abs(ca - cb), abs(ra - rb)
        r1, r2 = _l_routes(P, a, b)
        way = min(sum(1 for x in r1 if x in occ and occ[x] not in (a, b)),
                  sum(1 for x in r2 if x in occ and occ[x] not in (a, b)))
        return ((ca, ra), (cb, rb)), 10 * (dx + dy) + (self.wb if dx and dy else 0) + self.ww * way, r1 + r2

    def load(self, P):
        self.P = dict(P)
        self.occ = {v: k for k, v in self.P.items()}
        n = len(self.pairs)
        self.seg, self.term, self.cells = [None] * n, [0] * n, [()] * n
        self.cellmap = {}
        for i in range(n):
            self.seg[i], self.term[i], self.cells[i] = self._pair(i, self.P, self.occ)
            for c in self.cells[i]:
                self.cellmap.setdefault(c, set()).add(i)
        self.xs = [set() for _ in range(n)]
        live = [i for i in range(n) if self.seg[i]]
        for k, i in enumerate(live):
            for j in live[k + 1:]:
                self.work += 1
                if _segs_cross(self.seg[i][0], self.seg[i][1], self.seg[j][0], self.seg[j][1]):
                    self.xs[i].add(j)
                    self.xs[j].add(i)
        self.total = sum(self.term) + self.wc * sum(len(x) for x in self.xs) // 2
        return self.total

    def trial(self, changes):
        """Cost of the placement after moving the boxes of `changes` {name: cell} (a box not placed
        yet is added), without changing the loaded one."""
        P2 = dict(self.P)
        P2.update(changes)
        occ2 = {v: k for k, v in P2.items()}
        T = {i for nm in changes for i in self.inc.get(nm, ())}
        moved = {self.P[nm] for nm in changes if nm in self.P} | set(changes.values())
        A = set()
        for c in moved:
            A |= self.cellmap.get(c, set())
        A -= T
        delta, newseg = 0, {}
        for i in T | A:
            s, t, _ = self._pair(i, P2, occ2)
            delta += t - self.term[i]
            if i in T:
                newseg[i] = s
        old_x = sum(len(self.xs[i]) for i in T) - sum(len(self.xs[i] & T) for i in T) // 2
        new_x = 0
        live = [j for j in range(len(self.pairs)) if j not in T and self.seg[j]]
        tl = sorted(i for i in T if newseg[i])
        for k, i in enumerate(tl):
            p, q = newseg[i]
            for j in live:
                self.work += 1
                if _segs_cross(p, q, self.seg[j][0], self.seg[j][1]):
                    new_x += 1
            for j in tl[k + 1:]:
                self.work += 1
                if _segs_cross(p, q, newseg[j][0], newseg[j][1]):
                    new_x += 1
        return self.total + delta + self.wc * (new_x - old_x)


def place(nodes, edges, weights=PORTFOLIO[0], meter=None):
    """Grid cell (col, row) of every box, chosen by the script (RP-16): people on the top row, the
    core and core-module systems as one block in the middle of the organization's cells, external
    parties in the rightmost column, shared systems around the block. A deterministic local search
    (fixed order, no randomness) lowers a cheap proxy of the router's cost: grid length + bends +
    boxes in the way + crossings of straight center lines. Returns {name: (col, row)}; empty rows and
    columns are dropped later. meter: {"work": n}, increased by the work done (see WORK_BUDGET)."""
    P_BEND, P_WAY, P_CROSS, KC_EXTRA = weights
    # placement zone: core and core-module share the middle block (4.1.0, one box per system); any
    # other zone but person and external is placed as shared (the ERD's tables are all "shared")
    zone = {k: "core" if n["zone"] in ("core", "core-module") else
            n["zone"] if n["zone"] in ("person", "external") else "shared" for k, n in nodes.items()}
    people = sorted(k for k in nodes if zone[k] == "person")
    core = sorted(k for k in nodes if zone[k] == "core")
    ext = sorted(k for k in nodes if zone[k] == "external")
    inner = sorted(k for k in nodes if zone[k] == "shared")
    n_in = len(inner) + len(core)
    # the core block: wider than tall, a fifth of its cells free so its boxes can move; one core box
    # keeps the single centre cell of 4.0
    cbw = 1 if len(core) <= 1 else math.ceil(math.sqrt(len(core) * 2))
    cbh = 1 if len(core) <= 1 else math.ceil(len(core) * 1.25 / cbw)
    need = len(inner) + max(1, len(inner) // 4) if inner else 0       # a quarter of the shared cells stay free
    kc = max(2, math.ceil(math.sqrt(n_in * 1.6)) + KC_EXTRA, cbw)    # wider than tall: screens are
    kr = max(1, len(ext), cbh, math.ceil((need + (cbw * cbh if core else 0)) / kc))
    top = 1 if people else 0
    while True:
        c0, r0 = (kc - cbw) // 2, top + (kr - cbh) // 2
        block = [(c0 + c, r0 + r) for r in range(cbh) for c in range(cbw)] if core else []
        others = [(c, top + r) for r in range(kr) for c in range(kc) if (c, top + r) not in block]
        if len(others) >= need:
            break
        kc, kr = (kc + 1, kr) if kc <= kr else (kc, kr + 1)
    cells = {"person": [(c, 0) for c in range(max(kc, len(people)))], "core": block, "shared": others,
             "external": [(kc, top + r) for r in range(kr)]}
    centre = (c0 + (cbw - 1) // 2, r0 + (cbh - 1) // 2)
    nb0 = {k: 0 for k in nodes}
    for e in edges:
        if e["a"] != e["b"] and e["a"] in nb0 and e["b"] in nb0:
            nb0[e["a"]] += 1
            nb0[e["b"]] += 1
    pos = {min(core, key=lambda k: (-nb0[k], k)): centre} if core else {}  # the most linked core box in the middle
    nb = {k: [] for k in nodes}
    for e in edges:
        if e["a"] != e["b"]:
            nb[e["a"]].append(e["b"])
            nb[e["b"]].append(e["a"])
    pairs = sorted({tuple(sorted((e["a"], e["b"]))) for e in edges if e["a"] != e["b"]})
    G = _GridCost(pairs, (P_BEND, P_WAY, P_CROSS))
    G.load(pos)

    # greedy start: the middle core box first, then by links to what is already placed, most linked first
    order = [k for k in sorted(nodes, key=lambda k: (-len(nb[k]), k)) if k not in pos]
    placed_set = set(pos)
    while order:
        order.sort(key=lambda k: (-sum(1 for x in nb[k] if x in placed_set), -len(nb[k]), k))
        k = order.pop(0)
        taken = set(pos.values())
        free = [c for c in cells[zone[k]] if c not in taken]
        best = min(free, key=lambda c: (G.trial({k: c}), c))
        pos[k] = best
        placed_set.add(k)
        G.load(pos)
    # local search: move a box to a free cell of its zone, or swap it with a box of the same zone
    cur = G.total
    movable = [k for k in sorted(nodes, key=lambda k: (zone[k], k)) if zone[k] != "core" or len(core) > 1]
    for _ in range(_search_rounds(len(nodes))):
        better = False
        for k in movable:
            taken = {v: x for x, v in pos.items()}
            best, best_c = None, cur
            for c in cells[zone[k]]:
                if c == pos[k]:
                    continue
                other = taken.get(c)
                if other is not None and zone.get(other) != zone[k]:
                    continue
                change = {k: c}
                if other is not None:
                    change[other] = pos[k]
                tc = G.trial(change)
                if tc < best_c:
                    best, best_c = change, tc
            if best is not None:
                pos.update(best)
                cur, better = G.load(pos), True
        if not better:
            break
    if meter is not None:
        meter["work"] = meter.get("work", 0) + G.work
    return pos


def landscape(title, model, desc, mid="ls"):
    """C4 picture: one box per system coloured by its zone (core, core-module, shared, external, person,
    with a colour legend); the outside parties in an External frame. The script places every box on a grid (place), each
    column as wide as its own widest box and each row as tall as its tallest, empty rows and columns
    dropped; each line routed from any side of a box to any side of another. Several placements are
    drawn (PORTFOLIO, fixed order) and the best drawing is kept: fewest text problems, then crossings,
    bends and length. mid: marker id, unique in the page that shows the picture inline.
    Returns (svg, problems, stats)."""
    nodes = {n["name"]: n for n in model["nodes"]}
    edges = [e for e in model["edges"] if e["a"] in nodes and e["b"] in nodes]
    best, seen, meter = None, set(), {"work": 0}
    for k, w in enumerate(PORTFOLIO):
        if best and k >= MIN_TRIES and (meter["work"] > WORK_BUDGET or (k >= FIRST_TRIES and not best[1])):
            break
        grid = place(nodes, edges, w, meter)
        key = tuple(sorted(grid.items()))
        if key in seen:
            continue
        seen.add(key)
        res = _draw(title, model, grid, desc, mid, meter)
        score = (len(res[1]), res[2]["crossings"] * 10 + res[2]["bends"] * 3 + res[2]["length"] / 100)
        if best is None or score < best[3]:
            best = res + (score,)
    return best[:3]


def _draw(title, model, grid, desc, mid, meter=None):
    """The landscape SVG for one placement -> (svg, problems, stats)."""
    nodes = {n["name"]: n for n in model["nodes"]}
    edges = [dict(e) for e in model["edges"] if e["a"] in nodes and e["b"] in nodes]
    for k, n in nodes.items():
        n = nodes[k] = dict(n)
        n["col"], n["row"] = grid[k]
    cols = sorted({n["col"] for n in nodes.values()})
    rows = sorted({n["row"] for n in nodes.values()})
    ci = {c: i for i, c in enumerate(cols)}
    ri = {r: i for i, r in enumerate(rows)}
    deg = {k: sum(1 for e in edges if k in (e["a"], e["b"])) for k in nodes}
    size = {k: _box_size(n, deg[k]) for k, n in nodes.items()}
    ncol = (max(ci.values()) + 1) if ci else 1
    nrow = (max(ri.values()) + 1) if ri else 1
    cw = [GAPX] * ncol
    rh = [GAPY] * nrow
    for k, n in nodes.items():
        cw[ci[n["col"]]] = max(cw[ci[n["col"]]], size[k][0] + GAPX)
        rh[ri[n["row"]]] = max(rh[ri[n["row"]]], size[k][1] + GAPY)
    X0, Y0 = 48, 40
    cx = [X0 + sum(cw[:i]) + cw[i] / 2 for i in range(ncol)]
    cy = [Y0 + sum(rh[:i]) + rh[i] / 2 for i in range(nrow)]
    legend = [z for z in ZONE_LEGEND if any(n["zone"] == z[0] for n in nodes.values())]
    # the picture is at least as wide as its two legend lines: the viewBox would cut them otherwise
    W = _snap8(max(X0 * 2 + sum(cw), 48 + sum(42 + text_w(t, 12) for _, _, t in legend), 48 + text_w(LINE_LEGEND, 12)) + S - 1)
    H = _snap8(Y0 * 2 + sum(rh) + 46 + S - 1)   # two legend lines: zone colours, line styles
    B = {}
    for k, n in nodes.items():
        w, h, _ = size[k]
        B[k] = (_snap8(cx[ci[n["col"]]] - w / 2), _snap8(cy[ri[n["row"]]] - h / 2), w, h)
    # 4.1.0: the box colour says the zone; only the outside parties keep a frame
    frames, problems = [], []
    ext = [k for k, n in nodes.items() if n["zone"] == "external"]
    if ext:
        rs = [B[x] for x in ext]
        x0, y0 = min(r[0] for r in rs) - PAD, min(r[1] for r in rs) - PAD
        x1, y1 = max(r[0] + r[2] for r in rs) + PAD, max(r[1] + r[3] for r in rs) + PAD + TITLE
        frames.append((x0, y0, x1 - x0, y1 - y0, "zone ext", "External", set(ext)))
    for f in frames:
        allowed = f[6]
        for k, r in B.items():
            if k not in allowed and _hit(r, f[:4]):
                problems.append("%s: zone frame %r covers box %r (the script's placement failed: report it)" % (title, f[5], k))
    titles = [(f[0] + 8, f[1] + f[3] - 22, text_w(f[5], 13) + 8, 18) for f in frames]
    # route: shortest pairs first
    blocked = set()
    for x, y, w, h in list(B.values()) + titles:
        for gx in range(int(x) // S - RING, int(x + w + 1) // S + RING + 1):
            for gy in range(int(y) // S - RING, int(y + h) // S + RING + 1):
                blocked.add((gx, gy))
    used = {}
    order = sorted(edges, key=lambda e: (abs(B[e["a"]][0] - B[e["b"]][0]) + abs(B[e["a"]][1] - B[e["b"]][1]), e["a"], e["b"]))
    for e in order:
        e["pts"] = _astar(B, e["a"], e["b"], blocked, used, W // S + 1, H // S + 1, meter=meter)
        if e["pts"] is None:
            problems.append("%s: no route from %r to %r, the line is left out of the picture (the script's placement left no free path: report it; never change the content to fit the picture)" % (title, e["a"], e["b"]))
            continue
        for c, o in _cells_of(e["pts"]):
            used.setdefault(c, set()).add(o)
        n = len(e["tps"])
        e["text"] = (e.get("label") or "") + (" (%d)" % n if n else "")
    walls = []
    for f in frames:
        fx, fy, fw, fh = f[:4]
        walls += [((fx, fy), (fx + fw, fy)), ((fx, fy + fh), (fx + fw, fy + fh)), ((fx, fy), (fx, fy + fh)), ((fx + fw, fy), (fx + fw, fy + fh))]
    _place_labels(B, order, W, H, titles, walls, meter=meter)
    g = Geo(title)
    out = head(W, H, title, desc, mid)
    for f in frames:
        out.append('  <rect class="%s" x="%g" y="%g" width="%g" height="%g" rx="10"/>' % (f[4], f[0], f[1], f[2], f[3]))
        out.append('  <text class="zt" x="%g" y="%g">%s</text>' % (f[0] + 12, f[1] + f[3] - 8, escape(f[5])))
        g.text(f[0] + 12, f[1] + f[3] - 8, f[5], 13)
    for i, e in enumerate(order):
        if not e["pts"]:
            continue
        key = "edge%d" % i
        g.edge(e["pts"], (e["a"], e["b"]), key)
        ids = ",".join(t["ID"] for t in e["tps"])
        tip = "%s → %s: %s" % (e["a"], e["b"], e.get("label") or "") + (" — " + "; ".join("%s %s → %s: %s" % (
            t["ID"], t["from"], t["to"], t["Business message"]) for t in e["tps"]) if e["tps"] else "")
        out.append('  <g class="ln"%s data-a=%s data-b=%s><title>%s</title>' % (' data-tps="%s"' % ids if ids else "", quoteattr(e["a"]),
                                                                    quoteattr(e["b"]), escape(tip)))
        d = ortho_path(e["pts"])
        retired = nodes[e["a"]]["retired"] or nodes[e["b"]]["retired"]
        out.append('    <path class="hit" d="%s"/>' % d)
        out.append('    <path class="edge%s%s" d="%s" marker-end="url(#%s)"%s/>' % (" d" if e["dashed"] else "", " retired" if retired else "",
                                                                                 d, mid, ' marker-start="url(#%s)"' % mid if e["both"] else ""))
        if e.get("lab"):
            lx, ly, lw, lh = e["lab"]
            # left of a vertical stretch of its own line: align the text to the line, not away from it
            right = any(p[0] == q[0] and abs(p[0] - (lx + lw + 6)) < 1 for p, q in zip(e["pts"], e["pts"][1:]))
            out.append('    <rect class="mask" x="%g" y="%g" width="%g" height="%g" rx="3"/>' % (lx, ly, lw, lh))
            for j, t in enumerate(e["lines"]):
                tx, anchor = (lx + lw - 4, "end") if right else (lx + 4, "start")
                out.append('    <text class="lbl" x="%g" y="%g"%s>%s</text>' % (
                    tx, ly + 12 + 16 * j, ' text-anchor="end"' if right else "", escape(t)))
                g.text(tx, ly + 12 + 16 * j, t, 12, anchor, owner=key)
        elif e["text"]:
            problems.append("%s: no free straight stretch for the label of %s – %s: shorten it or move a box" % (title, e["a"], e["b"]))
        out.append("  </g>")
    for k, n in nodes.items():
        x, y, w, h = B[k]
        g.box(k, x, y, w, h)
        out.append("  <g data-system=%s>" % quoteattr(k))
        out.append("    <title>%s</title>" % escape(k + " (%s)" % n["zone"] + (" — " + n["role"] if n["role"] else "")))
        if n["zone"] == "person":
            out.append('    <rect class="person" x="%g" y="%g" width="%d" height="%d" rx="%d"/>' % (x, y, w, h, h // 2))
            out.append('    <text class="pn" x="%g" y="%g" text-anchor="middle">%s</text>' % (x + w / 2, y + h / 2 + 5, escape(k)))
            g.text(x + w / 2, y + h / 2 + 5, k, 14, "middle", owner=k)
        else:
            cls = "box" + {"core": " core", "core-module": " cmod", "external": " ext"}.get(n["zone"], "") + \
                (" retired" if n["retired"] else "")
            out.append('    <rect class="%s" x="%g" y="%g" width="%d" height="%d" rx="6"/>' % (cls, x, y, w, h))
            ty = y + h / 2 + 5
            out.append('    <text class="nm" x="%g" y="%g" text-anchor="middle">%s</text>' % (x + w / 2, ty, escape(k)))
            g.text(x + w / 2, ty, k, 14, "middle", owner=k)
        out.append("  </g>")
    # colour legend: the zones drawn, in a fixed order, so a reader never has to guess a colour
    x = 24
    for zone, cls, text in legend:
        out.append('  <rect class="%s" x="%d" y="%d" width="16" height="12" rx="3"/>' % (cls, x, H - 44, ))
        out.append('  <text class="leg" x="%d" y="%d">%s</text>' % (x + 22, H - 34, escape(text)))
        g.text(x + 22, H - 34, text, 12)
        x += 22 + text_w(text, 12) + 20
    out.append('  <text class="leg" x="24" y="%d">%s</text>' % (H - 12, LINE_LEGEND))
    g.text(24, H - 12, LINE_LEGEND, 12)
    out.append("</svg>")
    problems += g.problems()
    return "\n".join(out) + "\n", problems, g.stats()


LINE_LEGEND = "solid: call · dashed: reads data · (n): touchpoints · arrow: direction of the call"
# zone, box class, legend text (output-contract §2)
ZONE_LEGEND = [("person", "person", "person"),
               ("core", "box core", "core: built for the project"),
               ("core-module", "box cmod", "core-module: the project's module in a system other products use"),
               ("shared", "box", "shared: used, nothing built"),
               ("external", "box ext", "external: outside the organization")]


# --------------------------------------------------------------------------- lifecycle
# A lifecycle uses the landscape's grid and router (RP-16, "one code, one way of looking"): the script
# places the states on a grid (layered along the transitions: the start on the left or top, states with
# no way out at the far side), routes every transition from any side of a box to any side of another
# (_astar), puts each label on a free straight stretch of its own line (_place_labels) and measures
# the drawing with Geo. Several placements are drawn and the best kept, like the landscape.
LC_PSEUDO = ("(start)", "(end)")
LC_LABEL_MAX = 260   # a label longer than two lines of this width is cut with … (the tooltip keeps it whole)


def _lc_layers(states, pairs):
    """Grid column of each state: layered along the transitions (cycles broken in table order), the
    start in the first column, every state with no way out (and the end) in the last one."""
    layer = layers_of(states, pairs)
    last = max(layer.values()) if layer else 0
    outs = {a for a, b in pairs}
    for s in states:
        if s == "(end)" or (s not in outs and s != "(start)"):
            layer[s] = last
    if "(start)" in layer:
        layer["(start)"] = 0
    return layer


def _lc_place(states, pairs, transpose=False, search=True):
    """{state: (col, row)}: layers as columns (rows when transposed), each layer ordered by the
    barycenter of its neighbours, then a deterministic local search moves a state within its layer
    while the router's proxy cost (_GridCost) drops."""
    layer = _lc_layers(states, pairs)
    cols = order_layers(states, layer, pairs)
    rows = max((len(c) for c in cols.values()), default=1)
    pos = {}
    for L in sorted(cols):
        off = (rows - len(cols[L])) // 2
        for i, n in enumerate(cols[L]):
            pos[n] = (L, off + i)
    upairs = sorted({tuple(sorted(p)) for p in pairs})
    if search:
        G = _GridCost(upairs, (1.5, 6, 5))
        cur = G.load(pos)
        for _ in range(20):
            better = False
            for k in states:
                L = pos[k][0]
                taken = {v: x for x, v in pos.items()}
                best, best_c = None, cur
                for r in range(rows + 1):
                    c = (L, r)
                    if c == pos[k]:
                        continue
                    change = {k: c}
                    if c in taken:
                        change[taken[c]] = pos[k]
                    tc = G.trial(change)
                    if tc < best_c:
                        best, best_c = change, tc
                if best is not None:
                    pos.update(best)
                    cur, better = G.load(pos), True
            if not better:
                break
    if transpose:
        pos = {k: (r, c) for k, (c, r) in pos.items()}
    return pos


def _lc_size(s, degree):
    if s in LC_PSEUDO:
        return (16, 16) if degree <= 4 else (48, 48)   # one port per side; more ways in or out need a bigger box
    return _snap8(max(112, text_w(s, 14) + 40) + S - 1), 48


def lifecycle(name, rows, mid="lc"):
    """rows: [{'From','Event','To','Rules'}]; '(start)' / '(end)' are the pseudo-states. mid: marker id.
    Returns (svg, problems, stats) like landscape."""
    trans = [(r["From"].strip(), r["To"].strip(), r["Event"].strip(), r.get("Rules", "").strip()) for r in rows]
    states = []
    for a, b, _, _ in trans:
        for s in (a, b):
            if s and s not in states:
                states.append(s)
    if "(start)" in states:  # start first so it lands in the first column
        states.remove("(start)")
        states.insert(0, "(start)")
    edges = []
    for a, b, ev, rules in trans:
        if not (a and b):
            continue
        text = ev if ev and ev not in ("—", "-") else ""
        if text_w(text, 12) > 2 * LC_LABEL_MAX:
            text = " ".join(wrap_px(text, LC_LABEL_MAX, 12, 2))
        edges.append(dict(a=a, b=b, ev=ev, rules=rules, text=text))
    pairs = [(e["a"], e["b"]) for e in edges if e["a"] != e["b"]]
    best, seen = None, set()
    for transpose, search in ((False, False), (False, True), (True, True)):
        grid = _lc_place(states, pairs, transpose, search)
        key = tuple(sorted(grid.items()))
        if key in seen:
            continue
        seen.add(key)
        res = _lc_draw(name, states, edges, grid, mid)
        score = (len(res[1]), res[2]["crossings"] * 10 + res[2]["bends"] * 3 + res[2]["length"] / 100)
        if best is None or score < best[3]:
            best = res + (score,)
    return best[:3]


def _grid_route(title, names, size, edges, grid, foot=0, meter=None):
    """Boxes on the grid and every line routed, for a diagram with no zones (lifecycle, ERD): each column
    as wide as its widest box plus room for the widest label on one or two lines, each row as tall as its
    tallest box; a line back to the same box is a fixed loop over a corner, drawn first; the other lines
    are routed shortest first (_astar), then every label is put on a free stretch of its line
    (_place_labels). edges: dicts with a, b, text; each gets pts, lab, lines. foot: room at the bottom.
    Returns (W, H, boxes, edge order, problems)."""
    cols = sorted({c for c, _ in grid.values()})
    rws = sorted({r for _, r in grid.values()})
    ci = {c: i for i, c in enumerate(cols)}
    ri = {r: i for i, r in enumerate(rws)}
    # room between columns for the widest label on one or two lines
    lab = max([min(text_w(e["text"], 12), text_w(e["text"], 12) / 2 + 24) + 8 for e in edges if e["text"]] or [0])
    gapx = _snap8(min(360, max(GAPX, lab + 56)))
    cw, rh = [gapx] * len(cols), [GAPY] * len(rws)
    for s in names:
        c, r = grid[s]
        cw[ci[c]] = max(cw[ci[c]], size[s][0] + gapx)
        rh[ri[r]] = max(rh[ri[r]], size[s][1] + GAPY)
    X0, Y0 = 40, 40
    cx = [X0 + sum(cw[:i]) + cw[i] / 2 for i in range(len(cols))]
    cy = [Y0 + sum(rh[:i]) + rh[i] / 2 for i in range(len(rws))]
    W = _snap8(X0 * 2 + sum(cw) + S - 1)
    H = _snap8(Y0 * 2 + sum(rh) + foot + S - 1)
    B = {}
    for s in names:
        w, h = size[s]
        c, r = grid[s]
        B[s] = (_snap8(cx[ci[c]] - w / 2), _snap8(cy[ri[r]] - h / 2), w, h)
    problems = []
    blocked = set()
    for x, y, w, h in B.values():
        for gx in range(int(x) // S - RING, int(x + w + 1) // S + RING + 1):
            for gy in range(int(y) // S - RING, int(y + h) // S + RING + 1):
                blocked.add((gx, gy))
    used = {}
    # a line back to the same box: a fixed loop over a corner of its box, drawn first
    loops = {}
    for e in edges:
        if e["a"] != e["b"]:
            continue
        x, y, w, h = B[e["a"]]
        k = loops.get(e["a"], 0)
        loops[e["a"]] = k + 1
        if k % 2 == 0:   # out of the top, back into the right side
            e["pts"] = [(_snap8(x + 16), y), (_snap8(x + 16), y - 40), (x + w + 40, y - 40), (x + w + 40, _snap8(y + h / 2)),
                        (x + w, _snap8(y + h / 2))]
        else:            # out of the bottom, back into the left side
            e["pts"] = [(_snap8(x + w - 16), y + h), (_snap8(x + w - 16), y + h + 40), (x - 40, y + h + 40),
                        (x - 40, _snap8(y + h / 2)), (x, _snap8(y + h / 2))]
        for c, o in _cells_of(e["pts"]):
            used.setdefault(c, set()).add(o)
    order = sorted(range(len(edges)), key=lambda i: (abs(B[edges[i]["a"]][0] - B[edges[i]["b"]][0]) +
                                                      abs(B[edges[i]["a"]][1] - B[edges[i]["b"]][1]), i))
    for i in order:
        e = edges[i]
        if e["a"] == e["b"]:
            continue
        e["pts"] = _astar(B, e["a"], e["b"], blocked, used, W // S + 1, H // S + 1, meter=meter)
        if e["pts"] is None:
            problems.append("%s: no route from %r to %r, the line is left out of the picture (the script's placement left no free path: report it; never change the content to fit the picture)" % (title, e["a"], e["b"]))
            continue
        for c, o in _cells_of(e["pts"]):
            used.setdefault(c, set()).add(o)
    _place_labels(B, [edges[i] for i in order], W, H, (), meter=meter)
    return W, H, B, order, problems


def _lc_draw(name, states, edges, grid, mid):
    """The lifecycle SVG for one placement -> (svg, problems, stats)."""
    title = "States of " + name
    edges = [dict(e) for e in edges]
    degree = {s: 0 for s in states}
    for e in edges:
        degree[e["a"]] += 1
        degree[e["b"]] += 1
    size = {s: _lc_size(s, degree[s]) for s in states}
    W, H, B, order, problems = _grid_route(title, states, size, edges, grid)
    g = Geo(title)
    out = head(W, H, title, "States of %s and the events that move it between them. Click a transition for its rule." % name, mid)
    for i in order:
        e = edges[i]
        if not e.get("pts"):
            continue
        key = "t%d" % i
        a, b = e["a"], e["b"]
        ref = e["rules"].split(",")[0].strip() if e["rules"] and e["rules"] not in ("—", "-") else ""
        attr = " data-ref=%s data-rules=%s" % (quoteattr(ref), quoteattr(e["rules"])) if ref else ""
        out.append('  <g class="ln"%s><title>%s</title>' % (attr, escape("%s → %s: %s%s" % (a, b, e["ev"], (" (" + e["rules"] + ")") if ref else ""))))
        g.edge(e["pts"], (a, b), key)
        d = ortho_path(e["pts"])
        out.append('    <path class="hit" d="%s"/><path class="edge" d="%s" marker-end="url(#%s)"/>' % (d, d, mid))
        if e.get("lab"):
            lx, ly, lw, lh = e["lab"]
            right = any(p[0] == q[0] and abs(p[0] - (lx + lw + 6)) < 1 for p, q in zip(e["pts"], e["pts"][1:]))
            out.append('    <rect class="mask" x="%g" y="%g" width="%g" height="%g" rx="3"/>' % (lx, ly, lw, lh))
            for j, t in enumerate(e["lines"]):
                tx, anchor = (lx + lw - 4, "end") if right else (lx + 4, "start")
                out.append('    <text class="lbl" x="%g" y="%g"%s>%s</text>' % (
                    tx, ly + 12 + 16 * j, ' text-anchor="end"' if right else "", escape(t)))
                g.text(tx, ly + 12 + 16 * j, t, 12, anchor, owner=key)
        elif e["text"]:
            problems.append("%s: no free straight stretch for the label of %s → %s: shorten the event" % (title, a, b))
        out.append("  </g>")
    for s in states:
        x, y, w, h = B[s]
        g.box(s, x, y, w, h)
        if s == "(start)":
            out.append('  <circle class="dot" cx="%g" cy="%g" r="%g"/>' % (x + w / 2, y + h / 2, w / 2 - 1))
        elif s == "(end)":
            out.append('  <circle class="ring" cx="%g" cy="%g" r="%g"/><circle class="dot" cx="%g" cy="%g" r="%g"/>'
                       % (x + w / 2, y + h / 2, w / 2 - 1, x + w / 2, y + h / 2, w / 2 - 5))
        else:
            out.append("  <g>")
            node_box(out, x + w / 2, y + h / 2, w, h, "box", s, "", geo=g, key=s)
            out.append("  </g>")
    out.append("</svg>")
    problems += g.problems()
    return "\n".join(out) + "\n", problems, g.stats()


# --------------------------------------------------------------------------- ERD
# One product-wide ERD, drawn with the landscape's placement and the lifecycle's
# grid router: a box per table (its name, and the domains whose Key data concepts name it), a line per
# pair of related tables labelled with the joining column(s); crow's foot at a "many" end, a bar at a
# "one" end; solid when the code or the database declares the relation, dashed for a logical reference.
ERD_DEFS = ('<defs><marker id="%s-n" viewBox="0 0 16 16" refX="16" refY="8" markerWidth="14" markerHeight="14" '
            'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path class="cf" d="M16 1L3 8L16 15M3 8H16"/></marker>'
            '<marker id="%s-1" viewBox="0 0 16 16" refX="16" refY="8" markerWidth="14" markerHeight="14" '
            'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path class="cf" d="M9 1V15"/></marker></defs>')


def _erd_size(t):
    sub = " · ".join(t["domains"])
    w = max(128, text_w(t["name"], 14) + 40, text_w(sub, 12) + 32 if sub else 0)
    return _snap8(w + S - 1), 56 if sub else 48


def erd(title, model, desc, mid="erd"):
    """model: {tables: [{name, domains}], edges: [{a, b, ends: [end of a, end of b] ('1' or 'N'), fields,
    dashed}]}. Several placements are drawn (PORTFOLIO, within WORK_BUDGET) and the best kept, like the
    landscape. A label with no free stretch is left out (its line keeps the tooltip) and counted in
    stats['unlabeled']. Returns (svg, problems, stats)."""
    tables = model["tables"]
    edges = [dict(a=e["a"], b=e["b"], text=", ".join(e["fields"]), ends=e["ends"], dashed=e["dashed"]) for e in model["edges"]]
    # a table with no line takes no part in the search: it goes to the last rows, packed in name order
    linked = {x for e in edges for x in (e["a"], e["b"])}
    lone = sorted(t["name"] for t in tables if t["name"] not in linked)
    nodes = {t["name"]: {"name": t["name"], "zone": "shared"} for t in tables if t["name"] in linked}
    size = {t["name"]: _erd_size(t) for t in tables}
    best, seen, meter = None, set(), {"work": 0}
    for k, w in enumerate(PORTFOLIO):
        if best and k >= MIN_TRIES and (meter["work"] > WORK_BUDGET or (k >= FIRST_TRIES and not best[1])):
            break
        grid = place(nodes, edges, w, meter) if nodes else {}
        key = tuple(sorted(grid.items()))
        if key in seen:
            continue
        seen.add(key)
        res = _erd_draw(title, desc, tables, size, edges, grid, mid, meter, lone)
        score = (len(res[1]), res[2]["unlabeled"], res[2]["crossings"] * 10 + res[2]["bends"] * 3 + res[2]["length"] / 100)
        if best is None or score < best[3]:
            best = res + (score,)
    return best[:3]


LONE_HEAD = "Tables with no relation"


def _erd_lone(B, W, H, lone, size):
    """The tables with no line, packed left to right in name order under the related ones, as wide as the
    picture (at least 960 px). Adds their boxes to B -> (W, H, y of the block heading or None)."""
    if not lone:
        return W, H, None
    width = max(W, 960)
    hy = H if B else 40
    x, y, rh = 40, hy + 16, 0
    for n in lone:
        w, h = size[n]
        if x > 40 and x + w > width - 40:
            x, y, rh = 40, y + rh + 24, 0
        B[n] = (x, y, w, h)
        x, rh = _snap8(x + w + 24), max(rh, h)
    return _snap8(max(W, width)), _snap8(y + rh + 40), hy


def _erd_draw(title, desc, tables, size, edges, grid, mid, meter=None, lone=()):
    """The ERD SVG for one placement -> (svg, problems, stats)."""
    edges = [dict(e) for e in edges]
    names = [t["name"] for t in tables if t["name"] not in lone]
    W, H, B, order, problems = _grid_route(title, names, size, edges, grid, foot=0 if lone else 24, meter=meter)
    W, H, hy = _erd_lone(B, W, H, list(lone), size)
    if hy is not None:
        H += 24
    g = Geo(title)
    out = head(W, H, title, desc, mid)
    out.append(ERD_DEFS % (mid, mid))
    if hy is not None:
        out.append('  <text class="leg" x="40" y="%d">%s</text>' % (hy, LONE_HEAD))
        g.text(40, hy, LONE_HEAD, 12)
    unlabeled = 0
    for i in order:
        e = edges[i]
        if not e.get("pts"):
            continue
        key = "r%d" % i
        a, b = e["a"], e["b"]
        g.edge(e["pts"], (a, b), key)
        tip = "%s (%s) – %s (%s)%s%s" % (a, e["ends"][0], b, e["ends"][1], ": " + e["text"] if e["text"] else "",
                                       " · logical reference" if e["dashed"] else "")
        out.append("  <g class=\"ln\" data-a=%s data-b=%s><title>%s</title>" % (quoteattr(a), quoteattr(b), escape(tip)))
        d = ortho_path(e["pts"])
        ma, mb = ("%s-%s" % (mid, "n" if x == "N" else "1") for x in e["ends"])
        out.append('    <path class="hit" d="%s"/><path class="edge%s" d="%s" marker-start="url(#%s)" marker-end="url(#%s)"/>'
                   % (d, " d" if e["dashed"] else "", d, ma, mb))
        if e.get("lab"):
            lx, ly, lw, lh = e["lab"]
            right = any(p[0] == q[0] and abs(p[0] - (lx + lw + 6)) < 1 for p, q in zip(e["pts"], e["pts"][1:]))
            out.append('    <rect class="mask" x="%g" y="%g" width="%g" height="%g" rx="3"/>' % (lx, ly, lw, lh))
            for j, t in enumerate(e["lines"]):
                tx, anchor = (lx + lw - 4, "end") if right else (lx + 4, "start")
                out.append('    <text class="lbl" x="%g" y="%g"%s>%s</text>' % (
                    tx, ly + 12 + 16 * j, ' text-anchor="end"' if right else "", escape(t)))
                g.text(tx, ly + 12 + 16 * j, t, 12, anchor, owner=key)
        elif e["text"]:
            unlabeled += 1
        out.append("  </g>")
    for t in tables:
        n = t["name"]
        x, y, w, h = B[n]
        g.box(n, x, y, w, h)
        out.append("  <g data-table=%s data-domains=%s><title>%s</title>" % (
            quoteattr(n), quoteattr(" ".join(t["domains"])),
            escape(n + (" — Key data concepts of " + ", ".join(t["domains"]) if t["domains"] else ""))))
        node_box(out, x + w / 2, y + h / 2, w, h, "box", n, " · ".join(t["domains"]), geo=g, key=n)
        out.append("  </g>")
    leg = "solid: declared in the code or the database · dashed: logical reference · crow's foot: many · bar: one · label: joining column"
    out.append('  <text class="leg" x="24" y="%d">%s</text>' % (H - 12, escape(leg)))
    g.text(24, H - 12, leg, 12)
    out.append("</svg>")
    problems += g.problems()
    stats = g.stats()
    stats["unlabeled"] = unlabeled
    return "\n".join(out) + "\n", problems, stats


# --------------------------------------------------------------------------- sequence, from a calls table
def ret_label(e):
    """Label of a return: the Fields received of its TP as plain text; none when the cell is empty or —.
    The one return of an alt group names its TPs."""
    if e.get("tps") and len(e["tps"]) > 1:
        return " / ".join(e["tps"])
    got = re.sub(r"[`*]", "", e["call"]["t"].get("Fields received", "")).strip()
    return "" if got in ("", "-") or got.startswith("—") else got   # "— (kết quả …)" receives nothing


ASYNC_RE = re.compile(r"\b(kafka|topics?|cdc|queues?|webhooks?)\b", re.I)


def is_ack(api):
    """The cell says (ack) outside its code spans — the callee answers at once, then goes on."""
    return bool(re.search(r"\back\b", re.sub(r"`[^`]*`", "", api), re.I))


def is_async(api):
    """A call with no return: the protocol before the first code span names Kafka, CDC, a topic, a
    queue or a webhook, or the cell says async (or `bất đồng bộ`) outside its code spans (`Task.async` is a
    name, not a mark), or it names Spring's `@Async` annotation, which runs the call on another thread."""
    return bool(ASYNC_RE.search(api.split("`")[0])
                or re.search(r"\basync\b|bất đồng bộ", re.sub(r"`[^`]*`", "", api), re.I)
                or re.search(r"`@Async\b", api))
SEQ_LEGEND = "solid: call, numbered in order · dashed: reads data · dotted with open head: return"


BG_TITLE = "background"
BG_BESIDE = BG_TITLE + ": runs in parallel with what follows"
NO_TABLE = "no calls table yet"
NO_STEP = "no step of its own to show here"
ENDS = "ends here"


def answer_text(r):
    """Text of an answer: what comes back, then its condition, so a cut takes the condition first."""
    return " ".join(x for x in (r["what"], "[%s]" % r["when"] if r["when"] else "") if x)


def loops(r):
    """A call drawn as a loop: a processing step, or a touchpoint from a system to itself."""
    return r["t"]["from"] == r["t"]["to"]


def table_events(rows):
    """Drawing order of the rows of a calls table (flowcalls.rows) -> (events, activations).

    A row is a `call` (numbered arrow, or a loop when `self`), an `answer` to the calls `ofs` names, or a
    `flow` that has no table. Its `frames` is the stack of boxes it sits in, outermost first: (kind, key,
    title, target, n), kind flow | bg | alt, n the compartment of an alt; for a flow no call opens, n is
    (what, when, stop), which only its title can say. Events: call, ret, note, fr_start, fr_sep, fr_end.

    Calls nest: a call made by the system called last sits inside that call, the first
    call from anyone else closes it, and its return is drawn then. A call whose answers are written in the
    table (`explicit`) gets only those; a write (`noret`), an asynchronous call and a loop get none. Before a
    system answers, the calls it is still waiting for come back. Calls opened in a box close at its end, so
    an alternative's return stays in its compartment; when the system every alternative calls is the one
    that goes on after the box (the calls that start a flow, above all), they stay open as one call."""
    ev, stack, acts = [], [], []

    def close_to(n):
        while len(stack) > n:
            e = stack.pop()
            tps = [e["row"]["tp"]]
            while e["held"] and len(stack) > n and stack[-1]["held"] == e["held"] and stack[-1]["row"]["t"]["from"] == e["row"]["t"]["from"]:
                acts.append(e)
                e["end"] = len(ev)
                e = stack.pop()
                tps.insert(0, e["row"]["tp"])
            if not e["row"]["explicit"]:
                ev.append({"type": "ret", "row": e["row"], "call": e["row"], "tps": tps, "i": e["i"]})
                e["end"] = len(ev) - 1
            else:
                e["end"] = len(ev)
            acts.append(e)

    def actor(r):
        """The system that does this row: who calls, who answers, who opens the flow."""
        return rows[r["ofs"][0]]["t"]["to"] if r["kind"] == "answer" else r["at"] if r["kind"] == "flow" else r["t"]["from"]

    def settle(r):
        """Close what this row shows to be over."""
        who = actor(r)
        if r["kind"] == "answer":
            at = [n for n, e in enumerate(stack) if e["i"] in r["ofs"]]
            waiting = next((n for n, e in enumerate(stack) if e["row"]["t"]["from"] == who and not e["row"]["explicit"]
                            and n > (min(at) if at else -1)), None)
            if waiting is not None:
                close_to(waiting)
        elif r["kind"] == "call" and (opens(r) or loops(r) or r["noret"] or any(who in (e["callee"], e["row"]["t"]["from"]) for e in stack)):
            # background work goes on beside the calls still waiting outside its box: it closes none of them
            box = next((f for f in reversed(r["frames"]) if f[0] == "bg"), None)
            known = any(e["callee"] == who for e in stack)
            while stack and stack[-1]["callee"] != who and (
                    known or box is None or box in stack[-1]["frames"] or stack[-1]["row"]["t"]["from"] == who):
                close_to(len(stack) - 1)

    def opens(r):
        return not loops(r) and not r["noret"] and (r["explicit"] or not is_async(r["t"].get("API / RPC / procedure", "")))

    held_of = {}   # alt key -> True when its calls stay open after the box
    for i, r in enumerate(rows):
        for depth, f in enumerate(r["frames"]):
            if f[0] == "alt" and f[1] not in held_of:
                same = [x for x in rows[i:] if len(x["frames"]) > depth and x["frames"][depth][:2] == f[:2]]
                after = rows[i + len(same)] if i + len(same) < len(rows) else None
                plain = all(x["kind"] == "call" and not loops(x) and not x["noret"] for x in same)
                held_of[f[1]] = plain and (any(x["start"] for x in same) or bool(
                    after and len({x["t"]["to"] for x in same}) == 1 and after["kind"] != "flow" and actor(after) == same[0]["t"]["to"]))

    cur = ()

    def leave(k):
        """Close the boxes deeper than k, innermost first, each after the calls opened in it."""
        for f in reversed(cur[k:]):
            if not (f[0] == "alt" and held_of[f[1]]):
                first = next((n for n, e in enumerate(stack) if any(x[:2] == f[:2] for x in e["frames"])), None)
                if first is not None:
                    close_to(first)
            ev.append({"type": "fr_end", "frame": f})

    n = 0
    for i, r in enumerate(rows):
        new, k = r["frames"], 0
        while k < min(len(cur), len(new)) and cur[k] == new[k]:
            k += 1
        turn = k < min(len(cur), len(new)) and cur[k][:2] == new[k][:2]   # the next compartment of the same alt
        leave(k + 1 if turn else k)
        if turn and not held_of[new[k][1]]:
            first = next((m for m, e in enumerate(stack) if any(x[:2] == new[k][:2] for x in e["frames"])), None)
            if first is not None:
                close_to(first)
        if not (turn and held_of[new[k][1]]):
            settle(r)
        if turn:
            ev.append({"type": "fr_sep", "frame": new[k]})
            k += 1
        ev.extend({"type": "fr_start", "frame": f} for f in new[k:])
        cur = new
        if r["kind"] == "flow":
            ev.append({"type": "note", "row": r})
        elif r["kind"] == "answer":
            ev.append({"type": "ret", "row": r, "call": rows[r["ofs"][0]], "callers": [rows[o]["t"]["from"] for o in r["ofs"]], "i": i})
            if r["final"]:
                for e in [e for e in stack if e["i"] in r["ofs"]]:
                    stack.remove(e)
                    e["end"] = len(ev) - 1
                    acts.append(e)
        else:
            n += 1
            ev.append({"type": "call", "row": r, "n": n, "i": i})
            if opens(r):
                if is_ack(r["t"].get("API / RPC / procedure", "")) and not r["explicit"]:
                    ev.append({"type": "ret", "row": r, "call": r, "tps": [r["tp"]], "i": i})
                    continue
                held = next((f[1] for f in new if f[0] == "alt" and held_of[f[1]]), None)
                held = None if held is None else (held,)
                stack.append({"i": i, "row": r, "callee": r["t"]["to"], "start": len(ev) - 1, "frames": new, "held": held,
                              "depth": sum(1 for e in stack if e["callee"] == r["t"]["to"] and not (held and e["held"] == held))})
    leave(0)
    close_to(0)
    return ev, acts


def _cond_lines(text, when, stop, span, px=12):
    """At most two lines of `<text> [when] · ends here`; the mark that a branch ends is never cut."""
    body = " ".join(x for x in (text, "[%s]" % when if when else "") if x)
    lines = wrap_px(body, span, px, 2) if body else []
    if not stop:
        return lines
    tail = " · " + ENDS
    if lines and text_w(lines[-1] + tail, px) <= span:
        lines[-1] += tail
    elif len(lines) < 2:
        lines.append(ENDS)
    else:
        lines[-1] = wrap_px(lines[-1].rstrip("…").rstrip() + " …", span - text_w(tail, px), px, 1)[0] + tail
    return lines


def _seq_base(out, g, x_of, LW, TOP, END):
    """The lifelines with their header boxes, repeated at the foot."""
    for p, x in x_of.items():
        low = "%s (bottom)" % p
        out.append("  <g class=\"lifeline\" data-system=%s><title>%s</title>" % (quoteattr(p), escape(p)))
        out.append('    <line class="hit" x1="%g" y1="%d" x2="%g" y2="%d"/>' % (x, TOP - 8, x, END))
        out.append('    <line class="life" x1="%g" y1="%d" x2="%g" y2="%d"/>' % (x, TOP - 8, x, END))
        out.append("  </g>")
        g.edge([(x, TOP - 8), (x, END)], (p, low), p)
        for key, y in ((p, TOP - 48), (low, END + 40)):
            out.append("  <g data-system=%s><title>%s</title>" % (quoteattr(p), escape(p)))
            node_box(out, x, y, LW - 32, 56, "box", p, "", geo=g, key=key)
            out.append("  </g>")


def _seq_frames(ev, x_of, LW):
    """The boxes of the picture in drawing order, each with its horizontal extent. A box holds every
    lifeline its rows touch, the text at the right of a loop, and the boxes inside it with a margin."""
    boxes, stack, parts = [], [], list(x_of)
    for e in ev:
        if e["type"] == "fr_start":
            b = {"frame": e["frame"], "lo": None, "hi": None, "seps": [], "ev": e}
            e["box"] = b
            boxes.append(b)
            stack.append(b)
        elif e["type"] == "fr_sep":
            e["box"] = stack[-1]
        elif e["type"] == "fr_end":
            b = stack.pop()
            e["box"] = b
            b["lo"], b["hi"] = b["lo"] - 8, b["hi"] + 8
            if stack:
                _grow(stack[-1], b["lo"], b["hi"])
        elif stack:
            if e["type"] == "note":
                xs = [x_of[e["row"]["at"]]]
            else:
                t = e["call"]["t"] if e["type"] == "ret" else e["row"]["t"]
                xs = [x_of[p] for p in [t["from"], t["to"]] + e.get("callers", [])]
            lo, hi = min(xs) - LW / 2 + 16, max(xs) + LW / 2 - 16
            if e["type"] == "call" and loops(e["row"]):   # the text of a loop runs to the next lifeline
                hi = xs[0] + LW + (LW / 2 - 16 if parts[-1] != e["row"]["t"]["from"] else 0)
            _grow(stack[-1], lo, hi)
    return boxes


def _grow(b, lo, hi):
    b["lo"] = lo if b["lo"] is None else min(b["lo"], lo)
    b["hi"] = hi if b["hi"] is None else max(b["hi"], hi)


def draw_rows(title, rows, mid="sq"):
    """The sequence of a calls table -> (svg, problems). rows: see table_events; `el` is the BPMN step the row
    names ("" for none). Each arrow carries data-call, the index of its row, and the title of a called flow
    data-goto-seq, the flow it opens."""
    parts = []
    for p in ([r["t"]["from"] for r in rows if r["kind"] == "call" and r.get("start")]
              + [p for r in rows if r["kind"] != "answer" for p in ((r["at"],) if r["kind"] == "flow" else (r["t"]["from"], r["t"]["to"]))]):
        if p not in parts:
            parts.append(p)
    ev, acts = table_events(rows)
    LW = snap(min(320, max(240, max([text_w(p, 14) + 40 for p in parts] or [0]))))
    deep = max([len(r["frames"]) for r in rows] or [0])
    LEFT, TOP, span = 24 + 8 * max(0, deep - 2), 116, LW - 24
    x_of = {p: LEFT + LW / 2 + i * LW for i, p in enumerate(parts)}
    boxes = _seq_frames(ev, x_of, LW)
    right = max([LEFT + max(1, len(parts)) * LW] + [b["hi"] for b in boxes]
                + [x_of[r["t"]["from"]] + LW - 12 for r in rows if r["kind"] == "call" and loops(r)])
    # the texts of every event first: its height depends on them
    cur = TOP - 20
    for e in ev:
        r = e.get("row")
        if e["type"] in ("fr_start", "fr_sep"):
            kind, _, label, _, n = e["frame"]
            b = e["box"]
            beside = any(x["type"] in ("call", "ret", "note") for x in ev[next(
                i for i, x in enumerate(ev) if x["type"] == "fr_end" and x["box"] is b):]) if kind == "bg" else False
            text = (BG_BESIDE if beside else BG_TITLE) if kind == "bg" else "[%s]" % label if kind == "alt" and label else label
            e["x"] = b["lo"] + (40 if kind == "alt" else 8)
            if kind == "flow" and n:
                e["lines"] = _cond_lines(label + (": " + n[0] if n[0] else ""), n[1], n[2], b["hi"] - e["x"] - 12, 13)
            else:
                e["lines"] = wrap_px(text, b["hi"] - e["x"] - 12, 12 if kind == "alt" else 13, 2) if text else []
            e["y"] = cur + 14
            cur = e["y"] + 22 + 15 * max(0, len(e["lines"]) - 1)
            if e["type"] == "fr_sep":
                b["seps"].append(e["y"])
        elif e["type"] == "fr_end":
            e["y"] = cur + 12
            cur = e["y"] + 4
        elif e["type"] == "note":
            e["y"] = cur + 18
            cur = e["y"] + 6
        elif e["type"] == "ret":
            if r["kind"] == "answer":
                e["lines"] = _cond_lines(r["what"], r["when"], r["stop"], span)
            else:
                lab = ret_label(e)
                e["lines"] = wrap_px(lab, span, 12, 1) if lab else []
            e["y"] = cur + 20 + (10 + 15 * (len(e["lines"]) - 1) if e["lines"] else 0)
            cur = e["y"] + 6
        else:
            t = r["t"]
            e["ct"] = (t.get("Contract") or "").strip() or r["tp"]
            msg = r["what"] or t["Business message"]
            shown = r["frames"] and r["frames"][-1][0] == "alt" and r["frames"][-1][2] == r["when"]   # the compartment says it
            wide = LW - 64 if t["from"] == t["to"] else span
            e["cond"] = _cond_lines("", "" if shown else r["when"], r["stop"], wide)
            if t["from"] == t["to"]:
                e["lines"] = wrap_px(msg if r["self"] else "%s · %s" % (e["ct"], msg), wide, 13, 3)
                e["y"] = cur + 24
                cur = e["y"] + max(30, 10 + 16 * (len(e["lines"]) - 1) + 15 * len(e["cond"]))
            else:
                e["lines"] = wrap_px("%s · %s" % (e["ct"], msg), span, 13, 2)
                e["y"] = cur + 34 + 18 * (len(e["lines"]) - 1)
                cur = e["y"] + 8 + (11 + 15 * (len(e["cond"]) - 1) if e["cond"] else 0)
    END = cur + 40
    H = END + 88
    W = max(right + 24, text_w(SEQ_LEGEND, 12) + 48)
    out = head(int(W), int(H), title, "Calls between systems in this flow, top to bottom, in the order of its calls table. Each "
               "numbered arrow is one call or one processing step (a loop); dashed: reads data; dotted with open head: what "
               "comes back. Click an arrow for its details.", mid)
    g = Geo(title)
    out.append('  <text class="leg" x="24" y="16">%s</text>' % escape(SEQ_LEGEND))
    g.text(24, 16, SEQ_LEGEND, 12)
    _seq_base(out, g, x_of, LW, TOP, END)
    for e in ev:
        if e["type"] == "fr_end":
            e["box"]["bottom"] = e["y"]
    for b in boxes:   # outermost first: a box is drawn over the one it sits in
        kind, _, label, target, _ = b["frame"]
        lo, hi, top, bottom = b["lo"], b["hi"], b["ev"]["y"], b["bottom"]
        out.append('  <rect class="%s" x="%g" y="%d" width="%g" height="%d"/>' % ("zone" if kind == "bg" else "frame", lo, top, hi - lo, bottom - top))
        g.edge([(lo, top), (hi, top), (hi, bottom), (lo, bottom), (lo, top)], (), "frame")
        for y in b["seps"]:
            out.append('  <line class="sep" x1="%g" y1="%d" x2="%g" y2="%d"/>' % (lo, y, hi, y))
            g.edge([(lo, y), (hi, y)], (), "frame")
    for a in acts:
        y1 = ev[a["start"]]["y"]
        y2 = ev[a["end"]]["y"] if a["end"] < len(ev) else END - 16
        out.append('  <rect class="act" x="%g" y="%d" width="10" height="%d"/>' % (x_of[a["callee"]] - 5 + 6 * a["depth"], y1, max(8, y2 - y1)))

    def masked(x, y, text, px, cls):
        """A text that may cross lifelines: the paper behind it hides them."""
        out.append('    <rect class="mask" x="%g" y="%g" width="%g" height="%g"/>' % (x - 2, y - px, text_w(text, px) + 4, px + 4))
        out.append('    <text class="%s" x="%g" y="%g">%s</text>' % (cls, x, y, escape(text)))
        g.text(x, y, text, px, owner="frame", masked=True)

    for e in ev:
        if e["type"] in ("fr_start", "fr_sep"):
            kind, _, label, target, _ = e["frame"]
            if e["type"] == "fr_start" and kind == "alt":
                masked(e["box"]["lo"] + 8, e["y"] + 16, "alt", 13, "zt")
            link = kind == "flow" and target
            out.append("  <g%s><title>%s</title>" % (' class="goto" data-goto-seq=%s' % quoteattr(target) if link else "",
                                                     escape("Open the sequence of " + label if link else label or BG_TITLE)))
            for k, line in enumerate(e["lines"]):
                masked(e["x"], e["y"] + 16 + 15 * k, line, 12 if kind == "alt" else 13, "lbl" if kind == "alt" else "zt")
            out.append("  </g>")
        elif e["type"] == "note":
            masked(x_of[e["row"]["at"]] - LW / 2 + 24, e["y"], e["row"].get("note", NO_TABLE), 12, "sub")
        elif e["type"] == "ret":
            _table_return(out, g, e, x_of, LW, mid)
        elif e["type"] == "call":
            _table_call(out, g, e, x_of, LW, mid)
    if not rows:
        out.append('  <text class="sub" x="24" y="%d">The calls table of this flow has no row.</text>' % (TOP + 40))
    out.append("</svg>")
    return "\n".join(out) + "\n", g.problems()


def _table_return(out, g, e, x_of, LW, mid):
    """What comes back: one dotted line from the system that answers, with a head at every caller."""
    r, t, y = e["row"], e["call"]["t"], e["y"]
    x1 = x_of[t["to"]]
    callers = list(dict.fromkeys(e.get("callers") or [t["from"]]))
    tp = e["call"]["tp"]
    key = "a%d" % id(e)
    text = answer_text(r) if r["kind"] == "answer" else ret_label(e)
    out.append('  <g class="arrow ret" data-tp="%s" data-step=%s data-call="%d">' % (tp, quoteattr(r["el"]), e["i"]))
    out.append("    <title>%s</title>" % escape("return of %s %s → %s%s" % (tp, t["to"], ", ".join(callers), ": " + text if text else "")))
    for side in (-1, 1):
        xs = sorted((x_of[c] for c in callers if (x_of[c] - x1) * side > 0), key=lambda x: abs(x - x1))
        if not xs:
            continue
        far = xs[-1]
        out.append('    <line class="hit" x1="%g" y1="%d" x2="%g" y2="%d"/>' % (x1, y, far, y))
        out.append('    <line class="edge r" x1="%g" y1="%d" x2="%g" y2="%d" marker-end="url(#%s-o)"/>' % (x1, y, far, y, mid))
        g.edge([(x1, y), (far, y)], (), key)
        for x in xs[:-1]:
            out.append('    <path class="aho" d="M%g %d L%g %d L%g %d"/>' % (x - 8 * side, y - 4, x, y, x - 8 * side, y + 4))
    for c in callers:
        out.append("    <g data-caller=%s/>" % quoteattr(c))
    first = min((x_of[c] for c in callers), key=lambda x: abs(x - x1))
    lx = x1 + (LW / 2 if first > x1 else -LW / 2)
    for k, line in enumerate(reversed(e["lines"])):
        out.append('    <text class="sub" x="%g" y="%d" text-anchor="middle">%s</text>' % (lx, y - 6 - 15 * k, escape(line)))
        g.text(lx, y - 6 - 15 * k, line, 12, "middle", owner=key)
    out.append("  </g>")


def _table_call(out, g, e, x_of, LW, mid):
    """One numbered call, or one processing step as a loop on its own lifeline."""
    r, y = e["row"], e["y"]
    t, tp, ct = r["t"], r["tp"], e["ct"]
    x1, x2 = x_of[t["from"]], x_of[t["to"]]
    key = "a%d" % id(e)
    cls, mk = ("edge d", mid + "-o") if r["reads"] else ("edge", mid)
    what = r["what"] or t["Business message"]
    name = "%s · %s" % (ct, tp) if ct and ct != tp else tp
    where = t["from"] if r["self"] else "%s %s → %s" % (name, t["from"], t["to"])
    out.append('  <g class="arrow" data-tp="%s" data-step=%s data-call="%d" tabindex="0">' % (tp, quoteattr(r["el"]), e["i"]))
    out.append("    <title>%s</title>" % escape("%d. %s: %s%s" % (e["n"], where, what, " [%s]" % r["when"] if r["when"] else "")))
    if x1 == x2:
        d = "M%g %d H%g Q%g %d %g %d V%d Q%g %d %g %d H%g" % (x1, y, x1 + 32, x1 + 40, y, x1 + 40, y + 8, y + 16,
                                                          x1 + 40, y + 24, x1 + 32, y + 24, x1 + 4)
        out.append('    <path class="hit" d="%s"/><path class="%s" d="%s" marker-end="url(#%s)"/>' % (d, cls, d, mk))
        g.edge([(x1, y), (x1 + 40, y), (x1 + 40, y + 24), (x1 + 4, y + 24)], (), key)
        texts = [(x1 + 52, y + 4 + 16 * k, "start", line, 13, "") for k, line in enumerate(e["lines"])]
        low = y + 4 + 16 * (len(e["lines"]) - 1)
        texts += [(x1 + 52, low + 15 * (k + 1), "start", line, 12, "sub") for k, line in enumerate(e["cond"])]
    else:
        out.append('    <line class="hit" x1="%g" y1="%d" x2="%g" y2="%d"/>' % (x1, y, x2, y))
        out.append('    <line class="%s" x1="%g" y1="%d" x2="%g" y2="%d" marker-end="url(#%s)"/>' % (cls, x1, y, x2, y, mk))
        g.edge([(x1, y), (x2, y)], (), key)
        lx = x1 + (LW / 2 if x2 > x1 else -LW / 2)   # the first gap after the caller, clear of the lifelines in between
        texts = [(lx, y - 8 - 18 * k, "middle", line, 13, "") for k, line in enumerate(reversed(e["lines"]))]
        texts += [(lx, y + 15 + 15 * k, "middle", line, 12, "sub") for k, line in enumerate(e["cond"])]
    bx = x1 - 14 if x2 >= x1 else x1 + 14
    out.append('    <circle class="badge" cx="%g" cy="%d" r="9"/><text class="num" x="%g" y="%d" text-anchor="middle">%d</text>' % (bx, y, bx, y + 4, e["n"]))
    for x, ty, anchor, line, px, c in texts:
        out.append('    <text%s x="%g" y="%d" text-anchor="%s">%s</text>' % (' class="%s"' % c if c else "", x, ty, anchor, escape(line)))
        g.text(x, ty, line, px, anchor, owner=key)
    out.append("  </g>")
