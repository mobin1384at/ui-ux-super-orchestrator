"""Create a deterministic source package from an explicit project inventory."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import stat
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from install import ROOT, NAME, inventory

ROOT_FILES = [
    "README.md", "LICENSE", "NOTICE.md", "CHANGELOG.md", "SECURITY.md", "CONTRIBUTING.md",
    "skill-manifest.json", ".gitignore", ".gitattributes", "requirements-browser.txt",
    ".github/workflows/quality.yml",
]
RELEASE_DIRS = ["docs", "examples", "tests", "tools", f"skills/{NAME}"]
SAFE_SUFFIXES = {".md", ".png", ".html", ".json", ".py", ".js", ".txt", ".yaml"}
FIXED_TIME = (2026, 12, 11, 0, 0, 0)
ADAPTER = "GPT_CUSTOM_INSTRUCTIONS.md"


def section(markdown, heading):
    marker = "\n## " + heading + "\n"
    _, found, tail = markdown.partition(marker)
    if not found:
        raise ValueError("Missing adapter section " + heading)
    return tail.partition("\n## ")[0].strip()


def gpt_instructions(skill):
    """Derive chat instructions from the skill body and canonical intake questions."""
    meta, separator, workflow = (skill / "SKILL.md").read_text(encoding="utf-8")[4:].partition("\n---\n")
    if not separator or "name: " + NAME not in meta.splitlines():
        raise ValueError("Missing skill metadata")
    workflow = "\n".join(
        line for line in workflow.strip().splitlines()
        if not line.startswith(("|", "- For trusted self-contained HTML"))
    )
    workflow = re.sub(r"\[([^\]]+)\]\((?:assets|references)/([^)#]+)(?:#[^)]*)?\)",
                      r"\1 (\2)", workflow)
    styles = (skill / "references" / "styles.md").read_text(encoding="utf-8")
    questions = section(styles, "Quick questions")
    brief = section(styles, "Style Direction Brief").split("\n\n", 1)[0]
    return (
        workflow + "\n\n## Style intake prompts\n\n" + questions
        + "\n\n## Style direction brief\n\n" + brief
        + "\n\n## Use in ChatGPT Web\n\n"
        "Use the reference files provided as Knowledge. Start with styles.md for the selected family. "
        "Use connected tools only when available and permitted for that data. "
        "When runtime evidence is unavailable, report observations and mark the remaining checks unverified.\n"
    )


def write_artifact(target, payload):
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
        temp.write(payload)
    Path(temp.name).replace(target)
    return {"file": target.name, "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest()}


def create():
    manifest = json.loads((ROOT / "skill-manifest.json").read_text(encoding="utf-8"))
    prefix = NAME + "-" + manifest["version"]
    skill = ROOT / "skills" / NAME
    if manifest["name"] != NAME or manifest["files"] != inventory(skill):
        raise ValueError("Runtime folder mismatch")
    paths = set(ROOT_FILES)
    for subdir in RELEASE_DIRS:
        for file in (ROOT / subdir).rglob("*"):
            if file.is_symlink():
                raise ValueError(f"Symlink in {subdir}")
            name = file.relative_to(ROOT)
            if any(p.startswith(".") or p == "__pycache__" for p in name.parts):
                continue
            if file.is_file() and file.suffix in SAFE_SUFFIXES:
                paths.add(name.as_posix())
    files = {name: (ROOT / name).read_bytes() for name in sorted(paths)}
    # Reject extensions that would leave a hashed runtime file out of the ZIP.
    if any(f"skills/{NAME}/{name}" not in files for name in manifest["files"]):
        raise ValueError("A manifest entry was excluded from the release")
    adapter = gpt_instructions(skill).encode("utf-8")
    files[ADAPTER] = adapter
    content = io.BytesIO()
    with ZipFile(content, "w", ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in files.items():
            header = ZipInfo(prefix + "/" + name, FIXED_TIME)
            header.create_system = 3
            header.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(header, data, ZIP_DEFLATED, compresslevel=9)
    payload = content.getvalue()
    with ZipFile(io.BytesIO(payload)) as archive:
        assert archive.testzip() is None and len(files) == len(archive.namelist())
        assert all(archive.read(prefix + "/" + name) == data for name, data in files.items())
    return prefix, payload, adapter


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prefix, payload, adapter = create()
    args.output.mkdir(parents=True, exist_ok=True)
    result = write_artifact(args.output / (prefix + "-github-source.zip"), payload)
    result["gptAdapter"] = write_artifact(args.output / ADAPTER, adapter)
    print(json.dumps(result, indent=2))
