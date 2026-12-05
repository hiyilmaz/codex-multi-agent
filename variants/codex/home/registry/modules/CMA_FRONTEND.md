# CMA Frontend Module

## Load When

Load for UI implementation, browser verification, screenshots, responsive
layouts, accessibility, visual regressions, or interaction flows.

## Do Not Load When

Do not load for backend-only, documentation-only, or non-visual tasks.

## Rules

- Verify the requested user flow in the real rendered interface.
- Test relevant viewport sizes, overflow, loading, empty, error, and success
  states.
- Prefer semantic selectors and observable behavior over implementation detail.
- Preserve accessibility semantics, keyboard operation, focus, contrast, and
  reduced-motion behavior where relevant.
- Use screenshots only when visual evidence materially supports acceptance.
- Distinguish source tests, browser proof, and deployed-runtime proof.
- Build approved flows in the application using its stack and reusable components. Start with
  shared layouts and access flows where applicable. Use a disposable demo only when requested.
- Only when the project adopts a frontend-first phase, follow the approved screen inventory and
  use replaceable mock adapters for success, loading, empty, validation, service error, conflict
  and timeout states. Define data types and integration boundaries in the application.
- In that phase, acceptance of one screen covers that version only. Complete the required roles
  and states, present rendered interactions, and wait until the user accepts the whole frontend
  and authorizes the next phase before backend, live auth, schema, integration, migration or deployment.
  A mock method grants no production API contract approval.
- Exercise each in-scope action with the user flow, including edits, filters and navigation.
  For inline updates preserve rows, filters, page and scroll position. Show asynchronous results
  in context and keep developer inspection controls outside the normal flow.
- Apply approved patterns, locale, timezone, units and precision. Validate limits, identifiers,
  date order and conditional fields at both form and adapter boundaries. Review desktop and mobile
  layouts and retain the approved version reference.
