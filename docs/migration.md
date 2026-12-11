# Upgrade to 2.2.0

The canonical name remains `ui-ux-super-orchestrator`. Replace the entire skill folder. Mixing references or scripts across versions can route an agent to the wrong workflow. Preserve your project's code, tests, `DESIGN.md` and baseline inventory. Upgrade instructions never patch the target application.

## Project installation and rollback

1. Review the differences in [the change history](../CHANGELOG.md). Close concurrent installs and editing processes for the same folder.
2. Run `python3 tools/install.py --host <host> --project <path> --dry-run --upgrade`. Check the printed path and the agent's other discovery locations.
3. Repeat without `--dry-run`. The installer stages a complete copy, checks its inventory, backs up a different recognized version and verifies the installed bytes. A new identical copy returns unchanged.
4. Before rollback, keep a copy of any local work you wish to retain. Move the new folder outside the discovery tree. Move the recorded backup folder into its original location. Reopen the skill list and check the title and version in `SKILL.md`. Keep only one discoverable copy per host where possible.

Replace any previous GPT adapter with the generated `GPT_CUSTOM_INSTRUCTIONS.md`. For a file-aware host without native skills, instruct it to read the new `SKILL.md` and follow its relative links.

## From 2.1.0

- Keep existing task contracts and 2.1.0 review records. When designing with a new style direction, create a 2.2.0 review record with `--style-brief`. Link the same file during validation so a stale brief is detected.
- The browser report adds a `source` field. `UX_CHROMIUM` and `CHROMIUM_PATH` still take precedence. The default Playwright executable and existing system installations are checked in order when those variables are unset.
- Replace the whole skill directory to adopt `LICENSE.txt` and `scripts/browser_probe.js.txt`. If automating against the distribution, retain the root `LICENSE` and take installer hashes from the new manifest.

## From 2.0.0

| 2.0 integration | 2.1 behavior | What to do |
| --- | --- | --- |
| `slop_audit.py <target> --json` | Standard library CLI. Diagnostic JSON by default. | Remove BeautifulSoup from scanner-only setup. Use current `coverage` and `runtimeStatus`. |
| `heuristicSlopScore` and aggregate cleanliness | Removed. Separate source lead, rendered sample, contract failure and missing proof. | Replace numeric approval with an evidence review. |
| `--browser` over source directories | Inline standalone HTML only. Subresource blocks and unavailable coverage are explicit. | Use the project harness for built routes. Run relevant fixtures separately. |
| `--kept` and optional element role/minimum sizes | Same flag. Requires a valid data-only contract. Measures optional fields. Aggregates per file and per viewport. | Give every id one selector. Use `--fragment` for route setup and explicit screen journeys for behavior. |
| `requiresHandler` | Requires a positive `expectedActionAttr` transition for the legacy hook. | Prefer an observable outcome in a journey. |
| `no_premature_success` | Legacy marker check only. Missing marker fails. | Add a pending, rejected, retry and acknowledgement journey against visible UI. |
| Informal `exceptions` or prose transition | Rejected. | Define a replacement contract and document the authorized change. |
| Optional MCP samples | Removed from the release. | Use existing approved project tools if necessary. No server is required. |

Copy viewers, summaries, audit rules and screenshots are evidence aids. Use full-page testing for real products, with the correct role, fixture, device and backend.
