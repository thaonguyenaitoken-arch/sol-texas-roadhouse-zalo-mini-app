"""bpmn.py: draw and check the BPMN files of a to-be process (skill `aidlc-next`, references/process.md).

Usage:
  python bpmn.py layout <file.bpmn> [<file.bpmn> ...] [--force]
                                        write the diagram interchange (sizes, waypoints) of each file from
                                        its lanes and <ctx:layout col=... row=.../> hints, keeping the rest
                                        byte for byte; sets exporter="aidlc-next". A file that already has
                                        a picture, or that another tool saved (another `exporter`), is
                                        refused: positions placed by hand would be lost. --force draws all
                                        of it again; pass it without asking only for a picture nobody has
                                        placed by hand (references/process.md, After a hand edit).
  python bpmn.py check <file.bpmn> [<file.bpmn> ...] [--store <dir>]
                                        check every file, then the files together as one run (L0 steps
                                        against L1 flows, data stores between flows, ids per domain).
                                        --store <dir> is the project-context store (`project-hub/project-context/`):
                                        store ids in the documentation (each cited with its store name,
                                        compared with views/id-registry.txt), person rows of its System
                                        landscape table, and the systems its lanes must be named after;
                                        an L1 `domain` must be a domain of the store. Without --store, a
                                        store in a folder above a file is named in a warning.

Give `check` all the files of the run in one call. One bad file (not UTF-8, not XML, not a file) is
reported and the others are still handled. A file of the store itself (`<store>/diagrams/<code>/*.bpmn`,
`<store>/diagrams/overview.bpmn`) has no <ctx:flow> marker: with --store it is read as the L1 of domain
<CODE> and as the L0; a marker, when there is one, wins.

Exit code: 0 = no errors (warnings may be printed), 1 = an error, or a file that could not be handled
(layout: that file was left unchanged), 2 = usage error. Python 3.9+, standard library only.

`layout` follows `run_layout` of the store skill `aidlc-context` (scripts/ctx.py), without its store.
"""
import argparse
import os
import sys

sys.dont_write_bytecode = True  # no __pycache__ beside the installed skill

import xml.etree.ElementTree as ET
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpmnlayout  # noqa: E402
import bpmnlib  # noqa: E402
import flows  # noqa: E402
import storeinfo  # noqa: E402


def read_text(path, encoding):
    """The file's text, or raises OSError / UnicodeDecodeError for the caller to report."""
    return path.read_bytes().decode(encoding)


def run_layout(files, force):
    rc = 0
    for f in files:
        p = Path(f)
        if not p.is_file():
            print("✗ not a file: %s" % f)
            rc = 1
            continue
        try:
            text = read_text(p, "utf-8")
        except UnicodeDecodeError as e:
            print("✗ %s: not UTF-8 (%s), file not changed" % (f, e))
            rc = 1
            continue
        except OSError as e:
            print("✗ %s: cannot read (%s), file not changed" % (f, e))
            rc = 1
            continue
        try:
            new, errors, warnings, summary = bpmnlayout.apply(text, force=force)
        except (ValueError, TypeError, AttributeError, KeyError) as e:
            print("✗ %s: cannot be read as BPMN (%s: %s), file not changed" % (f, type(e).__name__, e))
            rc = 1
            continue
        for w in warnings:
            print("⚠ %s: %s" % (f, w))
        if errors:
            print("✗ %s: %d problem(s), file not changed:" % (f, len(errors)))
            for e in errors:
                print("  -", e)
            rc = 1
            continue
        try:
            p.write_bytes(new.encode("utf-8"))
        except OSError as e:
            print("✗ %s: cannot write (%s), file not changed" % (f, e))
            rc = 1
            continue
        print("✓ %s: DI written (%s)" % (f, summary))
    return rc


def store_role(p, store):
    """(level, domain) of a store file that has no marker: diagrams/overview.bpmn is the L0,
    diagrams/<code>/<x>.bpmn the L1 of domain CODE; (None, None) for any other path."""
    diagrams = Path(store.root).resolve() / "diagrams"
    q = p.resolve()
    if os.path.normcase(str(q)) == os.path.normcase(str(diagrams / "overview.bpmn")):
        return "L0", None
    if os.path.normcase(str(q.parent.parent)) == os.path.normcase(str(diagrams)):
        return "L1", q.parent.name.upper()
    return None, None


def load_file(f, R, store):
    """Parse and check one file (bpmnlib.check) -> FlowFile, or None when it cannot be read (the reason
    is an error in R). Warnings and errors go to R with the file's path in front."""
    p = Path(f)
    if not p.is_file():
        R.errors.append("not a file: %s" % f)
        return None
    try:
        text = read_text(p, "utf-8-sig")
    except UnicodeDecodeError as e:
        R.errors.append("%s: not UTF-8 (%s)" % (f, e))
        return None
    except OSError as e:
        R.errors.append("%s: cannot read (%s)" % (f, e))
        return None
    try:
        root = bpmnlib.parse(text)
    except ET.ParseError as e:
        R.errors.append("%s: not well-formed XML (%s)" % (f, e))
        return None
    level, domain = bpmnlib.flow_marker(root)
    role = store_role(p, store) if store else (None, None)
    if store and not bpmnlib.has_flow_marker(root):
        level, domain = role
        level = level or "L1"
    try:
        # cited store names are compared in a change's files only; the store's own files cite bare ids
        M = bpmnlib.check(str(f), root, R.errors, R.warnings, store.known if store else None,
                          people=store.people if store else frozenset(), l0=level == "L0",
                          names=store.names if store and role[0] is None else None)
    except (ValueError, TypeError, AttributeError, KeyError) as e:
        R.errors.append("%s: cannot be read as BPMN (%s: %s)" % (f, type(e).__name__, e))
        return None
    return flows.FlowFile(str(f), root, M, level, domain, store_l0=role[0] == "L0" and level == "L0")


def stores_above(files):
    """The project-context stores (`project-hub/project-context/` holding `llms.txt`) in a folder above any of
    the files, in the order found."""
    out = []
    for f in files:
        for d in Path(f).resolve().parents:
            s = d / "project-hub" / "project-context"
            if (s / "llms.txt").is_file() and s not in out:
                out.append(s)
    return out


def run_check(files, store_dir):
    R = flows.Report()
    store = None
    if store_dir is not None:
        try:
            store = storeinfo.load(store_dir)
        except (ValueError, OSError) as e:
            print("✗ --store %s: %s" % (store_dir, e))
            return 1
    else:
        for s in stores_above(files):
            R.warnings.append("a project-context store exists at %s: run check again with --store %s; without it the "
                              "store ids, people and system names are not checked" % (s, s))
    loaded = [load_file(f, R, store) for f in files]
    flows.check_run([x for x in loaded if x is not None], R, store=store, run_paths=files)
    for w in R.warnings:
        print("⚠", w)
    for e in R.errors:
        print("✗", e)
    n = len(files)
    word = "file" if n == 1 else "files"
    if R.errors:
        print("✗ %d error(s), %d warning(s) in %d %s" % (len(R.errors), len(R.warnings), n, word))
        return 1
    print("✓ %d %s checked, no errors, %d warning(s)" % (n, word, len(R.warnings)))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="bpmn.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True, metavar="{layout,check}")
    parsers = {}
    lay = parsers["layout"] = sub.add_parser("layout", help="write the DI of each file from its <ctx:layout> hints")
    lay.add_argument("files", nargs="+", metavar="file")
    lay.add_argument("--force", action="store_true",
                     help="draw again a file that already has a picture (every position placed by hand is lost)")
    chk = parsers["check"] = sub.add_parser("check", help="check each file and the run as a whole")
    chk.add_argument("files", nargs="+", metavar="file")
    chk.add_argument("--store", metavar="dir", help="the project-context store, project-hub/project-context/")
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in parsers:
        # options may stand between the files: `check a.bpmn --store X b.bpmn`
        args = parsers[argv[0]].parse_intermixed_args(argv[1:])
        args.cmd = argv[0]
    else:
        args = ap.parse_args(argv)
    if args.cmd == "layout":
        return run_layout(args.files, args.force)
    return run_check(args.files, args.store)


if __name__ == "__main__":
    sys.exit(main())
