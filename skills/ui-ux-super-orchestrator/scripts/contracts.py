"""Validate data-only task contracts and exercise them with Playwright."""
import math

ACTIONS = {"click", "fill", "press", "reload", "snapshot", "tap", "keys"}
ASSERTIONS = {"visible", "hidden", "text", "value", "focused", "checked", "stable",
              "attribute", "inView", "absent"}
GROUPS = ("controls", "visualCues", "stateTransitions", "journeys")
FIELDS = {
    "controls": {"role", "minWidthPx", "minHeightPx", "requiresHandler", "expectedActionAttr", "firstView"},
    "visualCues": {"meaning", "mustBeVisibleAt"},
    "stateTransitions": {"type", "description"},
    "journeys": {"steps"},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def string(x):
    return isinstance(x, str) and bool(x.strip())


def nonnegative(x):
    return type(x) in (float, int) and math.isfinite(x) and 0 <= x <= 4096


def validate(spec):
    require(isinstance(spec, dict), "Expected an object")
    unknown = set(spec) - set(GROUPS) - {"version", "exceptions"}
    require(not unknown, "Unsupported fields. Map old inventories to explicit controls and journeys")
    require(spec.get("version", "2.1.0") in ("2.0.0", "2.1.0"), "Unsupported contract version")
    require(spec.get("exceptions", []) == [], "Replace manual exceptions with an executable replacement test")
    seen = set()
    for group in GROUPS:
        entries = spec.get(group, [])
        require(isinstance(entries, list) and len(entries) <= 100, "Expected a bounded list for " + group)
        for row in entries:
            require(isinstance(row, dict) and string(row.get("id")) and row["id"] not in seen,
                    "Missing or duplicate contract ID")
            seen.add(row["id"])
            allowed = FIELDS[group] | {"id"}
            if group != "journeys":
                allowed.add("selector")
                require(string(row.get("selector")), "Unique CSS selector required")
            require(not set(row) - allowed, "Unknown field in " + row["id"])
            if group == "visualCues":
                widths = row.get("mustBeVisibleAt", [320, 379, 380, 381, 768])
                require(isinstance(widths, list) and 0 < len(widths) <= 16 and
                        all(type(w) is int and 240 <= w <= 4096 for w in widths), "Invalid cue widths")
            if group == "controls":
                for k in ["minWidthPx", "minHeightPx"]:
                    require(nonnegative(row.get(k, 0)), "Invalid minimum size")
                for k in ["firstView", "requiresHandler"]:
                    require(type(row.get(k, False)) is bool, "Expected boolean " + k)
                if "role" in row:
                    require(string(row["role"]), "Invalid role")
                if "expectedActionAttr" in row or row.get("requiresHandler"):
                    require(string(row.get("expectedActionAttr")) and row.get("requiresHandler") is True,
                            "Provide requiresHandler and expectedActionAttr together or use a journey")
            if group == "stateTransitions":
                require(row.get("type") == "no_premature_success", "Use journey assertions for this transition")
            if group == "journeys":
                steps = row.get("steps")
                require(isinstance(steps, list) and 1 <= len(steps) <= 60, "Expected 1 to 60 steps")
                marks = {}
                for step in steps:
                    require(isinstance(step, dict) and step.get("op") in ACTIONS | ASSERTIONS, "Unknown operation")
                    op, required = step["op"], {"op"}
                    if op not in {"reload", "keys"}:
                        required.add("selector")
                    if op in {"fill", "press", "keys", "text", "value", "attribute"}:
                        required.add("value")
                    if op in {"attribute", "stable", "snapshot"}:
                        required.add("key")
                    if op == "stable":
                        require(nonnegative(step.get("tolerance", 1)), "Invalid motion tolerance")
                        require(marks.get(step.get("key")) == step.get("selector"), "Missing corresponding snapshot")
                    if op == "snapshot":
                        require(string(step.get("key")) and step["key"] not in marks, "Snapshot key must be unique")
                        marks[step["key"]] = step.get("selector")
                    require(required <= step.keys() and not set(step) - required - ({"tolerance"} if op == "stable" else set()),
                            "Missing or unsupported step fields")
                    for key in required:
                        require(string(step[key]) or (key == "value" and op in {"fill", "value"} and step[key] == ""),
                                "Invalid step value")
                require(steps[-1]["op"] in ASSERTIONS, "End each journey with an assertion")
    require(seen, "Empty contract")


GEOMETRY = """el => {
  const r = el.getBoundingClientRect();
  let shown = r.width > 0 && r.height > 0;
  for (let p = el; p; p=p.parentElement) {
    const s = getComputedStyle(p);
    if (+s.opacity === 0 || s.visibility !== 'visible' || s.display === 'none' || s.contentVisibility==='hidden')
      shown = false;
    if (p !== el && p !== document.body && p !== document.documentElement) {
      const box = p.getBoundingClientRect();
      if ((s.overflowX !== 'visible' && (r.right <= box.left || r.left >= box.right)) ||
          (s.overflowY !== 'visible' && (r.bottom <= box.top || r.top >= box.bottom))) shown = false;
    }
  }
  const inside = shown && r.top >= -0.5 && r.left >= -0.5 &&
    r.bottom <= innerHeight + .5 && r.right <= innerWidth + .5;
  const hits = [[.5,.5],[.5,.12],[.5,.88],[.12,.5],[.88,.5]]
    .every(([x,y])=>el.contains(document.elementFromPoint(r.left+r.width*x,r.top+r.height*y)));
  return {x:r.x+scrollX, y:r.y+scrollY, top:r.top, bottom:r.bottom, w:r.width,
          h:r.height, shown, inside, hittable:inside && hits};
}"""


def settle(page):
    page.evaluate("""async () => {await document.fonts.ready;
      await new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)));}""")


def locator(page, selector):
    return page.locator("css=" + selector)


def assert_step(condition, message):
    if not condition:
        raise AssertionError(message)


def operate(page, step, marks):
    from playwright.sync_api import expect

    op = step["op"]
    if op == "reload":
        page.reload(wait_until="domcontentloaded")
        settle(page)
        return
    if op == "keys":
        page.keyboard.press(step["value"])
        settle(page)
        return
    loc = locator(page, step["selector"])
    if op == "absent":
        expect(loc).to_have_count(0, timeout=1200)
        return
    expect(loc).to_have_count(1, timeout=1200)
    if op == "hidden":
        expect(loc).to_be_hidden(timeout=1200)
        return
    if op == "text":
        expect(loc).to_contain_text(step["value"], timeout=1500, use_inner_text=True)
    if op == "value":
        expect(loc).to_have_value(step["value"], timeout=1500)
    if op == "attribute":
        expect(loc).to_have_attribute(step["key"], step["value"], timeout=1500)
    if op == "focused":
        expect(loc).to_be_focused(timeout=1200)
    if op == "checked":
        expect(loc).to_be_checked(timeout=1200)
    expect(loc).to_be_visible(timeout=1200)
    box = loc.evaluate(GEOMETRY)
    assert_step(box["shown"], "Element is visually hidden")
    if op == "inView":
        assert_step(box["hittable"], "Outside the view or covered")
    if op == "snapshot":
        marks[step["key"]] = box
    if op == "stable":
        before = marks[step["key"]]
        shift = max(abs(box[k] - before[k]) for k in ("x", "y"))
        assert_step(shift <= step.get("tolerance", 1), "Anchor shifted")
        return round(shift, 3)
    if op == "fill":
        loc.fill(step["value"])
    if op == "click":
        loc.click()
    if op == "tap":
        loc.tap()
    if op == "press":
        assert_step(loc.evaluate("e => e===document.activeElement"), "Key target lacks focus")
        page.keyboard.press(step["value"])
    if op in ACTIONS:
        settle(page)


def journey(page, row):
    marks, completed = {}, []
    for index, step in enumerate(row["steps"], start=1):
        item = {"step": index, "op": step["op"]}
        try:
            delta = operate(page, step, marks)
            if delta is not None:
                item["shiftPx"] = delta
            completed.append(item)
        except Exception as exc:
            return {"passed": False, "failed": item, "cause": type(exc).__name__, "completed": completed}
    return {"passed": True, "completed": completed}
