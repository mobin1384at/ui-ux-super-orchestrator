# Interaction, cues and motion

## State means something

Draw the actual state transition from the source. Mark who can assert each state. Design a visible, programmatic and recoverable response at the point of action.

| State | Useful sign and copy | Required check |
| --- | --- | --- |
| Choice | Native checked radio, border and selection text when helpful | Space and arrows work. Neutral emphasis conveys selection without correctness. |
| Self-assessment | Simple check with “I know this” and repeat arrow with “Review again” | Check belongs to the user's own action. Both survive at narrow widths. |
| Local only | Device or draft label with “Saved on this device” only if durable | Reload offline to verify the claim. |
| Pending | Static progress sign and “Sending…” near the action | Keep the rest usable. Block duplicate side effects and announce once. |
| Acknowledged | Quiet check plus “Saved” after acknowledgement of the latest version | Ignore stale replies. Saving an answer says nothing about accuracy. |
| Failed or interrupted | Warning, consequence and retry | Preserve input or describe its loss. Retry safely and handle timeout. |
| Complete | Proportional completion mark plus outcome, receipt or next action | Refresh gives the same receipt. Submission, grading and release can occur separately. |
| Cancel, close, delete | Separate labels and recognizable symbols for each meaning | Escape dismisses a dismissible dialog. Cancel restores the opener. Destructive confirmation names the object. |

Keep a consistent icon family, stroke and optical size. Give an icon-only button an accessible name. Hide redundant SVG from assistive technology while keeping it visible. Use text or shape alongside color. Scale or reflow the row before removing meaning. Avoid a generic celebration overlay when a durable inline confirmation suffices.

## Common flows

- Present two to four short, mutually exclusive options as full-label native radios in a named group. Keep labels, prices, limits and tradeoffs aligned. Let richer choices use more room when needed. Avoid hiding cheap comparisons in a dropdown. A compact row can have a generous hit box.
- Reserve normal feedback space near its control. Label persistently, explain disabled conditions without hover, allow paste and autofill. Validate at an appropriate boundary. On failure preserve all valid values, link the error, focus the first repair, and remove stale errors after correction. Let unusually long translations reflow.
- Distinguish initial loading, no data, no matches, unavailable access and failure. Each gets its own next action. Restore filter, order, scroll and focus on return. On a rapid change discard obsolete results. Keep previous data visibly marked if it remains.
- Preserve time and ownership across interruption. Reconcile with authority before showing completion or reopening a timed step. Never pause an authoritative deadline to reduce animation. Keep demo controls separate. For public displays use a distinct projection route that excludes private data from the render tree.
- Offer undo when the action can be reversed exactly. For irreversible work show consequences and a safe exit. Check double activation, delayed response, rejection, retry and late success. Avoid remote writes without explicit authorization.

## Tactile feedback with a cause

A color or border change on press is often enough. Use instant feedback on repeated controls. Keep the actual hit area stationary. If scale adds clarity, transform an inner layer only. Avoid persistent motion beside reading or timed decisions.

For a genuine moving object, preserve position and velocity when interrupted. A simple spring obeys `a = (-k * (x - target) - c * velocity) / mass`. With unit mass, start at `k = 196` and `c = 28` for critical damping. Tune to the interface. Clamp long frame deltas, substep if needed, stop at rest, and test reversal mid-flight. Transform and opacity are useful budgets, not proof of performance.

Use Pointer Events with cancellation, lost capture and a keyboard or single-tap alternative to dragging. Keep native scrolling. Limit expressive pointer effects to a justified fine-pointer context. Respect reduced motion by removing spatial travel and loops, preserve state changes, and test forced colors and reduced transparency. Never delay the action for an animation.
