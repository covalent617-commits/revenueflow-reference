# Phase 2 — Application Shell and Shared Interface

**Programme:** Founder-approved five-phase reference-site transformation  
**Status:** Implementation complete on the transformation branch; consolidated verification is deferred until all five phases are implemented, as directed by the Founder.  
**Scope:** Public reference website only. No production app or Cline Level 2 code is changed.

## Objective

Bring the global application shell and shared interface into alignment with the current Ink Navy / Revenue Blue / Signal Cyan visual foundation, while preserving existing product workflows, workspace semantics and established navigation behaviour.

## Existing work reconciled

The repository already contained a November 2026 shared-interface transformation, documented in PHASE-2-CORE-INTERFACE.md. That historical implementation provided much of the shell structure, mobile drawer, profile and notification surfaces, workspace menu, global search, collapse control and reusable components. It was not discarded or repeated blindly.

The current five-phase Phase 2 applies the 2 December 2026 design-system direction to that existing foundation and closes shared-shell accessibility, persistence and consistency gaps.

## Implemented changes

### 1. Global shell and navigation

- Migrated the sidebar, brand lockup, workspace switcher, navigation groups and active navigation state to the current semantic token system.
- Replaced the legacy gold active-navigation treatment with the approved Revenue Blue selected state.
- Migrated the global top bar, search field, back/fullscreen controls, user profile and Intelligence/notification controls to semantic surfaces and focus tokens.
- Preserved the designated Ink Navy brand lockup while making the surrounding general shell surface theme-aware.
- Added explicit primary-navigation labelling and aria-current="page" to the active navigation item.
- Added a skip-to-main-content link and a labelled, focusable main landmark.

### 2. Workspace, search and global actions

- Unified the visual language for the existing workspace switcher/menu, global search/results, profile popover and notification popover.
- Preserved existing workspace role and membership demonstration semantics. The UI does not grant or change production permissions.
- Kept the global search as an existing reference-site search experience; no live external search or backend connection is claimed.
- Added consistent hover, selected, focus-visible and overlay surfaces.

### 3. Responsive navigation and persistence

- Preserved the existing mobile navigation drawer, backdrop, close behaviour and keyboard focus handling.
- Preserved the existing desktop collapsed-sidebar control.
- Added device-level persistence for the collapsed-sidebar preference.
- Refined narrow top-bar layout and ensured mobile drawer surfaces use the active theme.
- Kept responsive table containers and page-level overflow protections.

### 4. Accessibility and interaction states

- Added a visible-on-focus skip link.
- Added an accessible primary-navigation label and active-page state.
- Extended Escape handling to close mobile navigation, profile, notification and workspace overlays.
- Standardised focus-visible treatment using the semantic focus token.
- Added disabled-control affordance and reduced-motion handling for shared-shell transitions.
- Preserved existing dialog labels and expanded/collapsed state attributes on global controls.

### 5. Browser acceptance coverage prepared

The existing Playwright acceptance script was extended to cover shell landmarks and skip link, active navigation, desktop sidebar collapse and persistence after reload, profile and notification overlay open/close and Escape behaviour, mobile navigation drawer open/close and selection, mobile viewport overflow and Light/Dark/System theme checks.

The Phase 1 browser workflow will run the combined suite. Per Founder direction, consolidated browser, screenshot, accessibility and regression verification is deferred until all five phases are implemented. The test suite is prepared but has not been run as Phase 2 acceptance evidence.

## Preserved boundaries

- This remains a static/reference prototype. No real authentication, workspace switching, notifications, profile persistence, permissions, integrations or backend services are introduced by the visual shell.
- Device-level sidebar preference is reference-site UI state, not a production account preference.
- Specialist dashboards, Leak Radar, Intelligence and core CRM pages are addressed in Phases 3 and 4.
- The dual-motion compass and Intelligence motion polish are reserved for Phase 5.
- No live Pages deployment or merge is performed during phase implementation.

## Phase 2 completion

**Implementation complete.** The shared shell and global interface now consume the current semantic design direction and include the navigation, responsive, persistence and accessibility refinements described above.

**Verification intentionally pending.** Phase 2 will receive consolidated browser, visual, accessibility and regression review together with Phases 1, 3, 4 and 5 after all five implementations are complete. Any defects found in that final verification pass must be fixed before merge/deployment and Founder acceptance.
