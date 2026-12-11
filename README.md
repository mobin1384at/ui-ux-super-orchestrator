# UI/UX Super Orchestrator

**2.2.0** · An open Agent Skill for task-specific interfaces in English, Persian and other locales.

Ask a coding agent to improve an interface. It starts by finding the decision someone needs to make, keeps the controls that already work, and checks the result through the actual task. For a redesign it considers alternatives with different reading orders and mobile behavior. For an existing codebase it checks versions before suggesting API changes.

[راهنمای فارسی](docs/README.fa.md) · [Install](#install) · [Style library](skills/ui-ux-super-orchestrator/references/styles.md) · [Examples](#try-the-examples) · [Upgrade](docs/migration.md) · [Test evidence](docs/validation.md)

<table>
<tr><td width="29%"><img src="docs/entry.png" alt="Persian mobile example with a six-digit field, session information and one action"></td><td><img src="docs/dispatch.png" alt="A print shop compares pickup times and the selected proof on one screen"></td></tr>
<tr><td>Timed entry · RTL</td><td>Print queue · selected proof and time of pickup</td></tr>
</table>

These two offline examples use synthetic data. One keeps an urgent field and its action visible. The other gives a proofreader room to switch jobs without losing the pickup order.

## Install

Download or clone the project. From its root choose your host and an **existing** local project folder. Use Python 3.10+ or copy the folder manually. The core skill needs no runtime, API key or online service.

```sh
python3 tools/install.py --host codex --project /path/to/project --dry-run
python3 tools/install.py --host codex --project /path/to/project
```

On Windows use `py -3` and quote paths containing spaces. The installer copies only [the runtime folder](skills/ui-ux-super-orchestrator), verifies its SHA-256 inventory and refuses to replace a different installation by default. For a recognized prior version use `--upgrade` after reviewing local changes. A backup is kept outside the discovery directory. [Upgrade and rollback details](docs/migration.md).

| Host | Flag | Project directory containing the skill folder | Check |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `codex` | `.agents/skills/` | Invoke `$ui-ux-super-orchestrator` in the project |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` | `.claude/skills/` | Invoke `/ui-ux-super-orchestrator` |
| [Meta Muse Code](https://dev.meta.ai/docs/muse-code/extending) | `muse` | `.agents/skills/` | Look for the skill with `muse skills list` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `antigravity` | `.agents/skills/` | Check the workspace skill list and invoke the named skill |

For manual installation copy `skills/ui-ux-super-orchestrator/` intact into the appropriate directory above. The final path ends with `ui-ux-super-orchestrator/SKILL.md`. Three hosts can share one project copy. In projects shared with Claude Code, check for duplicate discovery in clients that read both locations. Keep one authoritative version. For other file-aware agents, point them to [SKILL.md](skills/ui-ux-super-orchestrator/SKILL.md) and enable relative resource access. Never grant extra permissions for a design review.

These locations were checked against the linked documentation. Local installation tests exercise copying and rollback. Actual activation depends on the host, its version and project policies.

For Gemini Web or a hosted skill uploader, use the skill directory with `SKILL.md` at its root. The repository ZIP includes project material for maintainers. See [hosted uploads](docs/release.md#hosted-skill-uploads) and the [Custom GPT adapter](docs/release.md#chatgpt-web-adapter).

## Ask for a task

> Review the checkout on a short phone. Keep the compact method selector if it works. Reproduce a rejected payment with a test fixture. Recommend the smallest useful change. Do not edit files.

> Turn this generic dashboard into a working dispatch screen. Preserve routes and filters. Choose the layout yourself and show how returning from a detail view behaves.

> رابط ورود آزمون را فارسی و راست‌به‌چپ بهبود بده. جای دکمه، نمایش خطا و بازگشت پس از قطع ارتباط را آزمایش کن. خودت جمع‌بندی کن چه چیزی تغییر کند.

The agent can audit, polish or build. A review can conclude that no material change is warranted. Full release reviews use a [64-row catalog](skills/ui-ux-super-orchestrator/assets/checks.json). Questions of taste stay separate from task failures.

For a new interface or structural redesign with open visual direction, expect one short style intake. Say “pick for me” to delegate. An existing brand or supplied reference guides the work directly. [Try the routes and style record](examples/style-intake.md).

## Try the examples

Open [entry.html](examples/entry.html) or [dispatch.html](examples/dispatch.html) locally. The first accepts any six supported digits and remembers entry for that tab when session storage is available. The second demonstrates selection and reversible completion. Neither uses a backend.

```sh
python3 tools/manifest.py
python3 skills/ui-ux-super-orchestrator/scripts/slop_audit.py examples --json
python3 -m unittest discover -s tests -v
```

For browser checks, use a trusted isolated environment. Install the optional Playwright dependency if needed. If you have compatible Chromium on PATH, the tool can use it after checking the default Playwright bundle. Run Playwright's Chromium install if neither exists.

```sh
python3 -m pip install -r requirements-browser.txt
python3 -m playwright install chromium
python3 skills/ui-ux-super-orchestrator/scripts/slop_audit.py examples/entry.html --browser --kept skills/ui-ux-super-orchestrator/assets/task.json --strict
python3 skills/ui-ux-super-orchestrator/scripts/slop_audit.py examples/dispatch.html --browser --kept examples/dispatch.json --strict
UX_BROWSER_TESTS=1 python3 -m unittest discover -s tests -v
```

On PowerShell set `$env:UX_BROWSER_TESTS = "1"` before running the test command. Use `--compare prior.html` for similarity leads. Adding `--browser` executes both files. Use trusted self-contained pages only. Run the project's actual harness for server-backed apps. See [probe scope and contract syntax](skills/ui-ux-super-orchestrator/references/probes.md).

## Project map

- [Core workflow](skills/ui-ux-super-orchestrator/SKILL.md) and [decision template](skills/ui-ux-super-orchestrator/assets/DESIGN-template.md)
- [Art direction](skills/ui-ux-super-orchestrator/references/direction.md), [state and motion](skills/ui-ux-super-orchestrator/references/interaction.md), [localization](skills/ui-ux-super-orchestrator/references/language.md) and [version-aware implementation](skills/ui-ux-super-orchestrator/references/implementation.md)
- [Contributing](CONTRIBUTING.md), [reporting sensitive issues](SECURITY.md), [release guide](docs/release.md) and [change history](CHANGELOG.md)

## License

Original contributions use [MIT](LICENSE). Retain the [upstream notices and scope](NOTICE.md), including the separate MIT and CC BY 4.0 credits. No vendor endorsement is implied.
