# Executable checks

Use the project's real harness for applications with a server or imported files. The optional tools here inspect local source and trusted self-contained HTML. No target dependencies are installed or shell hooks run. Browser mode executes target JavaScript. Review it first and use an isolated environment for unfamiliar code. Request interception is a testing aid, not a security boundary.

## Commands from the installed skill directory

```sh
python3 scripts/slop_audit.py path/to/source --json
python3 scripts/slop_audit.py page.html --compare prior.html
python3 scripts/slop_audit.py page.html --browser --viewports 360x640,1280x800
python3 scripts/slop_audit.py page.html --browser --fragment dest=entry --kept task.json --strict
```

Use Python 3.10+ for scripts. Browser mode additionally uses Playwright for Python (1.48 or later) and Chromium. Browser resolution uses `UX_CHROMIUM`, `CHROMIUM_PATH`, then the default Playwright binary. If the default executable is missing, try `chromium`, `chromium-browser`, `google-chrome` and `google-chrome-stable` on PATH in that order. Use an explicit trusted binary when needed. Check `browser.source` in the report. Each browser page is fulfilled at a synthetic HTTPS address. Network subresources and WebSockets are blocked. Inline fixture dependencies and keep credentials, live codes and personal data out of inputs and reports.

- Source mode handles HTML, CSS and a small set of JavaScript, TypeScript and component-file patterns. Template languages receive legacy-API hints only. No framework execution, bundling, cascade resolution or comprehensive parsing. Skip nested hidden entries, symlinks, dependency folders and minified files. Limit scope to 400 files, 4 MiB each and 32 MiB total.
- `--compare` compares the ordered semantic elements in two HTML sources with at least five such elements. A match is a lead. With `--browser`, both trusted pages execute separately. Compare rendered landmarks at matching sizes, including client-generated content. Capture up to 48 roles in the first 2.5 viewport heights. Each tuple contains the role then left, top, width and height in eighths of the corresponding viewport dimension. Flag exact repeated sequences with at least five landmarks. A difference can come from wrapping or incidental movement. This test cannot measure originality. Inspect both screens in context.
- `--browser` samples geometry, simple foreground/background pairs, controls, tagged cues and reduced motion. Default views include 320×568, 360×640, 379/380/381×800, 390×844, 768×900 and 1280×800. Pass custom widths for other breakpoints. A repeated `data-cue` needs unique scoping. Use the contract to catch cues absent at all sizes. Inspect actual clipping and compositing manually. Touch emulation at desktop width is not a physical device or mouse-only review.
- `--kept` applies one JSON contract to **each** HTML file. Run unrelated routes separately. See [task example](../assets/task.json). Choose only relevant constraints. Include each desired task and expected outcome. Every journey starts in a fresh context at each requested size. Each control is measured before scrolling. The optional hash sets an initial route, separate from an end-to-end path.
- `--strict` exits 1 for P0/P1 findings when requested sampling is complete. Missing requested evidence, unsupported input or invalid configuration returns 2. Otherwise exit is 0. Without strict, findings and coverage gaps live in JSON and input errors still return 2. Static-only work reports runtime UNVERIFIED. A zero exit never certifies a product.

## Contract grammar

Use `version` 2.1.0, unique string IDs, CSS selectors matching exactly one element and one or more nonempty groups. Unknown fields and unsupported transitions are errors. No executable snippets, shell commands or arbitrary exceptions.

- `controls` checks visible existence with optional role, minWidthPx, minHeightPx and firstView. The latter checks complete bounds and five hit points. Reserve it for an urgent, directly clickable control. It does not measure keyboard obstruction. For backwards compatibility a requiresHandler control must have an expectedActionAttr, verified against a change in body data-last-action.
- `visualCues` checks a unique selector at each mustBeVisibleAt width (default 320/379/380/381/768). Extra cue widths use 800px height. Include only essential cues visible initially. Use a journey for conditional states.
- `journeys` contains an id and steps. Finish with an assertion. Each step has op and selector except reload and keys. Use keys with a Playwright key value for real traversal, then assert focused. Use click or tap, fill with value, press with a Playwright key value on the already focused control, or reload. Use visible, hidden (present but hidden), absent, checked, focused, inView, text (visible text contains value), value (exact input), attribute (key and value), or snapshot and stable with the same selector and key. Stable compares document x/y against the snapshot with tolerance in CSS pixels, default 1. Steps use short waits. Assert async results before taking measurements. A fill does not establish real paste support.
- Legacy stateTransitions accepts type no_premature_success only with a selector explicitly bearing data-premature-success=false. This checks the old marker alone. Test visible pending, rejection, retry and acknowledgement separately using controlled fixtures. Migrate prose-only routes or exception records to executable journeys or the project's own tests.

Findings are source leads, sampled observations or contract failures. Inspect `keptReport.checks` for failed step numbers and geometry. Gaps prevent a clean aggregate. Parts of complex pages, unvisited states, semantics, accessible names, keyboard traversal, OS settings, real network behavior and field metrics always require separate verification.
