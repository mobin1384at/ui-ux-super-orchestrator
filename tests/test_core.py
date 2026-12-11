"""Offline unit and installation checks. Run via unittest discovery."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase, mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import install

SKILL = install.SOURCE
sys.path.insert(0, str(SKILL / "scripts"))
from contracts import validate
from review import check, new_record
from source_checks import static, collect, contrast, compare


def cli(*args, env=None):
    run = subprocess.run([sys.executable, str(SKILL / "scripts" / "slop_audit.py"), *map(str, args)],
                         capture_output=True, text=True, timeout=90, env=env)
    return run.returncode, json.loads(run.stdout)


class Source(TestCase):
    def test_scope_empty(self):
        with TemporaryDirectory() as folder:
            code, data = cli(folder, "--strict")
            self.assertEqual((code, data["coverage"], data["runtimeStatus"]), (2, "none", "UNVERIFIED"))

    def test_real_source_only(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)
            (p / "app.tsx").write_text("const key = e.keyCode")
            for sub in ("node_modules", ".cache", "vendor"):
                (p / sub).mkdir()
                (p / sub / "bad.js").write_text("document.execCommand('copy')")
            self.assertEqual(collect(p), [p / "app.tsx"])
            _, r = cli(p)
            self.assertEqual([v["id"] for v in r["findings"]], ["REVIEW_KEY_CODE"])
            self.assertEqual(r["runtimeStatus"], "UNVERIFIED")

    def test_legacy_leads(self):
        source = "ReactDOM.render(x); a.keyCode; document.execCommand('paste'); on('DOMNodeInserted')"
        rows, _ = static(source, ".jsx", "app")
        self.assertEqual(len(rows), 4)
        self.assertTrue(all(x["kind"] == "lead" and x["severity"] == "P2" for x in rows))
        self.assertFalse(static("createRoot(node); event.key", ".tsx", "app")[0])

    def test_markup_and_color(self):
        self.assertEqual(contrast("fff", "000"), 21)
        self.assertEqual(contrast("fff", "ffffff"), 1)
        rows, _ = static('<button><img alt="Send" src="data:,"></button>', ".html", "page")
        self.assertFalse(rows)

    def test_swap(self):
        source = "<main><h1>Name</h1><section><h2>Intro</h2><button>Go</button></section></main>"
        _, first = static(source, ".html", "x")
        _, second = static(source.replace("Name", "Another"), ".html", "y")
        self.assertTrue(compare(first, second)["sameSemanticSequence"])
        self.assertFalse(compare(first, second + ["table"])["sameSemanticSequence"])
        self.assertIsNone(compare([], [])["sameSemanticSequence"])

    def test_cli_compare(self):
        file = ROOT / "examples" / "dispatch.html"
        _, a = cli(file, "--compare", file)
        _, b = cli(file, "--compare", ROOT / "examples" / "entry.html")
        self.assertTrue(a["comparison"]["sameSemanticSequence"])
        self.assertFalse(b["comparison"]["sameSemanticSequence"])

    def test_missing_browser(self):
        status, data = cli(ROOT / "examples" / "entry.html", "--browser", "--strict",
                           env={**os.environ, "UX_CHROMIUM": str(ROOT / "nonexistent")})
        self.assertEqual((status, data["runtimeStatus"]), (2, "UNVERIFIED"))

    def test_strict_gaps(self):
        p = ROOT / "examples" / "entry.html"
        self.assertEqual(cli(p, "--kept", SKILL / "assets" / "task.json", "--strict")[0], 2)
        self.assertEqual(cli(p, "--viewports", "80x100")[0], 2)
        self.assertEqual(cli(p, "--fragment", "test")[0], 2)


class Records(TestCase):
    def test_catalog(self):
        rows = json.loads((SKILL / "assets" / "checks.json").read_text(encoding="utf-8"))
        required = {f"R-{i:02}" for i in range(1, 41)} | {f"RASTAV-{i:02}" for i in range(1, 26) if i != 14}
        self.assertEqual(len(rows), 64)
        self.assertEqual({r["id"] for r in rows}, required)
        self.assertTrue(all(r.get("verify") and r.get("criterion") for r in rows))
        self.assertEqual(sum("source" in row for row in rows), 24)

    def test_review_is_not_silent(self):
        obj = new_record()
        obj["subject"] = "Example record"
        self.assertTrue(check(obj))
        for r in obj["rows"] + [obj["character"]]:
            r.update(status="PASS", evidence="Synthetic schema check only")
        self.assertFalse(check(obj))
        obj["rows"][0]["status"] = "BLOCKED"
        self.assertTrue(check(obj))
        obj["rows"][0].update(status="PASS", evidence="")
        self.assertTrue(check(obj))
        obj["rows"].append(obj["rows"][0])
        with self.assertRaises(ValueError):
            check(obj)
        obj["rows"] = obj["rows"][:-2]
        with self.assertRaises(ValueError):
            check(obj)

    def test_contracts(self):
        for file in [SKILL / "assets" / "task.json", ROOT / "examples" / "dispatch.json"]:
            validate(json.loads(file.read_text(encoding="utf-8")))
        q = {"id":"x","selector":"#x"}
        for invalid in [{}, {"controls":[q,q]}, {"controls":[{**q, "requiresHandler": True}]},
                        {"visualCues":[{**q, "mustBeVisibleAt":[]}]}, {"controls":[{**q,"firstview":True}]},
                        {"controls":[q],"exceptions":[q]}, {"stateTransitions":[{**q,"type":"unknown"}]},
                        {"journeys":[{"id":"j","steps":[{"op":"eval","value":"x"}]}]},
                        {"journeys":[{"id":"j","steps":[{"op":"click","selector":"#x"}]}]}]:
            with self.assertRaises(ValueError):
                validate(invalid)


class Install(TestCase):
    def test_projects(self):
        for host in ["codex","claude","muse","antigravity"]:
            with self.subTest(host=host), TemporaryDirectory() as folder:
                project = Path(folder)
                self.assertTrue(install.apply(project, host, dry=True)["result"].startswith("would"))
                self.assertFalse(list(project.iterdir()))
                result = install.apply(project, host)
                dest = Path(result["path"])
                self.assertEqual(dest.relative_to(project.resolve()).parts[0],
                                 ".claude" if host == "claude" else ".agents")
                self.assertEqual(install.inventory(dest), install.inventory(SKILL))
                self.assertEqual(install.apply(project, host)["result"], "unchanged")

    def test_existing_upgrade_backup(self):
        with TemporaryDirectory() as folder:
            project = Path(folder)
            dest = Path(install.apply(project, "muse")["path"])
            (dest / "old.txt").write_text("old")
            with self.assertRaises(ValueError):
                install.apply(project, "codex")
            result = install.apply(project, "antigravity", upgrade=True)
            self.assertEqual((Path(result["backup"])/"old.txt").read_text(), "old")
            self.assertFalse((dest/"old.txt").exists())

    def test_rollback(self):
        with TemporaryDirectory() as folder:
            project = Path(folder)
            dest = Path(install.apply(project, "codex")["path"])
            (dest/"keep.txt").write_text("saved")
            original = install.inventory
            modified = original(dest)

            def fail_after_copy(path):
                actual = original(path)
                if path == dest and "keep.txt" not in actual:
                    return {}
                return actual

            with mock.patch.object(install, "inventory", side_effect=fail_after_copy), self.assertRaises(ValueError):
                install.apply(project, "codex", upgrade=True)
            self.assertEqual(install.inventory(dest), modified)

    def test_foreign_skill_and_symlink(self):
        with TemporaryDirectory() as folder:
            project = Path(folder)
            dest = install.target(project, "codex")
            dest.mkdir(parents=True)
            (dest/"SKILL.md").write_text("---\nname: different\n---")
            with self.assertRaises(ValueError):
                install.apply(project,"codex",upgrade=True)
            if os.name != "nt":
                (project / ".claude").symlink_to(project / ".agents", target_is_directory=True)
                with self.assertRaises(ValueError):
                    install.apply(project, "claude")


class ChromiumResolution(TestCase):
    def test_explicit_overrides_win(self):
        from runtime import launch_chromium

        browser_type = mock.Mock()
        for environment, key in [
            ({"UX_CHROMIUM": "/chosen", "CHROMIUM_PATH": "/other"}, "UX_CHROMIUM"),
            ({"CHROMIUM_PATH": "/other"}, "CHROMIUM_PATH"),
        ]:
            with self.subTest(key=key), mock.patch.dict(os.environ, environment, clear=True):
                browser_type.reset_mock()
                browser, source = launch_chromium(browser_type)
                self.assertIs(browser, browser_type.launch.return_value)
                self.assertEqual(source, key)
                browser_type.launch.assert_called_once_with(executable_path=environment[key])

    def test_playwright_default_and_unrelated_failures(self):
        from runtime import launch_chromium

        with mock.patch.dict(os.environ, {}, clear=True), mock.patch("runtime.shutil.which") as which:
            browser_type = mock.Mock()
            self.assertEqual(launch_chromium(browser_type)[1], "playwright")
            browser_type.launch.assert_called_once_with()
            browser_type.launch.side_effect = RuntimeError("A browser process failed for another reason")
            with self.assertRaisesRegex(RuntimeError, "another reason"):
                launch_chromium(browser_type)
            which.assert_not_called()

    def test_system_order_and_unusable_candidates(self):
        from runtime import launch_chromium

        successful = object()
        browser_type = mock.Mock()
        browser_type.launch.side_effect = [
            RuntimeError("BrowserType.launch: Executable doesn't exist at /missing"),
            RuntimeError("A broken Chromium wrapper"), successful,
        ]
        with mock.patch.dict(os.environ, {}, clear=True), mock.patch(
            "runtime.shutil.which", side_effect=["/broken", None, "/chrome"]
        ) as which:
            self.assertEqual(launch_chromium(browser_type), (successful, "system:google-chrome"))
        self.assertEqual(which.call_args_list, [mock.call("chromium"), mock.call("chromium-browser"),
                                               mock.call("google-chrome")])
        self.assertEqual(browser_type.launch.call_args_list, [
            mock.call(), mock.call(executable_path="/broken"), mock.call(executable_path="/chrome")
        ])

    def test_missing_fallback_and_invalid_explicit_path(self):
        from runtime import launch_chromium

        browser_type = mock.Mock()
        browser_type.launch.side_effect = FileNotFoundError("Missing browser")
        with mock.patch.dict(os.environ, {}, clear=True), mock.patch(
            "runtime.shutil.which", return_value=None
        ) as which:
            with self.assertRaisesRegex(RuntimeError, "No usable Chromium"):
                launch_chromium(browser_type)
            self.assertEqual(which.call_args_list, [mock.call(x) for x in (
                "chromium", "chromium-browser", "google-chrome", "google-chrome-stable"
            )])
        with mock.patch.dict(os.environ, {"UX_CHROMIUM": "/wrong"}, clear=True), mock.patch(
            "runtime.shutil.which"
        ) as which:
            with self.assertRaises(FileNotFoundError):
                launch_chromium(browser_type)
            which.assert_not_called()


class StyleDirection(TestCase):
    def test_skill_size_links_and_style_schema(self):
        import re
        from styles import catalog

        index = catalog()
        skill_file = SKILL / "SKILL.md"
        self.assertLessEqual(skill_file.stat().st_size, 7500)
        main = skill_file.read_text(encoding="utf-8")
        frontmatter = main.split("---", 2)[1]
        self.assertEqual(re.findall(r"^([a-z-]+):", frontmatter, re.MULTILINE), ["name", "description"])
        self.assertIn("(references/styles.md)", main)
        self.assertIn("(references/review.md#parallel-role-contract)", main)
        self.assertTrue((SKILL / "LICENSE.txt").is_file())
        self.assertFalse((SKILL / "LICENSE").exists())
        families = index["families"]
        self.assertEqual(set(index), {"families", "domains", "feels"})
        self.assertEqual(len(families), 9)
        self.assertEqual(len(set(families.values())), 9)
        self.assertEqual(set(index["domains"].values()), set(families))
        self.assertIn("general", index["domains"])
        for matches in index["feels"].values():
            self.assertIn("default", matches)
            self.assertTrue(set(matches) <= {"default", *index["domains"]})
            self.assertTrue(set(matches.values()) <= set(families))

        guide = (SKILL / "references" / "styles.md").read_text(encoding="utf-8")
        entries = re.split(r"^### ([a-z-]+)\n", guide, flags=re.MULTILINE)
        self.assertEqual(set(entries[1::2]), set(families))
        self.assertEqual(len(entries[1::2]), len(families))
        fields = ["Best fit and avoid", "Layout and first view", "Typography and script",
                  "Surface and elevation", "Color roles", "Motion", "Pattern anchors", "Reject"]
        for name, body in zip(entries[1::2], entries[2::2]):
            with self.subTest(family=name):
                checks = re.findall(r"^\*\*([^*]+)\.\*\*\s+(\S[^\n]*)", body, flags=re.MULTILINE)
                self.assertEqual([key for key, _ in checks], fields)
                self.assertIn("360×640", dict(checks)["Layout and first view"])
                self.assertIn("reduced motion", dict(checks)["Motion"].lower().replace("-motion", " motion"))
                self.assertRegex(dict(checks)["Typography and script"], r"Persian")

    def test_gate_and_delegated_routing(self):
        from styles import route

        for scope in ("build", "replace"):
            self.assertEqual(route(scope)["mode"], "ask")
            self.assertEqual(route(scope, identity="locked")["mode"], "preserve")
            self.assertEqual(route(scope, identity="specified")["mode"], "specified")
        for scope in ("audit", "polish"):
            self.assertEqual(route(scope)["mode"], "preserve")
            self.assertIsNone(route(scope, pick=True)["family"])
        self.assertEqual(route("replace", "operations", pick=True)["family"], "operational-console")
        self.assertEqual(route("build", "persian-mobile", pick=True)["family"], "persian-mobile")
        self.assertEqual(route("replace", family="poster-led", feel="calm")["family"], "poster-led")
        self.assertEqual(route("replace", "operations", feel="precise")["family"], "operational-console")
        self.assertEqual(route("build", "adaptive-learning", feel="expressive")["family"], "adaptive-expressive")
        self.assertEqual(route("build", "launch", feel="expressive")["family"], "poster-led")
        answer = route("replace", "technical", density="compact", palette="mono", surface="flat")
        self.assertEqual(answer["family"], "precision-technical")
        self.assertEqual([answer[k] for k in ("density", "palette", "surface")], ["compact", "mono", "flat"])
        with self.assertRaises(ValueError):
            route("build", family="generic")

    def test_style_record_checks_current_brief_and_evidence(self):
        from copy import deepcopy
        from review import STYLE_EVIDENCE
        from styles import validate_brief

        brief = json.loads((ROOT / "examples" / "dispatch-style.json").read_text(encoding="utf-8"))
        validate_brief(brief)
        for invalid in [
            {**brief, "secondaryFamily": brief["primaryFamily"]},
            {**brief, "secondaryFamily": ["tactile-native", "poster-led"]},
            {**brief, "guardrails": ["repeat", "Repeat", " REPEAT "]},
            {**brief, "typographyAndScript": ""},
        ]:
            with self.assertRaises(ValueError):
                validate_brief(invalid)

        record = new_record(brief)
        record["subject"] = "Sample record for validator testing"
        for row in record["rows"] + [record["character"]]:
            row.update(status="PASS", evidence="Synthetic checker fixture")
        self.assertEqual(len(check(record, brief)), len(STYLE_EVIDENCE) + 3)
        observed = record["character"]["styleAlignment"]
        observed.update({key: "Synthetic observation" for key in STYLE_EVIDENCE})
        for guard in observed["guardrails"]:
            guard["evidence"] = "Synthetic guardrail observation"
        self.assertEqual(check(record, brief), [])
        wrong = deepcopy(record)
        wrong["character"]["styleAlignment"]["family"] = "poster-led"
        self.assertIn("Character review names a different style family", check(wrong, brief))
        wrong = deepcopy(record)
        wrong["character"]["styleAlignment"]["guardrails"].pop()
        self.assertTrue(check(wrong, brief))
        changed = {**brief, "domainFit": "A materially different audience"}
        self.assertTrue(check(record, changed))
        record.pop("styleDirection")
        record["character"].pop("styleAlignment")
        record["version"] = "2.1.0"
        self.assertEqual(check(record), [])
        self.assertTrue(check(record, brief))

    def test_adapter_is_canonical_and_outside_skill(self):
        from io import BytesIO
        from zipfile import ZipFile
        from package import ADAPTER, create, gpt_instructions, section

        prefix, payload, adapter = create()
        self.assertEqual((prefix, payload, adapter), create())
        content = adapter.decode("utf-8")
        questions = section((SKILL / "references" / "styles.md").read_text(encoding="utf-8"),
                            "Quick questions")
        self.assertIn(questions, content)
        self.assertIn("2.2.0", content)
        self.assertLessEqual(len(content), 8000)
        self.assertEqual(content, gpt_instructions(SKILL))
        self.assertFalse((SKILL / ADAPTER).exists())
        with ZipFile(BytesIO(payload)) as archive:
            self.assertEqual(archive.read(prefix + "/" + ADAPTER), adapter)
            self.assertEqual(archive.read(prefix + "/skills/ui-ux-super-orchestrator/LICENSE.txt"),
                             (SKILL / "LICENSE.txt").read_bytes())
            self.assertTrue(any(name.endswith("/browser_probe.js.txt") for name in archive.namelist()))
