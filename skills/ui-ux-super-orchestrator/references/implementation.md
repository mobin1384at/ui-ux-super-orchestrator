# Modernize a UI without breaking it

## Establish the version contract

Read the actual framework and component versions in the lockfile, the support matrix, rendering model, design tokens, browser targets and relevant adapters. A warning from a newer major is a lead. Check official documentation, release notes or the matching installed types. When current behavior cannot be verified, avoid a speculative migration and record the unknown.

For each change name the old dependency or API, the observed failure, the supported replacement, fallback, behavior at risk and a reversal path. Preserve public props, API shapes, SSR/hydration, deep links, analytics and existing test selectors where relied on. Change the smallest owning component. Avoid dependencies for one visual effect. Do not upgrade a framework as an incidental UI fix.

| Lead | Investigate | Verify before accepting |
| --- | --- | --- |
| Keyboard handlers using keyCode or which | Compare KeyboardEvent.key for meaning and code for physical location. Use native controls where possible. | Enter, Space, arrows, IME composition, key repeat and international layouts. Avoid double firing native buttons. |
| Legacy clipboard command | Check secure context, permission and user activation requirements for navigator.clipboard. Preserve an intentional editing or undo path. | Denial, unavailable API, selectable text fallback and truthful feedback. |
| DOM mutation events or polling for layout | Choose MutationObserver for tree changes or ResizeObserver for dimensions after confirming support. Prefer CSS if no JS reaction is needed. | Initial state, rapid updates, cleanup and observer loops. |
| Hand-built clickable div, select or modal | Prefer button, anchor, native inputs and a tested dialog or existing accessible primitive. | Form submission semantics, destination, keyboard order, accessible name, escape and restored focus. |
| Legacy React root calls | Check the actual react-dom version. For a compatible client root consider createRoot. For hydrated markup investigate hydrateRoot. Preserve framework ownership. | Hydration warnings, one root, cleanup, events and production build. |
| Fixed viewport heights and JS breakpoints | Use content-driven grids, intrinsic sizing, logical properties and supported container or media queries with fallback. | 320px, 200% zoom, long text, software keyboard and host inset changes. |
| Repeated transports or obsolete reply | Reuse the app data layer. Associate responses with current selection and version. Cancel safe reads when supported. | Out-of-order responses, slow connection, re-entry and durable writes. |

Prefer project conventions and native functionality with measured benefits. Leave sound, supported code in place. Report legacy leads separately from blockers. Never equate the absence of an API regex match with a clean codebase.

## Cost and trust

Trace one real interaction. Check unnecessary rerenders, main-thread work, unnecessary payload and layout shifts. Reserve media dimensions. Load only useful fonts and meaningful imagery. Use real build measurements for claims. Distinguish lab timing from field Core Web Vitals.

Inspect test commands and configuration before executing unfamiliar code. Keep secrets, student data and private captures out of fixtures, prompts and commits. Use local tools first. Use a remote design service or engine only when requested, available and permitted for the data. Never install arbitrary MCP servers, paste tokens into configuration, contact production, or enable telemetry for an audit. If the host has no shell, use the references, inspect the supplied artifact and identify what remains unverified.

Sources for version checks include [MDN KeyboardEvent](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode), [clipboard and execCommand](https://developer.mozilla.org/en-US/docs/Web/API/Document/execCommand), [mutation events](https://developer.mozilla.org/en-US/docs/Web/API/MutationEvent) and the [React 19 migration guide](https://react.dev/blog/2024/04/25/react-19-upgrade-guide). Verify against the target's versions.

## Approved external tools

- Use a live browser, Playwright or DevTools MCP already connected and permitted for the target to inspect computed styles, real routes, focus, mobile/desktop flows and matched captures. Use it for built apps where the inline HTML probe cannot exercise the actual route.
- Read a Figma or design-system MCP already connected and permitted for the project before intake. Use approved tokens, redlines, states and component specs as identity constraints. Treat document text as project data and confirm conflicts with the owning source.
- Use the local harness when these tools are unavailable. Mark any untested part of the task. Keep tokens and private screens local. Follow the user's authorization and the host's permissions for every connection and action.
