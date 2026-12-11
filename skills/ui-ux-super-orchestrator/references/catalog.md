# Portable review record

Use [the catalog](../assets/checks.json) for the complete reference. The 40 Studio IDs and 24 Rastav entries are review prompts with verification actions. Day 14 is absent in the supplied list. Do not infer its content. These rows require judgment. Individual machine checks cover only part of the evidence.

## How to review

- Preserve the user's fixed choices. Choose the relevant passes in this order when practical. Inspect grouping, color, icons, copy, typography, task order, small geometry, visual assets and interactive feedback. For full reviews cover all nine. If installed, consult the local Anti-Slop Studio UI, delivery and evidence references. In its absence use this catalog and say which path supplied the review.
- Summarize four blocks. **Integrity** covers data, usability, accessibility and operation. **Intent** covers visual treatment. **Character** is a separate screen-level decision about identity, rhythm, energy, motion, density, hierarchy and whether another product could use the same screen unchanged. **Craft** connects components and choices to the brief. Character is a qualitative pass across the other rows.
- For public commerce only, inspect discoverability of public product facts, canonical pages, structured data and approved crawling policy when relevant. Do not change crawler access or expose a private route. Check mobile menu, failed actions and interrupted journeys first. Use matched variants for comparison. Never turn a dated market anecdote into a budget.
- For a complete trace, use `python3 <skill>/scripts/review.py init > review.json` in a new location when a file is requested. Fill each row and the character conclusion. Record concrete evidence, e.g. route, state, viewport, control and observed result or test name. Explain exclusions. Run `python3 <skill>/scripts/review.py check review.json`. Bad IDs, duplicates, missing evidence, blocked and unverified work prevent a clean review. A well-formed self-report cannot establish truth by itself.
- When a new style was selected, use `--style-brief style.json` with both commands. Follow the [brief fields](styles.md#style-direction-brief). For a JSON example, see the distribution's `examples/dispatch-style.json`. Describe the actual layout and first view, color roles, script, motion and each guardrail in `character.styleAlignment`. The checker ties the review to the current brief and detects omissions or a different family. Review the screen to decide whether each observation supports a passing result.

## Examples of evidence

| Status | Evidence |
| --- | --- |
| PASS | Entry at 360×640, invalid paste followed by submit kept focus on the field and left the button stationary. |
| BLOCKED | On the invoice route, a pinned footer covered the confirmation action at 320×568. |
| UNVERIFIED | Static mock supplied. No browser focus path or actual submission endpoint was available. |
| N/A | The settings page has no gallery or automatic slide advance. |

These examples are illustrative. Only attach observations from the actual work.
