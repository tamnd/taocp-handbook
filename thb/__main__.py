"""thb: build The TAOCP Handbook from content/ and the map of tamnd/taocp.

    python -m thb check    [--volume ID,...|all]
    python -m thb coverage [--volume ID,...|all] [--json]
    python -m thb number  [--volume ID,...] [--write]  (--write needs --volume)
    python -m thb build   [--volume ID,...|all] [--formats html,tex,pdf,epub] [--out build]

A volume is named by its label or its id: P0 or p0, 1 or 01. Each command takes --map PATH (default ../taocp, or
the environment variable THB_MAP) and --content PATH (default content/).
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import shutil
import sys

from .book import Book, out_name
from .paths import ROOT


def edition() -> dict:
    """The file EDITION: 'version 0.0.0', 'taocp <commit>' and 'taocp-lean <commit>'."""
    out = {"version": "0.0.0", "taocp": "", "taocp-lean": ""}
    p = os.path.join(ROOT, "EDITION")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            k, _, v = line.strip().partition(" ")
            if k:
                out[k] = v.strip()
    return out


def load(args) -> Book:
    book = Book(os.path.abspath(args.content), os.path.abspath(args.map), edition().get("taocp", ""))
    m = book.map
    where = f"at {m.pinned[:12]}" if m.pinned else "as checked out"
    print(f"map {m.root} {where}: {len(m.nodes)} nodes, {len(m.papers)} papers, "
          f"{'no records/lean.json' if m.records is None else f'{len(m.records)} Lean records'}; "
          f"{len(book.volumes)} volumes", file=sys.stderr)
    return book


def pick(book: Book, which: str):
    if which == "all":
        return list(book.volumes)
    out, missing = [], []
    for x in (t.strip() for t in which.split(",") if t.strip()):
        try:
            v = book.volume(x)
        except KeyError:
            missing.append(x)
            continue
        if v not in out:
            out.append(v)
    if missing:
        raise SystemExit(f"no volume {', '.join(missing)} in {book.content}")
    return out


def cmd_check(args):
    from .check import check
    book = load(args)
    faults, warns = check(pick(book, args.volume), book.map, os.path.dirname(book.content))
    for w in warns:
        print(f"warning: {w}")
    for f in faults:
        print(f)
    print(f"{len(faults)} faults, {len(warns)} warnings", file=sys.stderr)
    return 1 if faults else 0


def cmd_coverage(args):
    """For each companion volume: the nodes that the text explains and the nodes that it does not explain yet
    (spec 11.3, Coverage)."""
    from .check import coverage
    book = load(args)
    rows = coverage(pick(book, args.volume), book.map)
    if args.json:
        print(json.dumps(rows, indent=1))
        return 0
    for r in rows:
        line = (f"{r['volume']}: {r['explained']} explained, {r['not_explained']} not explained; "
                f"{r['sections']} sections written")
        if r["unchecked"]:
            line += f"; no nodes in the map yet for {len(r['unchecked'])}: {', '.join(r['unchecked'])}"
        if r["pending_refs"]:
            line += f"; {r['pending_refs']} Node lines name a book reference that the map does not have yet"
        print(line)
    if not rows:
        print("no companion volume")
    return 0


def cmd_number(args):
    from . import number
    book = load(args)
    if args.write and args.volume == "all":
        print("thb number --write needs --volume ID, for example --volume p5: it writes only that volume. "
              "Without --write it lists the files of all volumes.", file=sys.stderr)
        return 2
    number.run(pick(book, args.volume), args.write)
    return 0


def cmd_build(args):
    from . import epub, html, latex
    book = load(args)
    version = edition()["version"]
    date = args.date or datetime.date.today().isoformat()
    fmts = set(args.formats.split(","))
    os.makedirs(args.out, exist_ok=True)
    report = {}
    for v in pick(book, args.volume):
        md, st = book.markdown(v)
        d = os.path.join(args.out, v.dirname)
        os.makedirs(d, exist_ok=True)
        info = dict(st)
        if fmts & {"tex", "pdf"}:
            info.update(latex.build(book, v, md, d, version, date, pdf="pdf" in fmts))
        if "epub" in fmts:
            info.update(epub.build(book, v, md, d, version, date))
        if "html" in fmts:
            info.update(html.build(book, v, md, os.path.join(args.out, "html", v.dirname), version, date))
        name = out_name(v, version)
        for ext in ("pdf", "epub"):
            src = os.path.join(d, f"main.{ext}")
            if ext in fmts and os.path.exists(src):
                dst = os.path.join(args.out, f"{name}.{ext}")
                shutil.copy(src, dst)
                info[ext] = dst
        err = info.pop("error", None)
        report[v.label] = info
        print(f"volume {v.label} {v.title}: " + json.dumps({k: x for k, x in info.items() if k != "lean"}),
              file=sys.stderr)
        if err:
            print(err, file=sys.stderr)
    if "html" in fmts:
        html.index(book, os.path.join(args.out, "html"), version, date)
    json.dump(report, open(os.path.join(args.out, "report.json"), "w"), indent=1)
    bad = [n for n, i in report.items()
           if i.get("ok") is False or i.get("epub_ok") is False or i.get("html_ok") is False]
    return 1 if bad else 0


def main(argv=None):
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--map", default=argparse.SUPPRESS,
                        help="the checkout of tamnd/taocp (default ../taocp or $THB_MAP)")
    common.add_argument("--content", default=argparse.SUPPRESS, help="the content folder (default content/)")
    ap = argparse.ArgumentParser(prog="thb", parents=[common])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", parents=[common])
    c.add_argument("--volume", default="all")
    cv = sub.add_parser("coverage", parents=[common])
    cv.add_argument("--volume", default="all")
    cv.add_argument("--json", action="store_true")
    nb = sub.add_parser("number", parents=[common])
    nb.add_argument("--volume", default="all", help="the volumes to number (required with --write)")
    nb.add_argument("--write", action="store_true", help="change the files of the volumes of --volume")
    b = sub.add_parser("build", parents=[common])
    b.add_argument("--volume", default="all")
    b.add_argument("--formats", default="html,pdf,epub")
    b.add_argument("--out", default=os.path.join(ROOT, "build"))
    b.add_argument("--date", default="")
    args = ap.parse_args(argv)
    if not hasattr(args, "map"):
        args.map = os.environ.get("THB_MAP") or os.path.join(ROOT, "..", "taocp")
    if not hasattr(args, "content"):
        args.content = os.path.join(ROOT, "content")
    return {"check": cmd_check, "coverage": cmd_coverage, "build": cmd_build, "number": cmd_number}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main() or 0)
