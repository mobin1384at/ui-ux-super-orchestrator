#!/usr/bin/env python3
"""Copy one versioned skill into a project. No network, package manager or global writes."""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

NAME = "ui-ux-super-orchestrator"
ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(os.environ.get("UX_SKILL_DIR", ROOT / "skills" / NAME))
HOSTS = {"codex": ".agents", "muse": ".agents", "antigravity": ".agents", "claude": ".claude"}


def inventory(root):
    result = {}
    for file in sorted(root.rglob("*")):
        if file.is_symlink():
            raise ValueError("Symlinks are not accepted inside a skill")
        if "__pycache__" in file.parts or file.suffix == ".pyc":
            continue
        if file.is_file():
            result[file.relative_to(root).as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
    return result


def target(project, host):
    if project.is_symlink() or not project.is_dir():
        raise ValueError("Choose an existing project directory")
    base = project.resolve()
    for part in (HOSTS[host], "skills", NAME):
        base = base / part
        if base.is_symlink():
            raise ValueError("Refusing to follow a linked destination")
        if base.exists() and not base.is_dir():
            raise ValueError("A non-directory blocks the destination")
    return base


def apply(project, host, upgrade=False, dry=False):
    dest = target(project, host)
    src = SOURCE.resolve()
    if src == dest or dest in src.parents or src in dest.parents:
        raise ValueError("Source and target must be distinct")
    expected = inventory(src)
    if "SKILL.md" not in expected:
        raise ValueError("Incomplete source")
    manifest = json.loads((ROOT / "skill-manifest.json").read_text(encoding="utf-8"))
    if manifest["files"] != expected or manifest["name"] != NAME:
        raise ValueError("Source differs from the bundled manifest. Review it before installing")
    if dest.exists():
        if inventory(dest) == expected:
            return {"result": "unchanged", "path": str(dest)}
        if not upgrade:
            raise ValueError("A different copy exists. Review it before using --upgrade")
        metadata = (dest / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
        if len(metadata) != 3 or "name: " + NAME not in metadata[1].splitlines():
            raise ValueError("Refusing to replace another skill or an unrecognized directory")
    if dry:
        return {"result": "would upgrade" if dest.exists() else "would install", "path": str(dest)}
    dest.parent.mkdir(parents=True, exist_ok=True)
    backup = None
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix=".staging-") as temp:
        stage = Path(temp) / NAME
        shutil.copytree(src, stage, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        if inventory(stage) != expected:
            raise ValueError("Staged byte verification failed")
        if dest.exists():
            folder = project.resolve() / ".ui-ux-backups"
            if folder.is_symlink():
                raise ValueError("Unsafe backup destination")
            folder.mkdir(mode=0o700, exist_ok=True)
            backup = Path(tempfile.mkdtemp(prefix="before-", dir=folder)) / NAME
            dest.rename(backup)
        try:
            stage.rename(dest)
            if inventory(dest) != expected:
                raise ValueError("Installed byte verification failed")
        except BaseException:
            if dest.exists() and not stage.exists():
                dest.rename(stage)
            if backup:
                backup.rename(dest)
            raise
    return {"result": "upgraded" if backup else "installed", "path": str(dest),
            "backup": str(backup) if backup else None, "files": len(expected)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", required=True, choices=HOSTS)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--upgrade", action="store_true", help="Keep a backup of a recognized prior version")
    opts = parser.parse_args()
    try:
        print(json.dumps(apply(opts.project, opts.host, opts.upgrade, opts.dry_run), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
