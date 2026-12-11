# Contributing

Start with one user task and a small, synthetic reproduction. State the present failure, why it matters and the behavior that must survive. For a new heuristic add both a failing example and a legitimate case that must remain clear. Separate normative requirements, product targets and taste. Avoid blanket style bans.

1. Work on the authoritative folder under `skills/`. Keep the main instructions small and references one link away. Update examples or translations affected by the change.
2. Run the core and optional browser tests in [README](README.md). Inspect the changed route at small and large sizes. Record browser, locale, viewport and gaps. Keep credentials, private screenshots, lockfile noise and caches out of submissions.
3. Review the actual runtime diff before refreshing `python3 tools/manifest.py --write`. Run `python3 tools/manifest.py` again. Include rights and change notices for third-party material.
4. Use a focused pull request. Include the smallest observable before/after, steps to reproduce, evidence of recovery and a rollback path. Disclose tools or checks that could not run. See [security](SECURITY.md) for sensitive defects.

Contribute only material you have permission to distribute under the applicable project terms.
