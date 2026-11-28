# RevenueFlow Visual Design System
**Foundation version:** 1.0  
**Approved direction:** 28 November 2026  
**Status:** Phase 1 foundation established; component-by-component adoption and visual QA continue in Phases 2–5.

## 1. Design intent

RevenueFlow is a premium, multi-workspace Revenue Operating System. Its visual language must communicate clarity, command, trust, intelligence and momentum without looking cold, noisy or needlessly futuristic.

**Approved direction: white-first, colour-rich, navy-anchored.**

- White and near-white are the default working canvas and primary surfaces.
- Deep navy is the brand anchor for identity, selected brand moments and strong contrast—not the default background for every screen.
- Charcoal carries primary information; neutral greys establish hierarchy.
- Accent colours communicate meaning, product category and data series. They are not decoration.
- Dark appearance remains a supported design requirement, but it must be implemented and tested as a complete theme rather than exposed as a partial toggle.
- The same design language applies across all 27 product levels and all supported screen sizes.

## 2. Brand and colour architecture

### 2.1 Brand anchor

| Token | Value | Intended use |
|---|---|---|
| Brand navy | `#17365D` | Brand identity, selected hero moments, high-level emphasis |
| Deep navy | `#102744` | Strong brand contrast, limited use |
| Soft navy | `#EDF2F8` | Quiet brand-tinted backgrounds |

Navy must not dominate the entire application shell or replace neutral surfaces.

### 2.2 Neutral scale

| Token | Value | Intended use |
|---|---|---|
| Neutral 0 | `#FFFFFF` | Primary surface |
| Neutral 25 | `#FCFCFD` | Raised/quiet surface |
| Neutral 50 | `#F8FAFC` | Subtle surface |
| Neutral 100 | `#F1F4F8` | Muted surface, hover |
| Neutral 200 | `#E3E8EF` | Standard border |
| Neutral 300 | `#CBD5E1` | Strong border |
| Neutral 400 | `#98A2B3` | Disabled/tertiary detail |
| Neutral 500 | `#667085` | Muted text |
| Neutral 600 | `#475467` | Secondary text |
| Neutral 700 | `#344054` | Dense supporting text |
| Neutral 800 | `#1D2939` | Strong text |
| Neutral 900 | `#172033` | Primary text |
| Neutral 950 | `#101828` | Highest-contrast text |

### 2.3 Accent palette and semantic roles

| Role | Foreground | Soft background | Meaning |
|---|---|---|---|
| Primary action / navigation | `#1D4ED8` | `#EDF3FF` | Primary action, active navigation, links, selected state |
| Information / cyan | `#0E7490` | — | Informational signals and analytical distinction |
| Intelligence / teal | `#0F766E` | `#E6F5F3` | Intelligence, positive analytical series and measured progress |
| Advanced intelligence / violet | `#6941C6` | `#F3EFFF` | AI, advanced reasoning and specialised intelligence |
| Success | `#16734A` | `#E7F7EF` | Completed, healthy, positive outcome |
| Warning | `#8A5A00` | `#FFF7DB` | Caution, pending action, approaching threshold |
| Critical / danger | `#B42318` | `#FCE8E8` | Critical risk, failure, overdue or negative outcome |
| Orange | `#D97706` | — | Secondary attention and selected data series |
| Coral | `#DB5B68` | — | Loss, churn or negative series when semantically appropriate |

**Semantic rules**
- Never communicate status using colour alone. Pair colour with a label, icon, shape or explicit value.
- Red is reserved for genuinely negative, destructive or critical states; do not use it as generic decoration.
- Green means a verified positive state, not merely an action that was clicked.
- Amber means attention or caution, not failure.
- Blue is the default interactive/action colour. Teal and violet are reserved for their defined product/data roles.
- Maintain consistent meanings across dashboards, records, charts, alerts and workflows.
- Do not invent a new accent for an individual screen without adding it to the shared palette and documenting its role.

### 2.4 Chart series

Use the following ordered series palette where a chart needs multiple categorical series:

1. Blue `#2563EB`
2. Teal `#0F766E`
3. Violet `#7C3AED`
4. Orange `#D97706`
5. Coral `#DB5B68`
6. Cyan `#0891B2`
7. Slate `#64748B`
8. Lime `#65A30D`

Chart colours must remain stable for the same metric/category across views. Distinguish actual, forecast, target and benchmark with labels and line/marker treatments—not colour alone. Use a table alternative when a visual chart is not the clearest or most accessible representation.

## 3. Typography

The default family is an Inter-first system stack with native fallbacks. The reference must not depend on a remote font request to render legibly.

| Token | Size | Typical use |
|---|---:|---|
| XS | 11px | Dense metadata, compact labels |
| SM | 12px | Supporting UI text |
| MD | 13px | Default interface/body text |
| LG | 15px | Emphasised body and card subheads |
| XL | 18px | Section headings |
| 2XL | 22px | Page-level supporting headings |
| 3XL | 28px | Page titles |
| Display | 36px | Exceptional hero metrics/headlines only |

- Use a restrained hierarchy; do not make every heading large or bold.
- Prefer 400–500 for body text, 600–700 for labels/headings and 750–850 only for high-value metrics.
- Use tight tracking selectively for large headings and metrics; use normal tracking for body text.
- Default line-height: 1.5; relaxed explanatory copy: 1.65; compact headings: 1.2.
- Numbers should use tabular figures in KPI, financial and comparison contexts.
- Long-form descriptions should remain comfortably readable and should not be reduced to dense 9px copy.

## 4. Spacing and layout

Use a 4px base rhythm: 4, 8, 12, 16, 20, 24, 32, 40 and 48px.

- 8–12px for compact control and metadata groupings.
- 16–24px for cards and related content groups.
- 24–32px for section separation.
- 32–48px for major page-level breathing room.
- Align related elements to a consistent grid. Avoid arbitrary one-off spacing.
- Preserve information density appropriate to professional revenue work while protecting readability and scanability.
- Layout must reflow without horizontal page scrolling at supported mobile widths; wide data tables may scroll inside their own labelled container.

## 5. Surfaces, borders, shape and elevation

| Element | Standard |
|---|---|
| Page canvas | Near-white neutral |
| Main workspace/card | White |
| Quiet/inset region | Neutral 50 or 100 |
| Standard border | Neutral 200 |
| Strong border | Neutral 300 |
| Small control radius | 6px |
| Standard component radius | 9px |
| Large card radius | 12px |
| Feature/hero radius | 16px |
| Small elevation | Subtle, short shadow |
| Raised panel | Medium shadow |
| Modal/popover | Stronger shadow with clear separation |

- Prefer a clean border and restrained shadow over heavy gradients and glowing outlines.
- Use elevation to explain layering, not to decorate every card.
- Gradients are reserved for a small number of intentional brand/feature moments.
- Avoid glassmorphism, excessive blur, neon glow, ornamental borders and stacks of nested cards.
- A card should earn its container; do not put every paragraph inside a card.

## 6. Interaction and state language

Every interactive component must define default, hover, focus-visible, active/selected, disabled, loading, success and error states where relevant.

- Focus must be clearly visible by keyboard and must not rely on hover.
- Primary actions use the primary blue treatment. Destructive actions use the danger treatment and require suitable confirmation.
- Disabled controls remain legible and must not resemble active controls.
- Loading states must communicate progress or waiting without implying completion.
- Empty states explain what is missing and the next useful action.
- Validation errors appear close to the affected field and explain how to recover.
- Motion must reinforce cause and effect. Avoid animation that competes with reading or critical data.
- Honour `prefers-reduced-motion`; essential information must never depend on animation.

## 7. Accessibility and quality requirements

- Target WCAG 2.2 AA for text and meaningful non-text UI contrast.
- Normal text requires at least 4.5:1 contrast; large text requires at least 3:1. Meaningful control boundaries, icons and chart marks should target at least 3:1 against adjacent colours.
- The selected text/accent pairings are designed to support these thresholds, but each actual component pairing must be measured in context.
- Never use muted text for essential instructions if its contrast is insufficient.
- Provide visible keyboard focus, semantic labels, accessible names and logical focus order.
- Charts require readable labels/legends/tooltips and an accessible data alternative.
- Support zoom/text scaling, responsive reflow, touch targets and reduced motion.
- Test light and dark appearances independently; do not assume a colour pair works in both.

## 8. Dark appearance contract

Dark mode is an optional user preference, not the primary brand canvas. When implemented, it must be a complete semantic theme:
- Replace canvas, surface, inset, border, text, focus, status and chart treatments together.
- Preserve semantic colour meaning while adjusting luminance and contrast.
- Avoid simply inverting colours or applying a dark filter.
- Respect an explicit user choice; system preference may be used only as the initial default if no preference is saved.
- Persist the preference at the correct user/device scope and provide a reliable way to change it.
- Do not expose a theme toggle until all relevant screens, overlays, charts, menus, previews and interaction states have been themed and tested.

**Phase 1 establishes this contract and token architecture. It does not claim that a complete dark-mode toggle has shipped.**

## 9. Product-wide application

The system applies to all 27 approved RevenueFlow levels. The following are especially important:
- Revenue dashboards and financial records: high legibility, restrained colour, precise number hierarchy.
- Leak Radar: severity colours are consistent and always accompanied by severity labels and evidence.
- AI and intelligence: violet/teal may distinguish intelligence surfaces, but must not make the application look like a separate product.
- Migration and integrations: provider identity may appear in provider marks, while RevenueFlow controls and states use the shared system.
- Automation and approvals: state, ownership and consequences must be explicit.
- Security, billing and governance: calm, high-contrast presentation; no playful treatment for consequential actions.

## 10. Governance and phase boundaries

- This document and the canonical CSS custom properties in `index.html` are the Phase 1 source of truth.
- Components must consume semantic tokens rather than introduce new hard-coded colour values.
- Legacy component styles are migrated systematically in Phase 2; product-specific surfaces and data visualisations are refined in Phase 3; motion is handled in Phase 4; cross-product verification is Phase 5.
- Any proposed deviation must state the reason, affected components and accessibility impact.
- Do not claim a phase is complete based on source changes alone: rendered review and relevant interaction tests are required.
- The reference remains a prototype; design-system completion is not evidence of production backend or operational readiness.

---
**Phase 1 deliverable:** approved white-first design direction translated into a canonical, documented token system and enforceable design rules.