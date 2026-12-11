#!/usr/bin/env python3
"""UI/UX Super Orchestrator 2.2.0. Output is diagnostic evidence."""
import argparse
import json
import re
import sys
from pathlib import Path

from contracts import validate
from source_checks import MARKUP, collect, compare, finding, load, static

DEFAULT_VIEWS = "320x568,360x640,379x800,380x800,381x800,390x844,768x900,1280x800"


def parse_views(value):
    out = []
    for pair in value.split(","):
        if not re.fullmatch(r"\d{3,4}x\d{3,4}", pair):
            raise ValueError("Use comma-separated WIDTHxHEIGHT pairs")
        v = tuple(map(int, pair.split("x")))
        if min(v) < 240 or max(v) > 4096 or v in out or len(out) >= 16:
            raise ValueError("Use 1 to 16 distinct viewports in 240..4096")
        out.append(v)
    return out


def audit(args):
    views = parse_views(args.viewports)
    root = args.target
    if args.fragment and not args.browser:
        raise ValueError("--fragment requires --browser")
    reference = None
    spec = None
    if args.kept:
        if not args.kept.is_file() or args.kept.is_symlink():
            raise ValueError("Provide a regular contract file")
        spec = json.loads(load(args.kept))
        validate(spec)
    results = dict(version="2.2.0", coverage="none", scannedFiles=0, htmlFiles=[], findings=[],
                   browser=None, unverifiedChecks=[], keptReport=None,
                   requestedViewports=views, limitations=[
                       "Source patterns and geometry are leads. Review the actual task.",
                       "No automated approval of accessibility, aesthetics, server state or usability.",
                       "Browser mode serves inline HTML only. Keyboard height and real devices require review."
                   ])
    gaps = results["unverifiedChecks"]
    if spec:
        results["keptReport"] = {"passed": False, "failures": [], "checks": []}
    files, total = [], 0
    for path in collect(root):
        name = path.name if root.is_file() else path.relative_to(root).as_posix()
        try:
            text = load(path)
            total += len(text.encode("utf-8"))
            if total > 32 * 1024 * 1024:
                gaps.append("Source budget exceeded. Narrow the scope")
                break
            rows, parts = static(text, path.suffix.lower(), name)
        except (ValueError, OSError, RecursionError):
            gaps.append(name + ": unreadable, malformed, too large or incompatible encoding")
            continue
        results["findings"].extend(rows)
        results["scannedFiles"] += 1
        if path.suffix.lower() in MARKUP:
            files.append((name, text))
            results["htmlFiles"].append(name)
        if args.compare:
            if not root.is_file() or not files or args.compare.suffix.lower() not in MARKUP:
                raise ValueError("--compare expects two HTML files")
            if args.compare.is_symlink() or not args.compare.is_file():
                raise ValueError("Provide a real comparison file")
            reference = load(args.compare)
            ref = static(reference, args.compare.suffix.lower(), "prior")[1]
            result = compare(parts, ref)
            results["comparison"] = result
            if result["sameSemanticSequence"]:
                results["findings"].append(finding("REPEATED_STRUCTURE", result["note"], name, "P2"))
            elif result["sameSemanticSequence"] is None and not args.browser:
                gaps.append("Too few semantic elements for structural comparison")
    if results["scannedFiles"]:
        results["coverage"] = "static_only"
    else:
        gaps.append("No supported source files scanned")
    if args.browser and files:
        try:
            from runtime import run
            run(files, views, spec, results, args.fragment.lstrip("#"), reference)
        except ImportError:
            gaps.append("Playwright is unavailable. Install the optional browser requirements")
        except Exception as exc:
            gaps.append("Chromium unavailable or incomplete. Check Playwright or UX_CHROMIUM (" + type(exc).__name__ + ")")
        if results["browser"] and results["browser"]["pages"]:
            results["coverage"] = "combined" if not gaps else "partial"
    elif args.browser:
        gaps.append("No self-contained HTML to render")
    elif spec:
        gaps.append("--kept requires --browser")
    if spec:
        report = results["keptReport"]
        report["failureCount"] = len(report["failures"])
        report["passed"] = bool(report["checks"]) and not report["failures"] and not gaps
    results["summary"] = {p: sum(x["severity"] == p for x in results["findings"]) for p in ("P0", "P1", "P2")}
    results["runtimeStatus"] = ("UNVERIFIED" if results["coverage"] in ("none", "static_only")
                                else "PARTIAL" if gaps else "SAMPLED")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--browser", action="store_true", help="Execute trusted standalone HTML in Chromium")
    parser.add_argument("--kept", type=Path, help="Reviewed JSON task contract")
    parser.add_argument("--fragment", default="", help="Initial browser URL hash, e.g. dest=entry")
    parser.add_argument("--compare", type=Path, help="Prior HTML for a static composition check")
    parser.add_argument("--viewports", default=DEFAULT_VIEWS, help="Comma-separated WIDTHxHEIGHT pairs")
    parser.add_argument("--strict", action="store_true", help="Fail on P0/P1 leads or incomplete requested checks")
    parser.add_argument("--json", action="store_true", help="JSON is always emitted")
    args = parser.parse_args()
    try:
        result = audit(args)
    except (TypeError, ValueError, OSError, OverflowError, RecursionError) as exc:
        print(json.dumps({"error": str(exc), "coverage": "none", "runtimeStatus": "UNVERIFIED"}))
        return 2
    print(json.dumps(result, ensure_ascii=True, indent=2))
    if args.strict:
        if result["unverifiedChecks"]:
            return 2
        if result["summary"]["P0"] or result["summary"]["P1"]:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
