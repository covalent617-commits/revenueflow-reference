# RevenueFlow Visual Design System

**Governing version:** 2.0 · 2 December 2026  
**Status:** Founder-approved direction. Phase 1 token and theme-preference foundation implemented on the Phase 1 branch; rendered acceptance remains subject to browser verification.  
**Supersedes:** The 28 November 2026 white-first palette in the earlier version of this document. Historical phase records are retained for traceability, not as the current programme definition.

## 1. Design principles

- Premium, coherent, accessible enterprise software—not a colour-only refresh.
- Navy anchors the RevenueFlow brand; blue communicates action and selection; cyan is reserved for RevenueFlow Intelligence.
- Status colours communicate semantic status only. Chart series use a separate governed palette.
- Prefer calm, legible surfaces, disciplined hierarchy and purposeful contrast over decorative gradients, excessive glow or visual noise.
- Preserve existing product information, working interactions, business rules, permissions, data integrity and truthful capability labels.
- Use centralised semantic tokens and reusable components. Avoid hardcoded one-off styling.
- Verify rendered browser behaviour at supported screen sizes; source inspection alone is not visual acceptance.

## 2. Theme model

- Light is the default theme for the general application.
- Dark and System are supported alternatives.
- Theme preference is personal/device-level in this reference prototype and is stored with the existing appearance preferences. Do not infer that this prototype persistence is production account persistence.
- System resolves from the operating-system colour-scheme preference and responds to operating-system preference changes while the page is open.
- Resolve the saved preference before first paint to avoid a flash of the wrong theme.
- Leak Radar and Executive Command Centre may use a dark presentation by default where appropriate, but an explicit Light preference must be respected.
- Print, PDF and email outputs should use a deliberate light presentation by default; export-specific implementation is validated in the relevant later phase.

## 3. Brand palette

| Semantic token | Light value | Dark value | Intended use |
|---|---|---|---|
| Brand Ink Navy | #0B1220 | #0B1220 | Core brand identity and designated dark branded surfaces |
| Revenue Blue | #1F4FE0 | #6C8CFF | Primary actions, links and selection states |
| Signal Cyan | #19C3E6 | #19C3E6 | RevenueFlow Intelligence identity and carefully controlled intelligence accents |

Rules:
- Cyan is reserved for Intelligence identity; it is not a generic decorative or default chart-series colour.
- Blue is for actions, links and selection; it is not automatically a chart-series colour.
- Define tested hover, active, focus, pressed and disabled variants semantically.
- Verify foreground/background combinations in actual components rather than assuming a hex value is accessible in every context.

## 4. Semantic status palette

| Status | Light | Dark |
|---|---|---|
| Success | #0B7A55 | #34D399 |
| Warning | #B45309 | #FBBF24 |
| Error / destructive | #D92D20 | #F87171 |

- Pair colour with text, icon, shape or another non-colour cue.
- Define tested foreground, background, border and subtle-container tokens.
- Do not assume status foreground colours are suitable filled badge backgrounds.

## 5. Surface and text palette

| Role | Light | Dark |
|---|---|---|
| Page surface | #F5F7FB | #0B1220 |
| Card / elevated surface | #FFFFFF | #121B2E |
| Border | #DDE3EE | #243049 |
| Primary text | #0B1220 | #E8EEFA |
| Secondary text | #4A5568 | #9FB0D6 |

Also define semantic muted text, subtle surfaces, overlays, dividers, input backgrounds, placeholders, focus rings and disabled controls. Avoid near-duplicate values without a documented need.

## 6. Chart and data-visualisation palette

Chart colours are a separate semantic system. The Phase 1 foundation defines eight categorical series tokens, with theme-specific variants:

| Series | Light | Dark |
|---|---|---|
| 1 | #3157A4 | #8EAAFF |
| 2 | #16856F | #48C7A7 |
| 3 | #7654B8 | #B39AE8 |
| 4 | #C27A25 | #F2B66D |
| 5 | #C65A69 | #F08A98 |
| 6 | #287F9A | #75C7E0 |
| 7 | #64748B | #A5B1C4 |
| 8 | #668C35 | #A6C879 |

- Define categorical, sequential, diverging, positive/negative and comparison palettes as chart use cases require.
- Keep series meaning stable across screens.
- Reserve status colours for actual status or positive/negative meaning.
- Support line, bar, stacked bar, area, pie/donut, scatter and table presentations only where the underlying data supports a meaningful conversion.
- Provide labels, legends, units, tooltips, accessible summaries and tabular alternatives. Never rely on colour alone.

## 7. Component and interaction-state system

The governed component foundation covers buttons, links, cards, badges, inputs, selects, tables, tabs, menus, dialogs, popovers, notifications, navigation, workspace controls, KPI cards, charts and evidence panels.

Define relevant states: default, hover, focus-visible, active/selected, disabled, loading, success, warning, error, offline, stale-data and degraded-service. Interactive controls require clear accessible names, predictable keyboard operation, visible focus and adequate target sizes. Motion respects reduced-motion preferences.

## 8. Typography, spacing and layout

- Use the existing Inter-first system font stack with native fallbacks; do not require a blocking remote font.
- Maintain a readable type scale, consistent line heights, restrained weights and tabular figures for financial/KPI values.
- Use a 4px spacing rhythm and governed grid, content width, border, radius and elevation tokens.
- Design desktop, tablet and mobile deliberately. Wide tables may scroll inside a labelled container; the page itself must not overflow horizontally.
- Keep dense revenue information readable and scannable.

## 9. Accessibility and visual validation

- Measure actual foreground/background/state combinations against WCAG 2.2 AA; do not infer compliance from palette values.
- Test text, controls, focus indicators, chart series, badges, overlays and disabled states in both themes.
- Test keyboard-only navigation, accessible names/roles/states, zoom/reflow, reduced motion and colour-vision-deficiency scenarios.
- Capture real browser screenshots for major routes in Light and Dark at agreed desktop, tablet and mobile viewports.
- Verify interactions, console/network errors, responsive overflow and visual regressions.
- Customer validation with approximately 5–10 target buyers is a research target, not evidence already obtained.

## 10. Phase boundaries and governance

- Phase 1 establishes the governing tokens, theme preference foundation, typography/layout rules and semantic visual language.
- Phase 2 applies the foundation consistently to the application shell and shared components.
- Phase 3 applies it to dashboards, Leak Radar and Intelligence experiences.
- Phase 4 applies it to core CRM screens and workflows.
- Phase 5 performs premium polish, responsive refinement and final verification.
- The reference is a prototype. Design work does not establish production backend, security, integration or operational readiness.
- Existing legacy styles are migrated systematically; do not perform unsafe global replacements that damage product-specific states or interactions.
- The 27-level engineering programme remains separate. Level 3 owns the production application's design system and UX.

**Implementation note (2 December 2026):** The reference-site branch adds the current palette tokens, theme preference selector (Light / Dark / System), local persistence, pre-paint theme resolution and operating-system preference change handling. Component-level migration and full rendered theme coverage continue through the remaining phases; the theme foundation must not be represented as proof that every specialist component has passed visual/accessibility review.
