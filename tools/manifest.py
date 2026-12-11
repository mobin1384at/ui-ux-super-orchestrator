"""Manage the local release inventory. Run --write only after reviewing all file changes."""
import argparse
import json
from install import inventory, NAME, ROOT, SOURCE

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--write", action="store_true")
opts = parser.parse_args()
path = ROOT / "skill-manifest.json"
if not (SOURCE / "SKILL.md").is_file():
    parser.error("No skill source")
expected = {"name": NAME, "version": "2.2.0", "algorithm": "sha256", "files": inventory(SOURCE)}
if opts.write:
    path.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
if json.loads(path.read_text(encoding="utf-8")) != expected:
    parser.error("Inventory mismatch")
print("Verified", len(expected["files"]), "skill files")
