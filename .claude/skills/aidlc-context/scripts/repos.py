"""Freshness of a store against the code repos: `fresh` answers "is the store still true to PROD?" from the Freshness
table of index.md and git, and names the domains that cite each changed file. Nothing here writes, and nothing reads the code."""
import os
import re
import subprocess

from store import resolve

DIFF_LINES = 40
SPAN_RE = re.compile(r"`([^`\s]+)`")
LINE_RE = re.compile(r"(?:#L|:L?)\d.*$")   # `x.go:12`, `x.go#L12`


def git(args, cwd):
    """Run git; stdout on success, None on any failure. None = 'no data', never a guess."""
    try:
        p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True)
    except (OSError, ValueError):
        return None
    if p.returncode != 0:
        return None
    return p.stdout.decode("utf-8", "replace")


def repo_head(path):
    """HEAD sha, but only for the ROOT of a checkout: a path inside a bigger repo would report
    the parent's commit."""
    head = git(["rev-parse", "HEAD"], path)
    top = git(["rev-parse", "--show-toplevel"], path)
    if head is None or top is None or \
            os.path.normcase(os.path.abspath(top.strip())) != os.path.normcase(os.path.abspath(path)):
        return None
    return head.strip()


def checkout_ref(path):
    """Branch, or tag, or 'detached' — what is checked out, to compare with the PROD ref."""
    branch = git(["symbolic-ref", "--short", "-q", "HEAD"], path)
    if branch and branch.strip():
        return branch.strip()
    tag = git(["describe", "--tags", "--exact-match"], path)
    if tag and tag.strip():
        return tag.strip()
    return "detached"


def repo_name(path):
    return os.path.basename(os.path.abspath(path).rstrip("/\\"))


def bare(cell):
    return (cell or "").strip().strip("`").strip()


# ---------------------------------------------------------------- fresh


def cites(store):
    """({code path as written: domains}, {calls file: its code paths}). A domain cites what its page, the Contracts its
    touchpoints use, the calls tables of its flows and the screens it uses name in backticks."""
    out, calls, users, flow_of = {}, {}, {}, {}

    def add(text, codes):
        spans = {LINE_RE.sub("", s) for s in SPAN_RE.findall(text)}
        spans = {s for s in spans if "/" in s and "://" not in s and re.search(r"\.\w+$", s)}   # a file, not a folder or a route
        for s in spans:
            out.setdefault(s, set()).update(codes)
        return spans
    for d in store["domains"]:
        add(d["text"], [d["code"]])
        for t in d["tps"]:
            users.setdefault(t["Contract"].strip(), set()).add(d["code"])
        for ref in d["bpmn_refs"]:
            flow_of[resolve(d["path"], ref)] = d["code"]
    for c in (store.get("contracts") or {"contracts": []})["contracts"]:
        add(c["source"], users.get(c["id"], ()))
    for rel, c in (store.get("calls") or {}).items():
        calls[c["path"]] = add(" ".join([c["trace"]] + [r["source"] for r in c["rows"]]), [flow_of[rel]] if rel in flow_of else ())
    for sc in (store.get("wireframes") or {"screens": []})["screens"]:
        used = re.findall(r"(?:^|[·,])\s*([A-Z][A-Z0-9]*)\b", sc["meta"].get("Used in", (0, ""))[1])
        add(" ".join([sc["meta"].get("Code", (0, ""))[1]] + [r["Source"] for r in sc["rows"]]), used)
    return out, calls


def names(span, repo, others, f):
    """Does the code path `span` name file f of `repo`? `<repo>/<path>`, or a path alone; it may start at a lower folder,
    and `…` stands for any folders. others: the other repos the store knows, whose paths are not this repo's."""
    first, _, rest = span.partition("/")
    if first in others:
        return False
    path = rest if first == repo else span
    rx = ".*".join(re.escape(x) for x in re.split(r"…|\.\.\.", path))
    return bool(re.fullmatch(("(?:.*/)?" if "/" in path else "") + rx, f))


def few(files, n=8):
    return ", ".join("`%s`" % f for f in files[:n]) + (" …" if len(files) > n else "")


def print_uncited(files, path, sha, n=DIFF_LINES):
    """The changed files nobody cites: each by name when there are few; otherwise their folders with a count, most first,
    so a release that touched build output or a cache does not bury the files that matter."""
    if len(files) <= n:
        for f in files:
            print("- `%s`" % f)
        return
    folders = {}
    for f in files:
        folders.setdefault(os.path.dirname(f) or ".", []).append(f)
    ranked = sorted(folders.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    for d, fs in ranked[:n]:
        print("- `%s/` %d: %s" % (d, len(fs), few([os.path.basename(f) for f in fs], 3)))
    if len(ranked) > n:
        print("- … %d more folder(s) with %d file(s)" % (len(ranked) - n, sum(len(fs) for _, fs in ranked[n:])))
    print("\nEvery changed file: git -C \"%s\" diff --no-renames --name-only %s HEAD" % (path, sha[:7]))


def fresh(store, repo_paths):
    """Print the freshness verdict per repo. Read-only; returns the number of repos not CURRENT."""
    idx = store["index"]
    rows = {bare(r.get("Repo")): r for r in (idx["freshness"] if idx else [])}
    cited, calls = cites(store)
    given = {repo_name(p): os.path.abspath(p) for p in repo_paths}
    not_current = 0
    print("# Freshness against PROD")
    if not rows:
        print("\n⚠ index.md has no Freshness table: the store cannot say which commit it describes (REQ-08).")
    for name, path in sorted(given.items()):
        print("\n## %s" % name)
        head = repo_head(path)
        if head is None:
            print("- ⚠ cannot verify: `%s` is not the root folder of a git checkout." % path)
            not_current += 1
            continue
        ref = checkout_ref(path)
        row = rows.get(name)
        if row is None:
            print("- NEW: checkout %s @ %s is not in the Freshness table. Add it after the Tech Lead approves the scope (RF-05)." % (ref, head[:7]))
            not_current += 1
            continue
        prod_ref, sha = bare(row.get("PROD ref")), bare(row.get("Commit"))
        if prod_ref and prod_ref != ref:
            print("- ⚠ checkout is `%s`, but the Freshness table says PROD runs `%s`: check out what runs on PROD before you read the code (RF-01)." % (ref, prod_ref))
        if not re.fullmatch(r"[0-9a-fA-F]{7,40}", sha) or git(["cat-file", "-e", sha + "^{commit}"], path) is None:
            print("- ⚠ cannot verify: commit `%s` from the Freshness table is not in this checkout (history rewritten, shallow clone, other repo?). Re-read the domains of this repo in full and say so in the report." % sha)
            not_current += 1
            continue
        if head.startswith(sha.lower()) or sha.lower().startswith(head):
            print("- CURRENT: HEAD is still %s (checkout %s)." % (sha[:7], ref))
            continue
        not_current += 1
        print("- STALE: the store describes %s, HEAD is %s (checkout %s)." % (sha[:7], head[:7], ref))
        stat = (git(["diff", "--stat", sha, "HEAD"], path) or "").rstrip().splitlines()
        if stat:
            print("\n```text")
            for ln in stat[:DIFF_LINES]:
                print(ln)
            if len(stat) > DIFF_LINES:
                print("… %d more lines: git diff --stat %s HEAD" % (len(stat) - DIFF_LINES, sha[:7]))
            print("```")
        # --no-renames: a moved file shows under its old name too, the one the store cites
        changed = [f for f in (git(["-c", "core.quotePath=false", "diff", "--no-renames", "--name-only", sha, "HEAD"], path) or "").splitlines() if f.strip()]
        others = (set(rows) | set(given)) - {name}
        mapped, uncited, again = {}, [], {}
        for f in changed:
            hits = [s for s in cited if names(s, name, others, f)]
            for c in sorted({c for s in hits for c in cited[s]}):
                mapped.setdefault(c, []).append(f)
            if not hits:
                uncited.append(f)
            for p, spans in calls.items():
                if spans & set(hits):
                    again.setdefault(p, []).append(f)
        print("\nChanged files by the domains that cite them:\n\n| Domain | Changed files |\n|---|---|")
        for c, fs in sorted(mapped.items()):
            print("| %s | %d: %s |" % (c, len(fs), few(fs)))
        if uncited:
            print("\n⚠ %d changed file(s) no page, Contract, calls table or screen cites. Read what each is for, then decide which domain "
                  "it belongs to (or that none does) and put that in the plan for the Tech Lead:\n" % len(uncited))
            print_uncited(uncited, path, sha)
        if again:
            print("\nCalls tables to read again (they cite a changed file):\n")
            for p, fs in sorted(again.items()):
                print("- %s (%s)" % (p, few(fs)))
    for name in sorted(set(rows) - set(given)):
        print("\n## %s\n- ⚠ cannot verify: in the Freshness table, but no checkout path was given (--repo)." % name)
        not_current += 1
    return not_current
