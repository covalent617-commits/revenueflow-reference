# Phase 3 — Specialist Product Experiences

**Status:** Implemented, browser-verified and merged into `main`; Pages deployment verification is the final publication gate.

## Objective

Carry the approved white-first, colour-rich, navy-anchored visual system into the specialist product workspaces. This phase builds on the shared shell and components from Phases 1–2; it does not create a second design language.

## Workspaces refined

- **Dashboard and executive views:** role-aware dashboard cards, revenue charts, priorities, finance and delivery widgets receive clearer hierarchy and consistent surfaces.
- **Leak Radar:** risk distribution, severity, evidence register and lifecycle surfaces use a restrained risk palette. Severity remains distinct from exposure, and potential exposure is never represented as a realised loss.
- **Migration and integrations:** provider catalogue, file selection, mapping, validation, dry-run and reconciliation surfaces use a calm data-movement identity. Provider cards remain previews unless real authorisation and adapters are implemented.
- **Finance:** CFO, invoices, receivables, expenses and commissions receive a finance-oriented teal/blue hierarchy with readable registers and KPI cards.
- **Analytics and forecasting:** chart controls, reports, tables and scenario surfaces receive consistent visual hierarchy; the existing valid chart-type switcher remains intact.
- **RevenueFlow Intelligence:** Intelligence Hub, account/research/reasoning panels and AI inbox surfaces use a distinct but coordinated violet intelligence accent.
- **Documents and evidence:** source preview, extraction review and evidence panels use a document-focused cyan/teal accent with explicit human-review states.
- **Automation and command workspaces:** workflow and command surfaces inherit the shared governed-action patterns and consistent blue action hierarchy.
- **Customer success and related workspaces:** relationship and retention surfaces use the same shared visual grammar.

## Design principles applied

- Workspace accents communicate context; they do not replace semantic status colours.
- White and near-white remain the default surfaces; navy supports the brand rather than dominating the canvas.
- Cards, tables, controls, tabs, charts, notices and status labels share common spacing, shape, typography and interaction treatment.
- Mobile layouts preserve readable cards, horizontally contained data tables and usable tab controls.
- Focus visibility and reduced-motion preferences continue to come from the canonical design foundation.
- No new provider connection, AI execution, OCR, financial transaction or external action is implied by visual changes.

## Scope and limitations

This is a reference-site visual transformation. It does not establish production backend capability, live integrations, persistent storage, financial controls, tenant security or live AI. All sample data and preview actions remain illustrative and session-local where applicable.

## Verification completed

- Embedded application JavaScript syntax: PASS.
- Repository navigation/product invariant validation: PASS (workflow run [46148815014](https://github.com/covalent617-commits/revenueflow-reference/actions/runs/46148815014)).
- Chromium browser smoke and acceptance suite: PASS on the exact Phase 3 candidate commit (workflow run [46148815022](https://github.com/covalent617-commits/revenueflow-reference/actions/runs/46148815022)).
- Desktop and mobile screenshots captured; dashboard, Leak Radar, CFO, Migration Centre, Intelligence Hub and Finance workspaces visually reviewed.
- Added targeted browser journeys for Intelligence Hub account/research views and invoice, expense and commission registers.
- Corrected chart-axis and finance donut contrast after screenshot review; added a clear empty state for the payment allocation register.
- Existing navigation, chart switching, migration dry-run, document review, integrations preview and finance preview interactions passed.

The merge and Pages deployment must still be verified separately. These checks validate the reference experience only, not production backend, security, provider integration or data integrity.
