"""Create or check the completeness of a human-authored evidence record."""
import argparse
from copy import deepcopy
import json
import sys
from pathlib import Path

from styles import validate_brief

CATALOG = Path(__file__).resolve().parents[1] / "assets" / "checks.json"
STATES = {"PASS", "BLOCKED", "N/A", "UNVERIFIED"}
VERSION = "2.2.0"
STYLE_EVIDENCE = ("layoutAndFirstView", "polarityAndTokens", "typographyAndScript", "surfacesAndMotion")


def new_record(style_brief=None):
    items = json.loads(CATALOG.read_text(encoding="utf-8"))
    record = {"version": VERSION, "subject": "", "rows": [
        {"id": i["id"], "status": "UNVERIFIED", "evidence": ""} for i in items
    ], "character": {"status": "UNVERIFIED", "evidence": ""}}
    if style_brief is not None:
        validate_brief(style_brief)
        record["styleDirection"] = deepcopy(style_brief)
        record["character"]["styleAlignment"] = {
            "family": style_brief["primaryFamily"],
            **dict.fromkeys(STYLE_EVIDENCE, ""),
            "guardrails": [{"rule": rule, "evidence": ""} for rule in style_brief["guardrails"]],
        }
    return record


def filled(value):
    return isinstance(value, str) and value.strip().lower() not in {
        "", "-", "todo", "tbd", "n/a", "pass", "ok", "done", "unverified", "blocked"
    }


def check_alignment(record, style_brief):
    brief = record.get("styleDirection")
    alignment = record["character"].get("styleAlignment")
    if style_brief is not None:
        validate_brief(style_brief)
        if brief != style_brief:
            return ["Character review does not match the supplied style brief"]
    if "styleDirection" not in record:
        return [] if alignment is None else ["Style evidence requires a style brief"]
    validate_brief(brief)
    expected = {"family", "guardrails", *STYLE_EVIDENCE}
    if not isinstance(alignment, dict) or alignment.keys() != expected:
        return ["Complete the character style alignment"]
    errors = []
    if alignment["family"] != brief["primaryFamily"]:
        errors.append("Character review names a different style family")
    for field in STYLE_EVIDENCE:
        if not filled(alignment[field]):
            errors.append("Missing style evidence for " + field)
    guards = alignment["guardrails"]
    if (not isinstance(guards, list) or any(not isinstance(guard, dict) for guard in guards)
            or [guard.get("rule") for guard in guards] != brief["guardrails"]):
        errors.append("Character review must cover the three guardrails from the brief")
    else:
        for i, guard in enumerate(guards, 1):
            if not filled(guard.get("evidence")):
                errors.append(f"Missing evidence for style guardrail {i}")
    return errors


def check(record, style_brief=None):
    template = new_record()
    if (not isinstance(record, dict) or set(record) - {"styleDirection"} != template.keys()
            or record["version"] not in ("2.1.0", VERSION) or not filled(record["subject"])
            or not isinstance(record["rows"], list)):
        raise ValueError("Use an initialized 2.1.0 or 2.2.0 record with a named subject")
    if record["version"] == "2.1.0" and "styleDirection" in record:
        raise ValueError("Use a 2.2.0 record for style direction")
    remaining = {r["id"] for r in template["rows"]}
    errors = []
    for row in record["rows"]:
        if not isinstance(row, dict) or row.get("id") not in remaining:
            raise ValueError("Missing, unknown or duplicate check ID")
        remaining.remove(row["id"])
    if remaining:
        raise ValueError("Missing IDs: " + ", ".join(sorted(remaining)))
    for row in record["rows"] + [record["character"]]:
        if not isinstance(row, dict) or row.get("status") not in STATES:
            raise ValueError("Invalid status")
        name = row.get("id", "character")
        if not filled(row.get("evidence")):
            errors.append(name + " lacks evidence or a reason")
        if row["status"] in {"BLOCKED", "UNVERIFIED"}:
            errors.append(name + " " + row["status"])
    if record["character"]["status"] == "N/A" or not any(
        r["status"] == "PASS" for r in record["rows"]
    ):
        errors.append("Provide a character review and applicable checks")
    return errors + check_alignment(record, style_brief)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["init", "check"])
    cli.add_argument("file", nargs="?", type=Path)
    cli.add_argument("--style-brief", type=Path, help="Current style direction JSON")
    args = cli.parse_args()
    if args.action == "init" and args.file:
        cli.error("init prints to stdout")
    if args.action == "check" and not args.file:
        cli.error("check requires a record")

    try:
        style_brief = None
        if args.style_brief:
            style_brief = json.loads(args.style_brief.read_text(encoding="utf-8"))
            validate_brief(style_brief)
        if args.action == "init":
            print(json.dumps(new_record(style_brief), indent=2, ensure_ascii=False))
            return 0
        issues = check(json.loads(args.file.read_text(encoding="utf-8")), style_brief)
    except (OSError, ValueError, TypeError) as exc:
        print(json.dumps({"invalid": str(exc)}))
        return 2
    print(json.dumps({"recordComplete": not issues, "issues": issues}))
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
