# Style direction and pattern library

Read the intake once for an open visual direction. Read only the selected family for implementation. Use the nine entries as starting points. Product tasks, accessibility, provided identity and component constraints govern each choice.

## Intake gate

1. Classify the work after inspecting the product. A new interface is **build**. A redesign is **replace** here only if it changes structure, task order or navigation. Skip style questions for audits and bounded polish, including a request to update one existing component.
2. Check user-supplied aesthetic, examples and the governing design system. If the direction is specific, use it. If a locked design record, approved brand or established token system governs the work, preserve it. Escalate a genuine conflict only if it materially affects the requested scope. A generic “make it modern” leaves the direction open.
3. When the user delegates the choice, use the task and domain to select a family and state the choice up front. Otherwise ask the brief questions below together only for a build or structural replace with open direction. Keep reading routes and representative content while answers are pending. Do not re-ask answered questions. If interaction is unavailable or the user skips the questions, state the domain-based choice and proceed.

## Quick questions

Ask in the user's language with a grouped choice tool or a short numbered prompt. Use plain labels and accept “pick for me” (Persian «خودت انتخاب کن») at any point.

1. Feel. Calm like a publication, precise like a work tool, clear like a phone app, warm and approachable, or bold and brand-led?
2. Density. Airy and focused, balanced, or many items visible at once?
3. Color. Light like paper, monochrome with one accent, soft brand tint, dark-first, or both light and dark?
4. Feedback. Crisp and flat, gently layered, or responsive with a subtle spring?
5. Reference, optional. Any app or site whose feel you like? Say which part. Skip when useful preferences are already known.

## Route selections

Classify the dominant task, including the cost of an error. In a mixed product use the urgent or most frequent task on the changed surface. Use the [route index](../assets/styles.json) and the grid below. The optional stdlib helper `python3 <skill>/scripts/styles.py --help` applies the same rules to normalized choices. It does not interpret prose, inspect a repository or decide whether a request authorizes a brand change.

| Task or domain when delegated | Default family ID |
| --- | --- |
| Frequent phone utility or mini-app | `tactile-native` |
| Guided interactive learning across devices | `adaptive-expressive` |
| Developer or analyst performing repeated command-driven work | `precision-technical` |
| Approval, booking, payments, structured admin or unspecified general product | `structured-commerce` |
| Long-form reading, publication, portfolio or documentation | `swiss-editorial` |
| Coaching, check-in, wellness, supportive personal finance | `warm-humanist` |
| Deadline-driven queue, inventory, clinical handoff, exam operations | `operational-console` |
| Brand introduction, event or launch story | `poster-led` |
| Persian-first mobile browsing, learning or local commerce | `persian-mobile` |

A named style or reference outranks the open-direction defaults. Pick the closest family as a craft reference and keep the requested identity. For answers from the intake, map the feel to its entry in `feels` in the route index. Use its domain-specific match if present, then its default. With no feel answer, use the domain default. Color and motion adjust tokens within the family. Density adjusts grouping and what remains visible. When two task domains apply, prefer the one with greater time or recovery cost. For a timed Persian exam proctor, choose operational-console and apply Persian reading and input behavior regardless of family. For a public Persian study library, persian-mobile is appropriate. Do not auto-mix families.

## Style Direction Brief

- **Chosen family**. One primary ID and at most one distinct secondary modifier with a job, such as editorial heading rhythm. State its purpose separately.
- **Domain fit**. One sentence tied to a person, action and cost of friction.
- **Polarity and tokens**. Canvas, surface, primary/secondary ink, accent and semantic states. Check 4.5:1 normal text, 3:1 eligible large text and applicable non-text contrast.
- **Typography and script**. Use available licensed families, script-specific sizing, fallbacks, numeral behavior and RTL where relevant.
- **Surfaces and motion**. Record border/elevation, press and enter/exit behavior, and a reduced-motion equivalent.
- **Three guardrails**. Name three visible or testable failures the design avoids.

Lock the brief in a working note or the established design record. Then use [direction](direction.md) to sketch and compare two structural concepts within the selected family. Hold content, data and task fixed. When a reference is an existing proprietary screen, derive ergonomics and change the composition, text and assets. Use approved product marks and imagery only. `--compare` on trusted HTML is a lead for a human comparison, alongside reading order, task sequence and geometry. It cannot verify originality, rights ownership or visual equivalence.

## Shared checks for every family

At **360×640**, verify the urgent task at rest, with sticky controls, and with the software keyboard when available. Apply `firstView` to time-sensitive controls with a task reason. Reflow at 320 CSS px and zoom where applicable. Pair visible status text and a shape or icon with color. Preserve natural script shaping and ensure a visible keyboard focus indicator. Test actual foreground/background combinations through states. Every motion default below is a starting budget. On `prefers-reduced-motion`, remove spatial travel, parallax and indefinite loops. Keep state changes and direct interaction responsive. Avoid autoplay or flashing. A static design can be an appropriate choice.

## 1. Tactile Native Clarity

### tactile-native

**Best fit and avoid.** Short repeated phone tasks, utilities and consumer mini-apps. Use a denser family for concurrent data comparison and dispatch.

**Layout and first view.** Put the current object and action at the end of a short natural reading sequence. Keep navigation location consistent. At 360×640 collapse a desktop detail pane to one sheet launched from its original row. Keep the primary action and its context together without covering input when the keyboard opens.

**Typography and script.** Use platform system sans and a separate Persian face such as Vazirmatn with shaping and 1.8 body line height. Start 16px body, 20–24px section headings and semibold action labels. Use tabular digits for timers without squeezing code.

**Surface and elevation.** Define one canvas and one raised surface for the focused sheet. Use hairlines between equivalent controls and a restrained shadow under a movable layer. Keep the press hitbox unchanged.

**Color roles.** Use opaque canvas and surface, distinct strong and secondary ink, and one action accent. Reserve green, amber and red for explicit states with labels. Measure contrast when materials sit over imagery.

**Motion.** Press updates on contact with border or opacity feedback. Default to roughly 160–220ms for a sheet or drill-in and 120–160ms for exit. A short spring may communicate a physical surface. Remove spatial motion in reduced-motion mode and keep immediate state feedback.

**Pattern anchors.** Use the distinction between navigation, sheets and in-place updates described by [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/). Use the HIG [motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion) to make a transition explain where a view came from.

**Reject.** Blurred low-contrast chrome over moving content. Decorative spring effects that delay commit. A sticky action over the last form field.

## 2. Adaptive Expressive Surfaces

### adaptive-expressive

**Best fit and avoid.** Learning paths, cross-platform consumer flows and guided setup. Avoid shape-heavy hierarchy for alert handling or rows dominated by numbers.

**Layout and first view.** Give each task step one emphasized area and show progress by a meaningful label. At 360×640 convert a split lesson view to a stacked question and response, with the active control above optional explanatory material. Keep back navigation visible.

**Typography and script.** Use a flexible sans with a readable 16px+ body. Use a distinct but limited display weight for the active step. Pair Persian with Estedad or Vazirmatn and calm their line-height independently. Keep code and Latin identifiers isolated.

**Surface and elevation.** Use tonal separation for layers. Use recognizably different shapes only for different purpose, such as sheet versus selection row. Put state layers on the actual control and retain its external boundaries.

**Color roles.** Assign surface, on-surface, container and content pairs. Test brand-tinted and disabled states independently. Keep the main action unique, with semantic colors used only for states backed by copy.

**Motion.** Use a 180–240ms enter and 140–180ms exit where task continuity benefits. The pressed or selected layer changes immediately. Replace shared-element travel with a direct swap or short opacity change under reduced motion.

**Pattern anchors.** Borrow semantic role pairs, window-size adaptation and clearly differentiated component emphasis from the [Android Material 3 guidance](https://developer.android.com/develop/ui/compose/designsystems/material3). Confirm which expressive components the installed version supports.

**Reject.** Pastel text on a low-contrast pastel state. Pills around every object regardless of role. A celebratory reveal during an urgent task or recovery.

## 3. Precision Technical Tooling

### precision-technical

**Best fit and avoid.** Developer tools, analytics and keyboard-oriented workspaces. Choose another family for guided onboarding where shortcuts and dense controls obscure the next step.

**Layout and first view.** Keep filter, work object and current selection visible. Use a results-and-inspector relationship, or a diagnostic timeline where chronology matters. At 360×640 show compact rows with a clear detail affordance and restore location on return.

**Typography and script.** Use Geist or a project sans for readable 14–16px dense text, tabular numerals for measures, and mono only for IDs, logs or code. Use a legible Persian sans for Persian paragraphs. Preserve long Unicode names and meaningful visual separators.

**Surface and elevation.** Use 1px dividers and two surface levels, with elevation earned by floating menus or a focused command panel. Group workflow stages before introducing boxes.

**Color roles.** Set high-contrast ink and a quieter readable supporting ink. Keep one signature accent for interactive emphasis. Distinguish selection, validation and destructive controls with non-color cues.

**Motion.** Use 120–160ms enter, about 100–120ms exit, and immediate press feedback. Keep high-frequency sort and key traversal immediate. Cancel transforms and automatic movement under reduced motion.

**Pattern anchors.** Use [Linear's mouse and command-menu alternatives](https://linear.app/docs/board-layout) as a reason to expose discoverable key equivalents, and [Geist typography](https://vercel.com/geist/typography) for relationships among text roles. Keep visible click or touch alternatives to command palettes.

**Reject.** Gray labels below readable contrast. Essential actions reachable only through a command palette. A copy of a reference sidebar or row treatment.

## 4. Structured SaaS and Commerce Clarity

### structured-commerce

**Best fit and avoid.** Booking, payments, approvals, account admin and bills. Use editorial for long-form browsing or operational density for frequent exceptions.

**Layout and first view.** Put object, current status and next action before secondary analytics. Separate customer inputs from price summary. At 360×640 put the verified total and relevant consent beside confirmation in reading order. Use one small-screen action region and test it after invalid input.

**Typography and script.** Use a clear project sans with 16px form inputs. Use tabular numerals for amounts and preserve Persian formatting, currency, order IDs and line breaks. Labels remain visible after entry.

**Surface and elevation.** Use form sections aligned on a common grid. Use restrained borders, with elevation for a dialog or popup that changes focus. Keep active choice visibly bordered and understandable without color.

**Color roles.** Slate or neutral canvas, quiet panels and clear ink, with one action accent. Assign separate error, warn and success roles, each with a status label. Preserve stock, price and confirmation semantics.

**Motion.** Provide immediate press state. Use around 150–190ms enter and 110–150ms exit for a disclosure or dialog. Use a direct update in reduced motion and preserve focus after failure.

**Pattern anchors.** Learn grouping and friction around completion from [Stripe Checkout](https://docs.stripe.com/payments/checkout), managed surface roles from [Polaris](https://shopify.dev/docs/api/app-home/latest/web-components), and dialog/keyboard behavior from [Radix](https://www.radix-ui.com/primitives/docs/overview/accessibility). Reuse installed primitives where appropriate.

**Reject.** KPI tiles with no decision attached. Generic gradient panels that compete with amounts. A success badge before the server confirms the action.

## 5. Swiss Grid and Editorial Authority

### swiss-editorial

**Best fit and avoid.** Publications, learning libraries, portfolios and documentation. Choose a task-led family when a headline would compete with a timed control.

**Layout and first view.** Use a grid with unequal columns for the topic and supporting information. Align the headline, deck, details and media to deliberate axes. At 360×640 move the reading entry and wayfinding above secondary metadata. Keep actual urgent controls visible before any large media.

**Typography and script.** Start with editorial display contrast and a restrained readable text face. Set a comfortable measure for long reading. Pair Persian with Vazirmatn or Estedad and use connected-script spacing. Maintain hierarchy through size and weight rather than forcing type into custom tracking.

**Surface and elevation.** Use paper-like canvas, plain content and thin rules for structure. Use an elevated caption only for a real media overlay and choose an opaque background if contrast varies.

**Color roles.** Use near-neutral paper and substantial ink. Give one accent to wayfinding and pull quotes. Preserve conventional link differentiation. Treat failure, success and warning as separate functional roles.

**Motion.** Keep reading stable. Use immediate navigation or 120–160ms opacity for disclosure, with a shorter exit. Respect reduced motion through direct reveals. Preserve scroll and reading position.

**Pattern anchors.** Adapt asymmetric axes and typographic scale from International Typographic Style, and reading-first gathering and metadata proximity from the [USWDS collection pattern](https://designsystem.digital.gov/components/collection/).

**Reject.** A giant heading that displaces a time-sensitive action. A row of identical promotional cards where article hierarchy matters. Faux print typography that becomes unreadable at common phone sizes.

## 6. Warm Humanist Craft

### warm-humanist

**Best fit and avoid.** Check-ins, coaching, support, personal finance and paced study. Use high-density operations for rapid comparison or high-stakes monitoring.

**Layout and first view.** Start with the person's goal and a specific next step. Use the longer content below it for advice or context. At 360×640 prioritize the check-in or scheduled task, follow with history in chronological order, and keep undo available at the point of feedback.

**Typography and script.** Use a humanist sans at 16–18px and an optional readable serif for short headings. Persian may use Vazirmatn, Pelak or the approved product face. Prefer weight changes over handwriting. Keep important measurements and units adjacent.

**Surface and elevation.** Separate soft neutral sections with a light tonal change or line. Use elevation where layers actually overlap, and give form errors clear boundaries.

**Color roles.** Use warm off-white or stone canvas, deep neutral ink and a muted accent with measured contrast. Give secondary instructions darker ink than decorative text. Preserve meaning of approved semantic tokens.

**Motion.** Give press feedback immediately. Use a gentle 160–220ms enter/130–170ms exit and quiet opacity under reduced motion. Keep dwell time a user's choice.

**Pattern anchors.** Borrow predictable steps, clear readings and near-field help from established [design-system form guidance](https://designsystem.digital.gov/templates/form-templates/). Build the mood with content, illustrations specific to the service, and readable typography.

**Reject.** Handwritten instructions at body size. Warm foregrounds that blend into tinted backgrounds. Reward animations and stickers that crowd recovery controls.

## 7. High-Density Operational Console

### operational-console

**Best fit and avoid.** Dispatch, exam proctoring, clinical or inventory queues and concurrent operational work. Favor paced reading for an explanatory or brand-introduction page.

**Layout and first view.** Align sortable data, make time/status explicit and maintain record context during detail work. Keep the active filter count and next action near the queue. At 360×640 prioritize actionable exceptions, use labelled rows for important fields and preserve full record access on a detail view.

**Typography and script.** Use sturdy UI sans and enough line height for scan rhythm. Use tabular numerals for timestamps and values. Use a separate Persian stack and LTR runs for order IDs and numeric/code entry. Preserve units and align comparable values.

**Surface and elevation.** Use flat rows with clear headers. Pin context only when it leaves enough room for actual work, with sticky layering tested. Raise inspection or action surfaces when working focus moves.

**Color roles.** Use stable neutral canvas and panels, high-contrast text, one active selection accent, and semantically coded statuses with labels or patterns. Keep warning distinguishable from selection.

**Motion.** Prefer immediate updates for triage, with ~120–160ms enter and 100–120ms exit for a useful detail transition. Update status in place. Reduced motion uses an immediate update and stable scroll.

**Pattern anchors.** Use [Carbon's data table guidance](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines) for consistent row density, persistent labels and contextual selection actions. Keep native table semantics when the data is actually tabular.

**Reject.** Ambiguous color-only exceptions. Dense labels used as a reason for small hit targets or hidden detail. A giant summary band above live items.

## 8. Bold Expressive and Poster-Led

### poster-led

**Best fit and avoid.** Launch stories, cultural events and creative studios with licensed imagery. Favor calm utility for actual transactions, intense reading or time-sensitive operations.

**Layout and first view.** Create one distinct focal phrase or image with a clear relation to the next action. Use hierarchy and an off-axis composition to lead the eye. At 360×640 preserve the crop and rearrange the call to action into view when it opens a priority task. Render a server- or static-visible first image and heading.

**Typography and script.** Use a licensed expressive display face for short titles and a sturdy body face. Use a Persian display face fit for connected text, with a readable sans fallback and natural joins. Test actual expansion of long names and RTL line breaks.

**Surface and elevation.** Use bold flat planes, intentional image edges and a discrete nav treatment. Reserve overlay for a real control and place solid backing behind critical copy over images.

**Color roles.** Choose a strong canvas/ink pair and one accent that reinforces the subject. Keep important text contrast constant across image crop and reveal. Keep semantic controls consistent with the rest of the product.

**Motion.** Use a single ~180–260ms entrance at most where sequence helps, exit in ~120–180ms and show buttons immediately on press. Disable travel and parallax in reduced motion. Leave all key content legible with no animation.

**Pattern anchors.** Borrow poster hierarchy, an image/text offset and controlled reveals. Review contrast over visuals against [WCAG contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). Attribute any external media and keep cropping and composition original.

**Reject.** Scroll hijacking or forced motion. Unlicensed competitor image, mark or layout. A full-screen effect that obscures an action or degrades readability.

## 9. Persian-First Modern RTL Editorial and Mobile

### persian-mobile

**Best fit and avoid.** Persian-first product, local commerce, classroom flows and Telegram/Bale mini-apps. For concurrent proctoring or incident triage use the operational family's task layout with these language checks.

**Layout and first view.** Use logical grid tracks, order controls by RTL reading sequence, and separate long explanation from the actionable block. At 360×640 verify title, amount/session context and action before scroll for urgent tasks. Check WebView safe area, keyboard and long labels.

**Typography and script.** Use the supplied Persian face or licensed Vazirmatn, Estedad, Peyda or Pelak. Start around 16px with 1.75–1.9 line-height and zero negative tracking. Choose Latin equivalents with similar apparent size. Use `lang="fa" dir="rtl"`, logical CSS, `<bdi>` for mixed content and LTR input direction for codes and IDs.

**Surface and elevation.** Use quiet surfaces, subtle tonal bands for grouping and visible focus edging. Support 44px key targets where possible and align bilingual rows without forcing a fixed height.

**Color roles.** Use neutral canvas, readable Persian ink, a restrained accent and distinct status colors. Test text and small diacritics at real pixel sizes. Give directional icons and illustration readable contrast.

**Motion.** Use immediate press feedback and occasional ~150–200ms enter/120–150ms exit. Mirror transitions that communicate actual navigation direction. Replace travel with immediate feedback under reduced motion and avoid changing viewport height around the keyboard.

**Pattern anchors.** Follow the [W3C direction guidance](https://www.w3.org/International/questions/qa-html-dir), [Vazirmatn](https://github.com/rastikerdar/vazirmatn) and the project's validated [language patterns](language.md). Keep Persian currency and local digit formatting. Translate labels and mirror only directional symbols.

**Reject.** Latin-centric negative tracking or broken glyph shaping. Mixed-direction totals and clipped codes. Unlabelled or wrongly mirrored navigation arrows.
