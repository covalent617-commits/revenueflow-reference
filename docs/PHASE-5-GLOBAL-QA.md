# Phase 5 — Global Refinement and Quality Assurance

**Status:** Global browser quality gates passed; screenshot capture has been refined to wait for transient notifications before final evidence review. Merge and publication verification remain.

## Scope

Phase 5 is the cross-product quality pass over the existing 27-level reference experience. It does not add a new product level or imply production backend readiness.

- Validate every navigable workspace rather than sampling only the dashboard.
- Exercise responsive layouts from 320px through wide desktop.
- Detect document-level horizontal overflow while allowing intentionally scrollable data tables and toolbars.
- Verify keyboard navigation can reach interactive controls.
- Verify reduced-motion preferences disable continuous brand animations.
- Capture runtime errors and stop on regressions.
- Review the existing screenshot suite and correct cross-workspace inconsistencies, accessibility defects and responsive issues found by evidence.
- Preserve truthful demo boundaries for integrations, AI, OCR, finance, workflow execution and persistence.

## Automated gates introduced

`scripts/phase5-quality-gates.cjs` visits each navigation route, checks page headings, tests 13 viewport widths (320–1920px), verifies initial keyboard focus, checks reduced-motion behaviour and fails on uncaught browser runtime errors.

The dedicated GitHub Actions workflow runs these gates on the Phase 5 branch, pull requests to main and main pushes. First completed browser-quality run: [run 46152238576](https://github.com/covalent617-commits/revenueflow-reference/actions/runs/46152238576) passed. It visited 46 navigation routes, checked 13 viewport widths from 320px to 1920px with no document overflow, confirmed keyboard focus on the workspace switcher, verified reduced-motion disables brain and compass animations, and reported zero runtime errors. The existing specialist browser suite also passed: [run 46152238569](https://github.com/covalent617-commits/revenueflow-reference/actions/runs/46152238569). Screenshot review exposed transient navigation toasts in some captures, so the capture helper now waits for them to clear before taking final screenshots; the refreshed suite must pass before final merge.

## Completion criteria

1. All navigation routes render without uncaught runtime errors.
2. No document-level horizontal overflow at the tested viewport widths.
3. Keyboard navigation reaches a usable control.
4. Reduced-motion preference disables continuous compass and brain animations.
5. Existing specialist-workspace browser acceptance remains green.
6. Any discovered defects are fixed and retested; screenshots are reviewed on desktop and mobile.
7. The accepted source is merged and the GitHub Pages deployment is confirmed separately.

## Continuing perfection programme

Completing Phase 5 closes the five-phase redesign sequence, not the product quality journey. A separate **Perfecting All Phases** programme follows, revisiting Levels 1–27 in cross-cutting passes: visual consistency, interaction correctness, accessibility, responsive behaviour, data clarity, navigation, performance, security-language accuracy and end-to-end journey coherence. Findings are prioritised by severity and evidence. No claim of absolute perfection or production readiness is made.
