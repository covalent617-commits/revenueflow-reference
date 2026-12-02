# Phase 1 — Design Foundation and Visual Language

**Programme:** RevenueFlow reference-site five-phase transformation  
**Status:** Implemented on branch; browser acceptance and Founder sign-off pending  
**Branch:** design/phase1-founder-approved-visual-foundation  
**Base:** main at the start of this phase  
**Scope:** Reference website only. This does not implement the production application's Level 3 work.

## Objective

Establish one governed visual language for the RevenueFlow reference site, based on the Founder-approved 2 December 2026 Navy / Blue / Cyan direction. Reconcile the existing 28 November white-first foundation without discarding the reference site's established product structure and working interactions.

## Implemented changes

### 1. Semantic design tokens

Updated index.html with the current governing values:

- Brand Ink Navy: #0B1220
- Revenue Blue: #1F4FE0 in Light and #6C8CFF in Dark
- Signal Cyan: #19C3E6, reserved for Intelligence identity
- Light and Dark semantic status colours
- Light and Dark page, surface, border and text tokens
- Eight separate chart-series tokens, with theme-specific values
- Compatibility aliases retained for existing legacy CSS while components migrate

### 2. Theme preference foundation

- Added Light, Dark and System options to Settings → Appearance and readability.
- Saved theme preference with the existing device-level appearance preference.
- Added a small pre-paint bootstrap to resolve saved/System theme before the interface renders.
- Added runtime handling for operating-system theme changes when System is selected.
- Preserved the existing font-family and interface-scale preferences and reset behaviour.

### 3. Preservation

- Existing routes, product workspaces, sample data, navigation and interaction handlers were not intentionally rewritten.
- No production application repository or active Cline Level 2 work was modified.
- Existing legacy phase documents remain available as historical records; this five-phase programme supersedes the previous six-stage summary.

## Verification status

Source changes are committed to the phase branch. The following checks remain mandatory before this phase can be marked browser-verified and accepted:

- [ ] JavaScript syntax and page-load checks pass.
- [ ] Settings theme selector works for Light, Dark and System.
- [ ] Theme persists after reload.
- [ ] System mode follows operating-system changes.
- [ ] First paint uses the resolved theme without a visible flash.
- [ ] Existing routes and key interactions remain functional.
- [ ] Desktop, tablet and mobile screenshots captured in both themes.
- [ ] Contrast and keyboard-focus checks run against actual rendered pairings.
- [ ] No material console errors, layout overflow or unexplained visual regressions.

## Known boundary

The existing reference site contains a large legacy stylesheet with many component-specific colour declarations. Phase 1 establishes the new semantic foundation and theme preference mechanism; it does not claim that every legacy component has been fully migrated or that the complete Dark theme has passed visual acceptance. Shared components and specialist workspaces are deliberately addressed in Phases 2–4. Any mixed-theme defects discovered during browser review must be fixed or explicitly recorded before Phase 1 acceptance.

## Acceptance decision

**Not yet accepted.** Implementation on a branch is not equivalent to rendered verification. Phase 1 can be recommended for Founder acceptance only after the verification checklist is supported by browser evidence and the remaining high-impact theme inconsistencies are resolved.
