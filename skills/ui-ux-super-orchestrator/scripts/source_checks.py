"""Small, conservative source checks. No code from a target is imported."""
import os
import re
from html.parser import HTMLParser
from pathlib import Path

MARKUP = {".htm", ".html"}
CODE = {".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro"}
SUFFIXES = MARKUP | CODE | {".css"}
SKIP = {"venv", "node_modules", "coverage", "vendor", "__pycache__", "target"}
LIMIT = 4 * 1024 * 1024
MAX_FILES = 400


def collect(root):
    if root.is_symlink():
        raise ValueError("Choose a real file or directory")
    if root.is_file():
        return [root] if root.suffix.lower() in SUFFIXES else []
    if not root.is_dir():
        raise ValueError("Target does not exist")
    files = []

    def fail(exc):
        raise ValueError("Unreadable directory") from exc

    for folder, dirs, names in os.walk(root, onerror=fail):
        dirs[:] = sorted(n for n in dirs if not n.startswith(".") and n not in SKIP
                         and not (Path(folder) / n).is_symlink())
        for name in sorted(names):
            file = Path(folder) / name
            if (name.startswith(".") or file.is_symlink() or not file.is_file()
                    or file.suffix.lower() not in SUFFIXES or ".min." in name):
                continue
            files.append(file)
            if len(files) > MAX_FILES:
                raise ValueError("Scope the scan to 400 source files or fewer")
    return files


def load(file):
    if file.stat().st_size > LIMIT:
        raise ValueError("File exceeds 4 MiB")
    return file.read_text(encoding="utf-8-sig")


def finding(code, message, location, severity="P1", kind="lead"):
    return dict(id=code, severity=severity, kind=kind, location=location, message=message)


class Markup(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.rows = []
        self.scripts = []
        self.styles = []
        self.part = None
        self.parts = []
        self.buttons = []
        self.lang = ""
        self.direction = ""

    def mark(self, code, message, line=None):
        self.rows.append(finding(code, message, f"{self.name}:{line or self.getpos()[0]}"))

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag in ("script", "style"):
            self.part = tag
        if tag == "html":
            self.lang, self.direction = a.get("lang", "").lower(), a.get("dir", "").lower()
        if tag == "meta" and a.get("name", "").lower() == "viewport":
            opts = re.split(r"[,;\s]+", re.sub(r"\s*=\s*", "=", a.get("content", "").lower()))
            for opt in opts:
                key, _, value = opt.partition("=")
                if (key == "user-scalable" and value in {"no", "0"}) or (
                    key == "maximum-scale" and re.fullmatch(r"\d*\.?\d+", value)
                    and float(value) < 2
                ):
                    self.mark("A11Y_ZOOM_DISABLED", "Check the viewport zoom restriction")
                    break
        if tag == "button":
            self.buttons.append([bool(a.get("aria-label", "").strip() or
                                      a.get("aria-labelledby") or a.get("title")), self.getpos()[0]])
        if tag == "img" and self.buttons and a.get("alt"):
            self.buttons[-1][0] = True
        if tag in {"main", "header", "footer", "section", "aside", "nav", "form", "table",
                   "article", "h1", "h2", "fieldset", "ul", "ol", "dialog", "figure",
                   "details", "button", "input", "select", "textarea"}:
            self.parts.append(tag + ("." + a.get("type", "text") if tag == "input" else ""))
        if a.get("style"):
            self.styles.append(tag + "{" + a["style"] + "}")
        for key, value in a.items():
            if key.startswith("on") and value:
                self.scripts.append((self.getpos()[0], value))

    def handle_data(self, data):
        if self.part == "script":
            self.scripts.append((self.getpos()[0], data))
        elif self.part == "style":
            self.styles.append(data)
        elif data.strip():
            if self.buttons:
                self.buttons[-1][0] = True

    def handle_endtag(self, tag):
        if tag == self.part:
            self.part = None
        if tag == "button" and self.buttons:
            named, line = self.buttons.pop()
            if not named:
                self.mark("A11Y_NO_NAME", "Inspect the accessible name of this button", line)


LEGACY = {
    "KEY_CODE": (r"\.(?:keyCode|which)\b", "Check key semantics, IME and native activation"),
    "EXEC_COMMAND": (r"\b(?:document|doc)\s*\.\s*execCommand\s*\(", "Check clipboard permission or edit history needs"),
    "MUTATION_EVENT": (r"""['"]DOM(?:NodeInserted|NodeRemoved|SubtreeModified|AttrModified)['"]""", "Review observer options and cleanup"),
    "REACT_ROOT": (r"\bReactDOM\s*\.\s*(?:render|hydrate)\s*\(", "Check react-dom version and hydration ownership"),
}


def contrast(a, b):
    def light(value):
        if len(value) == 3:
            value = "".join(v * 2 for v in value)
        rgb = [int(value[x:x + 2], 16) / 255 for x in (0, 2, 4)]
        linear = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
        return sum(x * y for x, y in zip(linear, (.2126, .7152, .0722)))
    lo, hi = sorted([light(a), light(b)])
    return (hi + .05) / (lo + .05)


def static(text, suffix, name):
    rows, parts, styles, scripts = [], [], [], []
    if suffix in MARKUP:
        doc = Markup(name)
        doc.feed(text)
        doc.close()
        rows, styles, scripts, parts = doc.rows, doc.styles, doc.scripts, doc.parts
        if doc.lang.startswith(("fa", "ar", "he", "ur")) and doc.direction != "rtl":
            doc.mark("RTL_WRONG_DIRECTION", "Check the base direction of this locale", 1)
    elif suffix in CODE:
        scripts = [(1, text)]
    elif suffix == ".css":
        styles = [text]
    for start, code in scripts:
        for key, (expression, message) in LEGACY.items():
            match = re.search(expression, code)
            if match:
                line = start + code.count("\n", 0, match.start())
                rows.append(finding("REVIEW_" + key, message, f"{name}:{line}", "P2"))
    css = re.sub(r"/\*.*?\*/", "", "\n".join(styles), flags=re.S).lower()
    for selector, body in re.findall(r"(?:^|(?<=[{}]))([^{}]+)\{([^{}]*)\}", css):
        loc = name + ":style"
        if (re.search(r"outline(?:-width)?\s*:\s*(?:none|0)\b", body)
                and not re.search(r"box-shadow\s*:\s*[^;]+", body)
                and not re.search(r":focus-visible[^{]*\{[^}]*outline\s*:\s*[1-9]", css)):
            rows.append(finding("A11Y_OUTLINE_NONE", "Verify a replacement focus indicator", loc))
        if ("prefers-reduced-motion" not in css and re.search(
            r"(?:transition|animation)[-\w]*\s*:[^;}]*\b(?:\d*\.?\d+)m?s\b", body
        )):
            rows.append(finding("MOTION_NO_REDUCED_MOTION", "Check motion in reduced mode", loc))
        if re.search(r"letter-spacing\s*:\s*-", body) and re.search(r"[\u0600-\u06ff]", text):
            if selector.strip() in {"p", "body", "html", "*", "[dir=rtl]"}:
                rows.append(finding("RTL_NEGATIVE_TRACKING", "Verify connected glyph tracking", loc))
        fg = re.search(r"(?:^|;)\s*color\s*:\s*#([0-9a-f]{6}|[0-9a-f]{3})\b", body)
        bg = re.search(r"(?:^|;)\s*background(?:-color)?\s*:\s*#([0-9a-f]{6}|[0-9a-f]{3})\b", body)
        if fg and bg and contrast(fg[1], bg[1]) < 4.5:
            rows.append(finding("A11Y_LOW_CONTRAST", "Check the rendered size and color pair", loc))
        if re.search(r"\bbutton\b", selector) and re.search(r"(?:^|;)\s*(?:width|height)\s*:\s*(?:[0-9]|1[0-9]|2[0-3])px", body):
            rows.append(finding("A11Y_TINY_TARGET", "Check the hit area and spacing exception", loc))
    return rows, parts


def compare(parts, other):
    """A high-specificity prompt for review. Ignore brand strings and CSS."""
    enough = len(parts) >= 5 and len(other) >= 5
    same = parts == other if enough else None
    return {"sameSemanticSequence": same, "current": parts[:36], "prior": other[:36],
            "elements": [len(parts), len(other)],
            "note": "Check repeated composition against the task. Shared navigation may be intentional."}
