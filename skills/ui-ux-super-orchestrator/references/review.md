# Verification and comparison

## Parallel role contract

| Role | Responsibility | Context | Write ownership |
| --- | --- | --- | --- |
| Auditor & Baseline | Reproduce current flows, capture comparable evidence and classify keep/polish/replace. | Target app, this guide and [probes](probes.md). | Read-only. |
| Style & Direction Architect | Run intake if eligible, prepare the brief and choose from two structural concepts. | User goal, baseline constraints, [styles](styles.md) and [direction](direction.md). | Working note or established design record. |
| Owning-File Implementer | Build the agreed concept, including controls, motion and locale. | Selected brief, [interaction](interaction.md), [language](language.md) and [implementation](implementation.md). | One writer per owning file. |
| Runtime & Regression QA | Exercise the changed flow, compare matched renders and check applicable probes and catalog evidence. | Changed build, baseline, brief, [catalog](catalog.md) and [probes](probes.md). | Verification report. |

When authorized and supported, run independent baseline and product research in parallel. Wait for constraints before finalizing direction and for the selected direction before editing. One integrator resolves shared files and checks the combined result. Work through the same four phases and gates on hosts with one agent.

## Start with risk

Follow the shortest real route from a normal start, using synthetic data and ordinary controls. Record route, role, viewport, theme, starting data, sequence, observed result and risk. Repeat once for a recoverable failure. Note what changed and what survived. Confirm the actual result at the destination. Record helper-state setup separately. A skipped browser check is unknown.

| Priority | Decision |
| --- | --- |
| P0 | Stop release for data loss, privacy exposure, falsely confirmed completion or an inaccessible essential task. Reproduce with the actual control. |
| P1 | Resolve material friction such as a hidden urgent action, lost context, blocked keyboard path or repeated wrong turn. Describe the impact. |
| P2 | Polish craft, dead space or inconsistent rhythm after checking hierarchy. Treat taste as preference. |

Grade in context. Scanner labels aid triage. A small inline link may have a target-size exception. A hidden decorative symbol is not a lost essential cue. A long article may legitimately put an action after its content.

## Inspect what people encounter

1. Match route and data across variants. Use a short phone such as 360×640, 390×844, desktop around 1280×800, 320px reflow and each changed breakpoint just below, at and above. Include 379/380/381 for compact cue regressions. Test keyboard-open height separately. Check sticky occlusion, actual hit area and scrolling. An above-fold rule is opt-in for a task with urgency.
2. Record the top and bottom of a time-sensitive action relative to the usable view. Check whether a person can see and hit it before scrolling. Keep the decision, label and action together where possible. On error measure the action's document position before and after layout settles. A 1 CSS pixel target is a local stability budget. Long translations, zoom and legibility outrank it.
3. Test keyboard traversal in both directions. Check visible focus, accessible names, headings, landmark order, labels, descriptions, live status announcements and error association. Exercise real focus after DOM replacement, dialogs, navigation and retry. Test device, assistive tech and themes when available. Never infer screen-reader output from a screenshot.
4. Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) in context. Check 4.5:1 normal text, 3:1 large text (18pt or 14pt bold), and 3:1 required non-text information with applicable exceptions. Evaluate composite colors against the weakest background. Aim for 44px key targets and 48px mobile icon hit areas. Distinguish the AA 24×24 CSS px criterion and its spacing and other exceptions. Check 200% text resize, 320px reflow, dragging alternatives, forced colors and reduced motion.
5. Test data changes. Include no records, no matches, pending, stale success, failure and recovery. Try double activation, reload and interruption at high-risk steps. Check actual build, errors, permission boundaries and visible completion. Refresh through the browser after forward navigation. Verify that the restored state, displayed route and URL agree. Test sample codes against every simulated rotation so no valid value doubles as a hint. For timed flows verify real progression independently of a simulated clock.
6. If all you have is source or still imagery, report only what it supports. Label missing browser, backend, device, field telemetry or user research. A prototype can demonstrate a flow without establishing production reliability.

## Compare without asking the owner to score every screen

- For a styled build or replacement, compare the rendered hierarchy and first task, palette, script, surfaces and motion against the chosen brief. Walk through each guardrail. Include concrete observations in the character review and use the current brief when validating the record.
- Fix the same task, data, viewport, locale, zoom, clock, connection and feature scope. Start again from clean state for each variant. Compare direct screens separately from normal entry. Keep test panels out of measured space. Inspect embedded and standalone if the preview wraps the app.
- Use stable labels and matched frames. If masking versions, lock a pair per comparison, bind annotations to route and actual state and reveal once. Match visible destinations after navigation. A scenario shortcut must never silently change the screen under an old label.
- State the best choice per task. Attach one useful metric or observation, such as extra scroll before entry, avoidable decisions, lost focus or retry cost. Explain counterevidence and select a combined design if justified. Use “inconclusive” when evidence is insufficient. Do not infer preference, time savings or causality from density or screenshots.
- Lead with a release recommendation and up to three actions. Include optional evidence for specialists. A long matrix belongs outside the main response. On a positive audit, say what worked.
