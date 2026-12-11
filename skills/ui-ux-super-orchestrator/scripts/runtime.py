"""Chromium adapter. Only the supplied page body is served, without external assets."""
import os
import shutil
from pathlib import Path
from urllib.parse import quote

from contracts import GEOMETRY, journey, locator, settle
from source_checks import finding

URL = "https://ux-probe.invalid/index.html"
JS = Path(__file__).with_name("browser_probe.js.txt").read_text(encoding="utf-8")
SYSTEM_BROWSERS = ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable")


def launch_chromium(chromium):
    """Return the browser and a path-free source label."""
    for key in ("UX_CHROMIUM", "CHROMIUM_PATH"):
        path = os.getenv(key)
        if path:
            return chromium.launch(executable_path=path), key
    try:
        return chromium.launch(), "playwright"
    except Exception as default_error:
        if not (isinstance(default_error, FileNotFoundError)
                or "executable doesn't exist at" in str(default_error).lower()):
            raise
        for name in SYSTEM_BROWSERS:
            path = shutil.which(name)
            if path:
                try:
                    return chromium.launch(executable_path=path), "system:" + name
                except Exception:
                    # A command on PATH can still be an unusable wrapper.
                    continue
        raise RuntimeError("No usable Chromium executable") from default_error


def assess(browser, html, name, views, spec, fragment, layouts=None):
    rows, gaps, failures, checks, cues = [], set(), [], [], {}
    extra = {w for cue in spec.get("visualCues", []) for w in
             cue.get("mustBeVisibleAt", [320, 379, 380, 381, 768])}
    sizes = views + [(w, 800) for w in sorted(extra) if w not in {v[0] for v in views}]
    if len(sizes) > 30:
        raise ValueError("Use at most 30 sampled widths")
    if len(views) * (len(spec.get("journeys", [])) + 1) > 160:
        raise ValueError("Split large contracts into smaller runs")

    def fail(code, target, label, message):
        failures.append(dict(id=code, file=name, target=target, viewport=label, message=message))
        rows.append(finding(code, message, f"{name}@{label}:{target}", "P0", "contract"))

    def visit(size, label):
        ctx = browser.new_context(viewport=dict(zip(("width", "height"), size)),
                                  service_workers="block", accept_downloads=False,
                                  has_touch=True, offline=True)

        def intercept(route):
            req = route.request
            if req.url.split("#")[0] == URL and req.resource_type == "document" and req.method == "GET" and req.frame == page.main_frame:
                route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html,
                              headers={"Cache-Control": "no-store"})
            else:
                gaps.add("A subresource or navigation was blocked. Use a self-contained fixture")
                route.abort()

        def websocket(ws):
            gaps.add("WebSocket blocked")
            ws.close()

        try:
            ctx.route("**/*", intercept)
            ctx.route_web_socket("**/*", websocket)
            page = ctx.new_page()
            page.set_default_timeout(2000)
            page.on("pageerror", lambda _: gaps.add("Page script error at " + label))
            page.on("console", lambda msg: gaps.add("Console error at " + label) if msg.type == "error" else None)
            page.on("dialog", lambda dialog: (gaps.add("Dialog dismissed"), dialog.dismiss()))
            page.on("popup", lambda popup: (gaps.add("Popup closed"), popup.close()))
            page.goto(URL + ("#" + quote(fragment, safe="=/&?") if fragment else ""), wait_until="domcontentloaded", timeout=6000)
            settle(page)
            return page
        except Exception:
            ctx.close()
            raise

    for size in sizes:
        w, h = size
        label = f"{w}x{h}"
        page = visit(size, label)
        try:
            page.emulate_media(reduced_motion="reduce")
            settle(page)
            data = page.evaluate(JS)
            for entry in data["findings"]:
                rows.append(finding(entry["id"], entry["message"], name + "@" + label + ":" + entry["target"],
                                    entry["severity"], "sample"))
            gaps.update(data["gaps"])
            page.emulate_media(reduced_motion="no-preference")
            settle(page)
            normal = page.evaluate(JS)
            if layouts is not None and size in views:
                layouts[label] = normal["layout"]
            for key, value in normal["cues"].items():
                cues.setdefault(key, {})[label] = value
            for item in spec.get("visualCues", []):
                if w not in item.get("mustBeVisibleAt", [320, 379, 380, 381, 768]):
                    continue
                el = locator(page, item["selector"])
                ok = el.count() == 1 and el.evaluate(GEOMETRY)["shown"]
                checks.append({"file": name, "target": item["id"], "viewport": label, "passed": ok})
                if not ok:
                    fail("KEPT_CUE_LOST", item["id"], label, "Essential cue missing, duplicated or hidden")
            if size not in views:
                continue
            for item in spec.get("controls", []):
                key = item["id"]
                el = locator(page, item["selector"])
                outcome = {"file": name, "target": key, "viewport": label}
                count = len(failures)
                if el.count() != 1:
                    fail("KEPT_CONTROL_MISSING", key, label, "Expected one control")
                else:
                    box = el.evaluate(GEOMETRY)
                    outcome["geometry"] = box
                    if not box["shown"]:
                        fail("KEPT_CONTROL_HIDDEN", key, label, "Control hidden")
                    if item.get("role") and not el.and_(page.get_by_role(item["role"])).count():
                        fail("KEPT_ROLE", key, label, "Role mismatch")
                    if any(box[k] < item.get(attr, 0) for k, attr in (("w", "minWidthPx"), ("h", "minHeightPx"))):
                        fail("KEPT_TARGET_SIZE", key, label, "Target below declared size")
                    if item.get("firstView") and not box["hittable"]:
                        fail("KEPT_FIRST_VIEW", key, label, "Outside the first view or hit points covered")
                    if item.get("requiresHandler"):
                        other = visit(size, label)
                        try:
                            before = other.locator("body").get_attribute("data-last-action")
                            locator(other, item["selector"]).click()
                            other.wait_for_function("x => document.body.dataset.lastAction === x",
                                                    arg=item["expectedActionAttr"], timeout=1200)
                            if before == item["expectedActionAttr"]:
                                raise AssertionError("Already in target state")
                        except Exception:
                            fail("KEPT_HANDLER_SEVERED", key, label, "Expected action transition missing")
                        finally:
                            other.context.close()
                outcome["passed"] = count == len(failures)
                checks.append(outcome)
            for item in spec.get("stateTransitions", []):
                el = locator(page, item["selector"])
                ok = el.count() == 1 and el.get_attribute("data-premature-success") == "false"
                if not ok:
                    fail("KEPT_PREMATURE_SUCCESS", item["id"], label, "Legacy success marker is true or missing")
                checks.append({"file": name, "target": item["id"], "viewport": label,
                               "passed": ok, "scope": "legacy marker only"})
        finally:
            page.context.close()
        for task in spec.get("journeys", []):
            test = visit(size, label)
            try:
                outcome = journey(test, task)
                checks.append({"file": name, "target": task["id"], "viewport": label, **outcome})
                if not outcome["passed"]:
                    fail("KEPT_JOURNEY", task["id"], label,
                         "Failed step {step} ({op})".format(**outcome["failed"]))
            finally:
                test.context.close()
    for key, visibility in cues.items():
        if any(visibility.values()) and not all(visibility.get(f"{w}x{h}", False) for w, h in sizes):
            rows.append(finding("CUE_HIDDEN_AT_BREAKPOINT", "A tagged cue disappears at a sampled size",
                                name + ":" + key[:50], "P1", "sample"))
    return rows, sorted(gaps), failures, checks


def run(files, views, spec, result, fragment="", reference=None):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser, source = launch_chromium(pw.chromium)
        result["browser"] = {"engine": "chromium", "version": browser.version,
                             "source": source, "pages": []}
        try:
            prior = {}
            if reference is not None:
                _, gaps, _, _ = assess(browser, reference, "prior", views, {}, fragment, prior)
                result["unverifiedChecks"].extend("prior: " + item for item in gaps)
            for name, html in files:
                try:
                    current = {} if reference is not None else None
                    rows, gaps, failures, checks = assess(browser, html, name, views, spec or {}, fragment, current)
                    if current is not None:
                        matches = {}
                        for view, pattern in current.items():
                            origin = prior[view]
                            same = (origin == pattern) if min(len(pattern), len(origin)) >= 5 else None
                            matches[view] = {"sameCoarseLayout": same, "elements": [len(pattern), len(origin)],
                                             "current": pattern, "prior": origin}
                            if same:
                                rows.append(finding("REPEATED_LAYOUT", "Review similar rendered structure",
                                                    name + "@" + view, "P2", "sample"))
                            if same is None:
                                gaps.append("Too few layout landmarks at " + view)
                        result["comparison"]["rendered"] = matches
                    result["browser"]["pages"].append(name)
                    result["findings"].extend(rows)
                    result["unverifiedChecks"].extend(name + ": " + item for item in gaps)
                    if spec:
                        result["keptReport"]["checks"].extend(checks)
                        result["keptReport"]["failures"].extend(failures)
                except Exception as exc:
                    result["unverifiedChecks"].append(name + ": browser run incomplete (" + type(exc).__name__ + ")")
        finally:
            browser.close()
