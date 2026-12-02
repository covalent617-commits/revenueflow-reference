# Phase 4 — Core CRM Screens and Workflows

**Programme:** Founder-approved five-phase reference-site transformation  
**Status:** Implementation complete on the transformation branch; consolidated browser, visual, accessibility and regression verification is intentionally deferred until all five phases are implemented, as directed by the Founder.  
**Scope:** Public RevenueFlow reference website only. No production application or Cline Level 2 code is changed.

## Objective

Make the reference experience feel like one connected revenue operating system rather than a collection of unrelated pages. A user should be able to follow the commercial lifecycle from lead acquisition through opportunity, quote, contract, delivery, invoicing and renewal, while reaching the specialist workspaces needed to operate each stage.

## Existing work reconciled

The reference already contained substantial CRM and operational experiences. Phase 4 preserves and connects those rather than replacing working flows or duplicating modules:

- Marketing & Campaigns, Leads, Opportunities, Customers & Contacts.
- Quotes & Proposals, Products & Services, Contracts and Approval Centre.
- Projects & Delivery, Resource Capacity, Customer Success & Renewals.
- Tasks & Milestones, Customer Support, Mutual Action Plans and Customer Portal.
- Invoices & Receivables, Expenses & Costs and Commissions.
- Automation & Workflows, Documents & Data, Migration Centre, Integrations & API, Records and Settings.

Existing record detail, session-only create/edit previews, lead qualification and conversion, quote-to-invoice preview, invoice payment allocation preview, workflow design and document review experiences remain the source interactions. The phase does not claim to introduce production persistence or external execution.

## Implemented changes

### 1. Connected revenue lifecycle workbench

- Added a shared workbench to the core CRM, delivery, finance, workflow, data and settings workspaces.
- Exposes the seven-stage path: Leads → Opportunity → Quote → Contract → Delivery → Invoice → Renewal.
- Each stage links to its existing workspace; the current stage is marked with an accessible current-step state.
- Keeps the workbench contextual to the page and does not replace the established primary navigation.

### 2. Shared visible-record search and status filtering

- Added a consistent search control to the workbench.
- Search filters the rows or customer cards currently rendered on the active page.
- Status options are derived from the visible table's existing status badges rather than a hardcoded global status vocabulary.
- Added a clear-filters action and a visible no-matches state.
- Filters are local presentation controls; they do not modify records or imply server-side query/persistence.

### 3. Cross-workspace navigation and workflow continuity

- Preserved existing links between leads, opportunities, customer records, quotes, contracts, projects, finance, renewals, approvals, workflows and documents.
- Kept specialist finance and operational screens intact, including invoice/payment allocation, expenses, commissions, workflow studio, migration/import, integrations and settings.
- Kept existing session-only create and update flows explicit about their demo-only persistence boundary.
- Preserved the distinction between estimated exposure, booked revenue, invoice balances and allocated receipts.

### 4. Responsive and accessible treatment

- Uses semantic surface, border, text and action tokens for the shared workbench.
- Provides a compact mobile layout and wraps lifecycle navigation on narrow viewports.
- Gives search and status controls explicit accessible names.
- Uses an accessible navigation label and `aria-current="step"` for the active lifecycle stage.
- Retains the existing skip link, main landmark, table scroll-region labels and keyboard focus treatment.

### 5. Consolidated browser acceptance coverage prepared

The manual-only Playwright suite now includes checks for:
- Lifecycle workbench presence and all seven stage links.
- Search matching and no-match behaviour.
- Clear-filter behaviour and status-option discovery.
- Workbench coverage across customers, quotes, projects, invoices, workflows and settings.
- Lead search through the existing lead table.
- Existing Phase 1 theme, Phase 2 shell and Phase 3 dashboard/intelligence checks.

The suite has been extended but has **not** been executed as final acceptance evidence. This preserves the Founder instruction to run one consolidated verification after all five implementation phases.

## Truthfulness and scope boundaries

- This is a public reference-site prototype, not the production RevenueFlow application.
- Sample records and amounts remain illustrative.
- Search and status filters operate only on currently rendered reference rows/cards.
- Create, qualification, conversion, quote, payment and other demo interactions remain browser-session previews unless an existing page explicitly says otherwise.
- No real email, payment, accounting, calendar, signature, CRM provider, automation or integration action is performed.
- No backend permissions, tenant isolation, production audit guarantees or data persistence are claimed.
- No production repository or Cline Level 2 work is changed.
- No merge or GitHub Pages deployment is performed by this phase.

## Phase 4 completion

**Implementation complete.** Existing CRM and operational workspaces have been reconciled into a connected lifecycle experience with shared visible-record filtering and contextual cross-workspace navigation.

**Verification intentionally pending.** Final browser execution, screenshots, accessibility, responsive, console/network, visual regression and release checks will run after Phase 5 is implemented. Defects found in the consolidated pass must be fixed before merge/deployment and Founder acceptance.
