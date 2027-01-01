"""Minimal Markdown -> HTML for the prose parts of a page (stdlib only, deterministic).

Covers what store pages use: headings, paragraphs, lists (nested by indent), tables, block quotes,
fenced code, inline code, bold, italic, links, SVG images. Every known id (rule, case, TP,
decision card, open question, issue) becomes a chip the view can open in the side panel.
"""
import html
import re

from store import REF_RE, LOCAL_RE, cells, is_sep, resolve

LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
LIST_RE = re.compile(r"^(\s*)([-*+]|\d+\.)\s+(.*)$")


def slug(text):
    t = re.sub(r"[*`_]", "", text).lower().strip()
    t = "".join(ch for ch in t if ch.isalnum() or ch.isspace() or ch == "-")
    return re.sub(r"\s+", "-", t)


class Ctx:
    def __init__(self, page, domain, known, local, svgs):
        self.page = page          # store-relative path of the page, e.g. domains/DW.md
        self.domain = domain      # domain code or "" for index-level pages
        self.known = known        # set of global ids (rules, cases, TPs)
        self.local = local        # set of ids local to this page (QĐ-n, OPEN-n) or ISS-n
        self.svgs = svgs          # store-relative path -> svg text


def chip(i, ctx, label=None):
    return '<a class="ref" data-ref="%s" data-domain="%s">%s</a>' % (i, ctx.domain, html.escape(label or i))


def chips(text, ctx):
    def g(m):
        return chip(m.group(0), ctx) if m.group(0) in ctx.known else m.group(0)

    def l(m):
        return chip(m.group(0), ctx) if m.group(0) in ctx.local else m.group(0)
    return LOCAL_RE.sub(l, REF_RE.sub(g, text))


def inline(text, ctx):
    out = []
    for k, seg in enumerate(re.split(r"(`[^`]*`)", text)):
        if k % 2:
            out.append("<code>%s</code>" % html.escape(seg[1:-1]))
            continue
        holders = []

        def link(m):
            bang, label, target = m.groups()
            holders.append(render_link(bang, label, target, ctx))
            return "\x00%d\x00" % (len(holders) - 1)
        s = LINK_RE.sub(link, seg)
        s = html.escape(s, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        s = chips(s, ctx)
        s = re.sub(r"\x00(\d+)\x00", lambda m: holders[int(m.group(1))], s)
        out.append(s)
    return "".join(out)


def render_link(bang, label, target, ctx):
    if bang:
        rel = resolve(ctx.page, target)
        if rel in ctx.svgs:
            return '<figure class="dgm">%s</figure>' % ctx.svgs[rel]
        return "<em>[%s]</em>" % html.escape(label)
    lab = inline(label, ctx) if not REF_RE.fullmatch(label) else html.escape(label)
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(target), lab)
    file, _, frag = target.partition("#")
    if file and file.endswith(".md"):
        rel = resolve(ctx.page, file)
        m = re.match(r"^domains/([A-Za-z0-9_-]+)\.md$", rel)
        goto = m.group(1) if m else ("L0" if rel == "index.md" else rel)
        return '<a class="ref" data-goto="%s" data-ref="%s" data-domain="%s">%s</a>' % (
            html.escape(goto), html.escape(frag), html.escape(goto), lab)
    if not file and frag:
        if frag in ctx.known or frag in ctx.local:
            return '<a class="ref" data-ref="%s" data-domain="%s">%s</a>' % (html.escape(frag), ctx.domain, lab)
        return '<a class="ref" data-anchor="%s">%s</a>' % (html.escape(frag), lab)
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(resolve(ctx.page, target)), lab)


def table(rows, ctx):
    header, body = rows[0], rows[2:] if len(rows) > 1 and is_sep(rows[1]) else rows[1:]
    out = ['<div class="tw"><table class="t"><thead><tr>']
    out += ["<th>%s</th>" % inline(c, ctx) for c in cells(header)]
    out.append("</tr></thead><tbody>")
    for r in body:
        cs = cells(r)
        rid = cs[0] if cs else ""
        attr = ' data-row="%s"' % html.escape(rid) if (REF_RE.fullmatch(rid) or LOCAL_RE.search(rid)) else ""
        out.append("<tr%s>" % attr + "".join("<td>%s</td>" % inline(c, ctx) for c in cs) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def list_block(items, ctx):
    """items: [(indent, ordered, text)] -> nested <ul>/<ol>."""
    out, stack = [], []
    for indent, ordered, text in items:
        while stack and indent < stack[-1][0]:
            out.append("</li></%s>" % stack.pop()[1])
        if not stack or indent > stack[-1][0]:
            tag = "ol" if ordered else "ul"
            stack.append((indent, tag))
            out.append("<%s><li>" % tag)
        else:
            out.append("</li><li>")
        out.append(inline(text, ctx))
    while stack:
        out.append("</li></%s>" % stack.pop()[1])
    return "".join(out)


def render(md, ctx, skip_title=True):
    lines = md.splitlines()
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s or s.startswith("<!--"):
            i += 1
            continue
        m = re.match(r"^\s*```\s*([A-Za-z0-9_-]*)", line)
        if m:
            lang, j = m.group(1).lower(), i + 1
            while j < n and not re.match(r"^\s*```", lines[j]):
                j += 1
            body = "\n".join(lines[i + 1:j])
            if lang == "bpmn" and not ctx.domain:
                out.append('<div class="l0bpmn"></div>')   # the view mounts the L0 process here
            elif lang == "bpmn":
                out.append('<p class="muted">Process diagram: open the <a class="ref" data-tab="process">Process</a> tab.</p>')
            else:
                out.append("<pre><code>%s</code></pre>" % html.escape(body))
            i = j + 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m:
            lv = len(m.group(1))
            if not (skip_title and lv == 1):
                out.append('<h%d id="%s">%s</h%d>' % (lv, slug(m.group(2)), inline(m.group(2), ctx), lv))
            i += 1
            continue
        if s.startswith("|"):
            j = i
            while j < n and lines[j].strip().startswith("|"):
                j += 1
            out.append(table(lines[i:j], ctx))
            i = j
            continue
        if s.startswith(">"):
            j = i
            while j < n and lines[j].strip().startswith(">"):
                j += 1
            inner = "\n".join(re.sub(r"^\s*>\s?", "", x) for x in lines[i:j])
            out.append("<blockquote>%s</blockquote>" % render(inner, ctx, skip_title=False))
            i = j
            continue
        if LIST_RE.match(line):
            items, j = [], i
            while j < n:
                lm = LIST_RE.match(lines[j])
                if lm:
                    items.append((len(lm.group(1)), lm.group(2)[0].isdigit(), lm.group(3)))
                elif lines[j].strip() and lines[j].startswith((" ", "\t")) and items:
                    ind, od, t = items[-1]
                    items[-1] = (ind, od, t + " " + lines[j].strip())
                else:
                    break
                j += 1
            out.append(list_block(items, ctx))
            i = j
            continue
        j = i
        para = []
        while j < n and lines[j].strip() and not re.match(r"^\s*(```|#{1,6}\s|\||>)", lines[j]) and not LIST_RE.match(lines[j]):
            para.append(lines[j].strip())
            j += 1
        out.append("<p>%s</p>" % inline(" ".join(para), ctx))
        i = j
    return "\n".join(out)
