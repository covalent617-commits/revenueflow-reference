# Phase 6 — Finish, Performance and Independent Verification

**Status: IN PROGRESS — do not mark complete until every required evidence item is recorded against the exact published main commit.**

## Purpose

Phase 6 is the final acceptance stage for the six-phase visual transformation. It verifies the experience that a visitor actually receives, not merely the source files or a successful deployment job.

The reference website remains the single public destination:

https://covalent617-commits.github.io/revenueflow-reference/

No replacement website or second public destination is part of this programme.

## Acceptance gates

### 1. Source and release integrity
- [ ] All six phase records are present and linked from the repository README.
- [ ] The accepted design changes are on main.
- [ ] Validation workflow passes on the exact accepted commit.
- [ ] GitHub Pages deployment succeeds for that same commit.
- [ ] The deployed site is checked after publication; cache and stale-asset behaviour are considered.

### 2. Browser and journey regression
- [ ] Every registered navigation route renders a meaningful heading.
- [ ] No uncaught browser runtime errors.
- [ ] Primary navigation, workspace switching, search, notifications, chart controls, migration previews, integration previews, document review and other existing reference journeys remain functional.
- [ ] No false claim that a preview performs a real external action.

### 3. Responsive behaviour
- [ ] Route-level layout checks at 320px, 390px, 768px and 1440px.
- [ ] Global viewport sweep from 320px through 1920px.
- [ ] No document-level horizontal overflow or clipped primary actions.
- [ ] Desktop, tablet and mobile screenshots are captured and visually reviewed.

### 4. Accessibility
- [ ] Keyboard navigation reaches and operates primary controls.
- [ ] Focus remains visible and logical.
- [ ] Reduced-motion preferences disable continuous brand animation.
- [ ] Text and control contrast is measured against WCAG 2.2 AA criteria where applicable.
- [ ] Accessible names, semantic controls, labels, headings and reading order are reviewed.
- [ ] Screen-reader behaviour receives a manual review; automated checks alone are not represented as full assistive-technology certification.

### 5. Performance and resilience
- [ ] Capture navigation timing and key loading measurements on representative desktop and mobile viewports.
- [ ] Review oversized assets, avoidable blocking work and console/network failures.
- [ ] Repeat navigation and high-density workspace interactions without runtime errors.
- [ ] Record measured results and any accepted limitations; do not invent performance scores or budgets after seeing results.

## Evidence record

| Gate | Current evidence | Status |
|---|---|---|
| Six-phase source map | README links Phases 1–6 | Recorded |
| Source validation | Latest run must be attached here | Pending |
| Global browser quality | Latest run must be attached here | Pending |
| Specialist browser/screenshot suite | Latest run must be attached here | Pending |
| Accessibility and contrast | Requires measured results and manual review | Pending |
| Performance | Requires measured results | Pending |
| Pages deployment | Must match the accepted main SHA | Pending |
| Post-deployment inspection | Must use the existing public URL | Pending |

### Latest remediation record — 1 December 2026

- The first automated WCAG 2.2 AA route audit reported contrast failures in the navigation group labels (`#7a8698` on white) and RevenueFlow Intelligence source labels (`#8fc7e9` on a very light surface).
- Both text colours were darkened in the published `index.html` on commit `9b3db607d3811f9f31925f7b2d2cd47e702fe146`.
- The validation workflow passed on that commit. The Phase 6 accessibility/performance rerun and Pages deployment were still in progress when this record was updated.
- This remediation is not recorded as an accessibility pass until the new audit completes successfully. Manual keyboard, screen-reader and visual review remain separate acceptance items.
## Completion rule

Phase 6 can be closed only after the evidence table is updated with actual workflow run IDs, commit SHA, measured accessibility/performance findings, screenshot review and a successful deployment of that same commit.

A successful workflow or a visually improved colour palette is not, by itself, completion of Phase 6.

## Product and prototype boundary

This is a public interactive product reference. Passing these checks does not establish production backend readiness, tenant isolation, live AI, live OCR, payment execution, real provider integrations, security certification or production-scale reliability.