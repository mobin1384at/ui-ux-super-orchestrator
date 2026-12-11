"""Browser tests use authored local fixtures only. CI explicitly enables this module."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import skipUnless, TestCase

from test_core import ROOT, SKILL, cli
from contracts import validate

SMALL = [(360, 640)]
OLD = {
    "version": "2.0.0",
    "controls": [{"id":"save","selector":"#save","requiresHandler":True,"expectedActionAttr":"saved"}],
    "visualCues": [{"id":"check","selector":"#tick","mustBeVisibleAt":[379,380,381]}],
    "stateTransitions": [{"id":"confirm","selector":"#msg","type":"no_premature_success"}],
}
OLD_PAGE = """<!doctype html><html lang=en><style>button{padding:12px}</style>
<button id="save" onclick="document.body.dataset.lastAction='saved'">
<span id="tick" data-cue="saved">✓</span> Save</button>
<p id="msg" data-premature-success="false">Waiting</p></html>"""


@skipUnless(os.getenv("UX_BROWSER_TESTS") == "1", "Browser suite explicitly enabled in CI")
class Browser(TestCase):
    @classmethod
    def setUpClass(cls):
        from playwright.sync_api import sync_playwright
        from runtime import launch_chromium
        cls.pw = sync_playwright().start()
        try:
            cls.browser, cls.browser_source = launch_chromium(cls.pw.chromium)
        except Exception:
            cls.pw.stop()
            raise

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def sample(self, page, spec=None, sizes=None):
        from runtime import assess
        if spec:
            validate(spec)
        return assess(self.browser, page, "test.html", sizes or SMALL, spec or {}, "")

    def test_v20_cases(self):
        problems = []
        for item in json.loads((ROOT / "tests" / "baseline.json").read_text(encoding="utf-8")):
            rows, _ = __import__("source_checks").static(item["html"], ".html", "baseline")
            browser_rows, gaps, _, _ = self.sample(item["html"], sizes=[(380,800),(768,900)])
            ids = {r["id"] for r in rows + browser_rows}
            if (item["rule"] in ids) != (item["expected"] == "detect") or gaps:
                problems.append((item["id"], ids, gaps))
        self.assertEqual(problems, [])

    def test_legacy_five(self):
        for page, expected in [
            (OLD_PAGE, set()),
            (OLD_PAGE.replace('id="save"', ''), {"KEPT_CONTROL_MISSING"}),
            (OLD_PAGE.replace("onclick=", "data-x="), {"KEPT_HANDLER_SEVERED"}),
            (OLD_PAGE.replace("false","true"), {"KEPT_PREMATURE_SUCCESS"}),
            (OLD_PAGE + "<style>@media(max-width:380px){#tick{display:none}}</style>", {"KEPT_CUE_LOST"}),
        ]:
            _, gaps, fails, _ = self.sample(page,OLD)
            self.assertEqual(gaps, [])
            self.assertEqual({f["id"] for f in fails}, expected)

    def test_multi_file_does_not_erase_failure(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p/"a.html").write_text(OLD_PAGE.replace("false","true"), encoding="utf-8")
            (p/"b.html").write_text(OLD_PAGE, encoding="utf-8")
            spec = p/"checks.json"
            spec.write_text(json.dumps({"stateTransitions":OLD["stateTransitions"]}))
            code, r = cli(p, "--browser", "--kept", spec, "--strict", "--viewports", "360x640")
            self.assertEqual(code, 1)
            self.assertEqual(r["keptReport"]["failureCount"], 1)
            self.assertFalse(r["keptReport"]["passed"])
            self.assertEqual(r["keptReport"]["failures"][0]["file"], "a.html")

    def test_initial_visibility_and_overlay(self):
        spec = {"controls":[{"id":"start","firstView":True,"selector":"#go"}]}
        for css in ["margin-top:900px", "position:fixed;left:-90px"]:
            _, _, fails, _ = self.sample(f'<button id=go style="{css}">Start</button>', spec)
            self.assertEqual(fails[0]["id"], "KEPT_FIRST_VIEW")
        _, _, fails, _ = self.sample('<button id=go>Start</button><div style="position:fixed;inset:0"></div>', spec)
        self.assertEqual(fails[0]["id"], "KEPT_FIRST_VIEW")

    def test_hidden_ancestor_and_width_condition(self):
        _, _, fails, _ = self.sample('<div style="opacity:0"><span id=tick>OK</span></div>',
                                     {"visualCues":OLD["visualCues"]})
        self.assertEqual(len(fails), 3)
        for body in ["<div></div>", '<div id="tick" hidden>OK</div>']:
            _, _, fails, _ = self.sample(body, {"visualCues":OLD["visualCues"]})
            self.assertEqual(len(fails), 3)

    def test_real_state_versus_marker(self):
        page = """<button id=go onclick="s.textContent='Sending'">Send</button>
          <p id=s data-premature-success=false>Draft</p>
          <button id=deny onclick="s.textContent='Retry'">Deny</button>
          <button id=ack onclick="s.textContent='Received'">Acknowledge</button>"""
        steps = []
        for action, expected in [("go","Sending"), ("deny","Retry"), ("go","Sending"), ("ack","Received")]:
            steps.extend([{"op":"click","selector":"#"+action},{"op":"text","selector":"#s","value":expected}])
        spec = {"journeys":[{"id":"receipt","steps":steps}]}
        _, _, fails, _ = self.sample(page, spec)
        self.assertFalse(fails)
        _, _, fails, checks = self.sample(page.replace("'Sending'","'Received'"), spec)
        self.assertEqual(fails[0]["id"], "KEPT_JOURNEY")
        self.assertEqual(checks[0]["failed"]["step"], 2)

    def test_keyboard_and_shift(self):
        page = """<button id=b onclick="this.style.marginTop='20px'">Go</button>"""
        spec = {"journeys":[{"id":"motion","steps":[
            {"op":"snapshot","selector":"#b","key":"save"},
            {"op":"click","selector":"#b"},
            {"op":"stable","selector":"#b","key":"save"}]}]}
        _, _, fails, _ = self.sample(page, spec)
        self.assertTrue(fails)
        spec["journeys"][0]["steps"] = [{"op":"press","selector":"#b","value":"Enter"},
                                       {"op":"visible","selector":"#b"}]
        _, _, fails, _ = self.sample(page, spec)
        self.assertTrue(fails)

    def test_network_blocked(self):
        _, gaps, _, _ = self.sample('<img src="https://example.invalid/tracker.png" alt="">')
        self.assertTrue(any("blocked" in g for g in gaps))

    def test_compact_payments(self):
        page = """<html dir=rtl lang=fa><style>label{display:block;padding:14px}</style>
          <fieldset><legend>روش پرداخت</legend>
          <label><input type=radio name=method checked>کیف پول</label>
          <label id=bank><input id=pick type=radio name=method>درگاه بانکی</label>
          <label><input type=radio name=method>کارت به کارت</label></fieldset>
          <p id=total>۳۵۵٬۰۰۰ تومان</p></html>"""
        spec = {"journeys":[{"id":"method","steps":[
            {"op":"tap","selector":"#bank"}, {"op":"checked","selector":"#pick"},
            {"op":"text","selector":"#total","value":"۳۵۵٬۰۰۰ تومان"}]}]}
        _, gaps, fails, _ = self.sample(page, spec)
        self.assertFalse(fails or gaps)

    def test_learning_cues(self):
        page = """<html lang=fa dir=rtl><button><span id=yes>✓</span> بلدم</button>
        <button><span id=again>↻</span> مرور</button>
        <p><span id=done>✓</span> تمرین تمام شد</p></html>"""
        spec = {"visualCues":[{"id":i,"selector":"#"+i} for i in ["yes","again","done"]]}
        _, _, fails, checks = self.sample(page, spec)
        self.assertFalse(fails)
        self.assertEqual(len(checks), 15)

    def test_entry_variants(self):
        from playwright.sync_api import expect
        cases = ["049172","۰۴۹۱۷۲","٠٤٩١٧٢","0۴۹1٧2","049 172","۰۴۹-۱۷۲","\u200f 049 172","000000"]
        bad = ["","12345","1234567","12G345","123.456","۰x۴۹۱۷۲"]
        page = self.browser.new_page(viewport={"width":360,"height":640})
        try:
            page.goto((ROOT/"examples"/"entry.html").resolve().as_uri())
            for value in bad + cases:
                page.locator("#code").fill(value)
                page.locator("#enter").click()
                expect(page.locator("#hint" if value in bad else "#receipt")).to_be_visible()
                if value in cases:
                    page.evaluate("sessionStorage.clear()")
                    page.reload()
        finally:
            page.close()

    def test_examples(self):
        for name, spec in [("entry", SKILL / "assets" / "task.json"),
                           ("dispatch", ROOT / "examples" / "dispatch.json")]:
            code, result = cli(ROOT / "examples"/(name+".html"), "--browser", "--kept", spec, "--strict")
            self.assertEqual(code, 0, (name, result["unverifiedChecks"], result["findings"][:2]))
            self.assertTrue(result["keptReport"]["passed"])
            self.assertEqual(len([c for c in result["keptReport"]["checks"] if c.get("completed")]), 8)

    def test_client_rendered_comparison(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)
            first = path/"one.html"
            second = path/"two.html"
            html = """<body><script>document.body.innerHTML='<main><h1>Heading</h1><form><input><button>Next</button></form></main>'</script>"""
            first.write_text(html, encoding="utf-8")
            second.write_text(html.replace("Heading","Catalog"), encoding="utf-8")
            def run():
                return cli(first, "--browser", "--compare", second, "--viewports", "390x844")
            _, data = run()
            self.assertIsNone(data["comparison"]["sameSemanticSequence"])
            self.assertTrue(data["comparison"]["rendered"]["390x844"]["sameCoarseLayout"])
            self.assertIn("REPEATED_LAYOUT", {f["id"] for f in data["findings"]})
            second.write_text(html.replace("<form>", "<form style=margin-top:200px>"), encoding="utf-8")
            _, data = run()
            self.assertFalse(data["comparison"]["rendered"]["390x844"]["sameCoarseLayout"])


    def test_native_tab_and_clipboard_paste(self):
        from playwright.sync_api import expect
        html = (ROOT/"examples"/"entry.html").read_text(encoding="utf-8")
        spec = {"journeys":[{"id":"tab-order","steps":[
            {"op":"keys","value":"Tab"},
            {"op":"focused","selector":"#code"},
            {"op":"keys","value":"Tab"},
            {"op":"focused","selector":"#enter"},
            {"op":"keys","value":"Shift+Tab"},
            {"op":"focused","selector":"#code"}]}]}
        _, gaps, fails, _ = self.sample(html, spec)
        self.assertFalse(gaps or fails)
        ctx = self.browser.new_context(permissions=["clipboard-read","clipboard-write"])
        try:
            ctx.route("https://fixture.invalid/", lambda route: route.fulfill(
                body=html, content_type="text/html; charset=utf-8"))
            page = ctx.new_page()
            page.goto("https://fixture.invalid/")
            field = page.locator("#code")
            field.focus()
            raw = "\u200f ۰۴۹-١٧٢"
            page.evaluate("value => navigator.clipboard.writeText(value)", raw)
            page.keyboard.press("ControlOrMeta+v")
            expect(field).to_have_value(raw)
            page.keyboard.press("Enter")
            expect(page.locator("#receipt")).to_be_visible()
        finally:
            ctx.close()
