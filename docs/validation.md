# Local verification for 2.2.0

The base archive was verified against SHA-256 `4ff0206085810e789858ecaed46e573b506889c5e94f5c09d04abc6d6909b2cd`. Its original 29 tests passed. The 2.2.0 test suite passed 37 tests on Linux, with Python 3.12.16, Playwright 1.62.0 and Chromium 143.0.7499.0.

| Area | Evidence |
| --- | --- |
| Existing behavior | All 29 original cases pass. Coverage includes the 64-row catalog, failure paths, strict statuses, RTL and mobile interactions, route comparison and installation rollback. |
| Browser selection | The mocked tests cover both explicit variables, the Playwright default, unrelated launch errors, the four PATH names in order, unusable candidates and missing browser. The live dispatch fixture ran at 360×640 and 1280×800 with both overrides unset. The report recorded `system:chromium`, combined coverage, four passing contract checks and no unverified checks. A local PATH fixture provided the existing binary. |
| Style routing | Under open identity a build and a structural replacement ask. Audit, polish, a specified or locked identity and delegation bypass the questionnaire. Nine families have eight validated guidance fields, with a 360×640 layout and reduced-motion plan per family. |
| Style evidence | A styled review requires observations tied to the current direction, four alignment fields and all three guardrails. Tests reject incomplete evidence, stale direction and mismatched family, and keep older review records usable. |
| Package | Manifest verifies 24 skill files. The main skill file is 7,089 bytes. A parsed copy of the generated adapter matches the canonical intake questions shipped outside the skill tree. Release packaging is repeatable. |
| Host coverage | Project-scoped copy and rollback checks cover Codex, Claude Code, Meta Muse Code and Antigravity. Use of hosted uploads, the Custom GPT editor and remote CI remains to be verified in those services. |

## Repeat

Run from the extracted project root.

```sh
python3 tools/manifest.py
python3 -m unittest discover -s tests -v
UX_BROWSER_TESTS=1 python3 -m unittest discover -s tests -v
python3 skills/ui-ux-super-orchestrator/scripts/slop_audit.py examples/dispatch.html --browser --kept examples/dispatch.json --strict --viewports 360x640,1280x800
python3 tools/package.py --output dist
```

Browser tests require the optional Playwright dependency and a compatible Chromium executable. To exercise automatic discovery, leave `UX_CHROMIUM` and `CHROMIUM_PATH` unset and make the desired browser available on PATH. See [probe instructions](../skills/ui-ux-super-orchestrator/references/probes.md) and [style route examples](../examples/style-intake.md).
