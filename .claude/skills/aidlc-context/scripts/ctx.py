"""Project-context store: check the contract, generate the views, compare the repos with PROD.

Usage:
  python ctx.py build <store-dir>       check, then (only if there is no error) write every view:
                                        views/*.dmn, views/*.svg, views/*.steps.md, views/id-registry.txt,
                                        llms.txt, index.html. Removes generated files that no source
                                        produces any more.
  python ctx.py check <store-dir>       check only, and also fail when a generated view on disk no longer
                                        matches its sources (a source edited without a rebuild, or a view
                                        edited by hand).
  build and check take `--repo <path>` too (one per repo): each code path the store cites as
                                        `<repo>/<path>` must then be a file of that checkout.
  python ctx.py layout <file.bpmn> [<file.bpmn> ...]
                                        write the diagram interchange (sizes, waypoints) of each BPMN from
                                        the lanes and the <ctx:layout col=… row=…/> hints; replaces the DI
                                        already in the file, keeps the rest byte for byte. build and check
                                        never rewrite the DI, so edits made with the modeler stay.
  python ctx.py fresh <store-dir> --repo <path> [--repo <path> ...]
                                        per repo: checkout vs the PROD ref of the Freshness table,
                                        CURRENT / STALE + diff stat, changed files by domain. Read-only.
  python ctx.py extract <store-dir> --schema <dump.sql> [--schema <dump.sql> ...] [--dry-run]
                                        write the data model and the routines of PostgreSQL schema dumps
                                        (`pg_dump --schema-only`, plain format) into reference/. The
                                        sections of other dumps stay; no code is read.
One path per flag: `--repo a --repo b`, not `--repo a b`.

Exit code: 0 = done / contract holds (warnings may be printed), 1 = contract broken (layout: a file has
problems and was left unchanged), 2 = usage error.
`fresh` always exits 0 when it could run. Python 3.9+, standard library only. The
HTML view loads bpmn-js / dmn-js from a CDN at pinned versions; nothing is fetched at build time.
"""
import argparse
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ inside the installed skill
sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpmnlayout  # noqa: E402
import checks  # noqa: E402
import extract  # noqa: E402
import repos  # noqa: E402
import store as storemod  # noqa: E402
import views  # noqa: E402


def report(R):
    for w in R.warnings:
        print("⚠", w)
    for i in R.info:
        print("ℹ", i)
    if R.errors:
        print("✗ %d contract error(s):" % len(R.errors))
        for e in R.errors:
            print("  -", e)


def params_summary(P):
    """Spec §3: build and check print the mismatches and what to ask SRE, for the owner to send."""
    if not P:
        return []
    counts = {}
    for m in P["mismatches"]:
        counts[m["id"]] = counts.get(m["id"], 0) + 1
    out = ["ℹ System parameters: %d mismatch(es)%s" % (len(P["mismatches"]), " (%s)" % ", ".join(
        "%s %d" % kv for kv in sorted(counts.items())) if counts else "")]
    if P["ask"]:
        out.append("ℹ Ask SRE (%d):" % len(P["ask"]))
        out += ["  - " + a for a in P["ask"]]
    return out


def load(root):
    """The store, or None after naming each source file that is not UTF-8."""
    try:
        return storemod.load_store(root)
    except UnicodeDecodeError:
        bad = []
        for f in storemod.source_files(root):
            try:
                f.read_bytes().decode("utf-8")
            except UnicodeDecodeError as e:
                bad.append("%s (byte %d)" % (f.relative_to(root).as_posix(), e.start))
        print("✗ not UTF-8: %s — save the file as UTF-8" % (", ".join(bad) or "a store file"))
        return None


def build_or_check(mode, root, repo_paths=()):
    st = load(root)
    if st is None:
        return 1
    R, A = checks.analyze(st, repo_paths)
    reg = root / "views" / "id-registry.txt"
    checks.check_registry(reg.read_text(encoding="utf-8") if reg.exists() else None, A, R)
    out = {}
    if not R.errors:
        try:
            out = views.generate(st, A, R)
        except Exception as e:  # a generator bug must not look like a passing store
            R.errors.append("view generation failed: %r" % e)
    if mode == "check" and not R.errors:
        for rel, text in sorted(out.items()):
            f = root / rel
            if not f.exists():
                R.errors.append("%s: missing — run `ctx.py build` (RV-05)" % rel)
            elif f.read_text(encoding="utf-8").replace("\r\n", "\n") != text:
                R.errors.append("%s: does not match the sources — run `ctx.py build`; never edit a generated view (RV-05)" % rel)
        vdir = root / "views"
        if vdir.is_dir():
            for f in sorted(vdir.iterdir()):
                if f.is_file() and "views/" + f.name not in out:
                    R.warnings.append("views/%s: no source produces this file any more (build removes it)" % f.name)
    report(R)
    if R.errors:
        return 1
    if mode == "build":
        (root / "views").mkdir(exist_ok=True)
        for f in sorted((root / "views").iterdir()):
            if f.is_file() and "views/" + f.name not in out:
                f.unlink()
                print("removed stale views/%s" % f.name)
        for rel, text in out.items():
            (root / rel).write_text(text, encoding="utf-8", newline="\n")
    for line in params_summary(A.get("params")):
        print(line)
    print("✓ %s: %d domain(s), %d BR, %d SR (%d cases), %d TP, %d warning(s)%s"
          % (mode, len(st["domains"]), len(A["brs"]), len(A["srs"]), len(A["cases"]), len(A["tps"]),
             len(R.warnings), "; wrote %d files" % len(out) if mode == "build" else "; views up to date"))
    return 0


def run_layout(files):
    rc = 0
    for f in files:
        p = Path(f)
        if not p.is_file():
            print("✗ not a file: %s" % f)
            rc = 1
            continue
        try:
            text = p.read_bytes().decode("utf-8")
        except UnicodeDecodeError as e:
            print("✗ %s: not UTF-8 (%s), file not changed" % (f, e))
            rc = 1
            continue
        new, errors, warnings, summary = bpmnlayout.apply(text)
        for w in warnings:
            print("⚠ %s: %s" % (f, w))
        if errors:
            print("✗ %s: %d problem(s), file not changed:" % (f, len(errors)))
            for e in errors:
                print("  -", e)
            rc = 1
            continue
        p.write_bytes(new.encode("utf-8"))
        print("✓ %s: DI written (%s). Run `ctx.py build` next." % (f, summary))
    return rc


def run_extract(root, schemas, dry_run):
    ref = root / "reference"
    files, lines, stale = extract.generate(list(schemas), str(ref))
    print("# extract" + (" — dry run, nothing written" if dry_run else " — written to %s" % ref))
    print()
    for line in lines:
        print(line)
    for rel in stale:
        print("- %s %s: this run's dump no longer produces it" % ("would remove" if dry_run else "removed", rel))
    print("\n%d generated file(s), %d line(s)." % (len(files), sum(c.count("\n") for c in files.values())))
    if dry_run:
        return 0
    for rel in stale:
        (ref / rel).unlink()
    for rel, content in files.items():
        f = ref / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8", newline="\n")
    if files:
        print("Next: `ctx.py build` (the views and llms.txt list reference/).")
    return 0


def main(argv):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="ctx.py", usage=__doc__, add_help=True)
    p.add_argument("command", choices=["build", "check", "layout", "fresh", "extract"])
    p.add_argument("store", nargs="?")
    p.add_argument("more", nargs="*")
    p.add_argument("--repo", action="append", default=[])
    p.add_argument("--schema", action="append", default=[])
    p.add_argument("--dry-run", action="store_true")
    try:
        a = p.parse_args(argv[1:])
    except SystemExit:
        return 2
    if not a.store:
        print(__doc__)
        return 2
    if a.command == "layout":
        return run_layout([a.store] + a.more)
    if a.more:
        print("✗ unexpected argument(s): %s — one store, and one path per flag (`--repo a --repo b`)"
              % " ".join(a.more))
        return 2
    root = Path(a.store).resolve()
    if a.command in ("build", "check"):
        missing = [p for p in [str(root)] + a.repo if not os.path.isdir(p)]
        if missing:
            print("✗ not a directory: %s" % ", ".join(missing))
            return 2
        return build_or_check(a.command, root, a.repo)
    if a.command == "extract" and a.repo:
        print("✗ extract reads schema dumps only (--schema); what the code holds is read by hand (SKILL.md, Building)")
        return 2
    if not (a.schema if a.command == "extract" else a.repo):
        print(__doc__)
        return 2
    missing = [r for r in a.repo if not os.path.isdir(r)]
    if missing:
        print("✗ not a directory: %s" % ", ".join(missing))
        return 2
    missing = [r for r in a.schema if not os.path.isfile(r)]
    if missing:
        print("✗ not a file: %s" % ", ".join(missing))
        return 2
    if a.command == "fresh":
        if not root.is_dir():
            print("✗ not a directory: %s" % root)
            return 2
        st = load(root)
        if st is None:
            return 1
        repos.fresh(st, a.repo)
        return 0
    return run_extract(root, a.schema, a.dry_run)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
