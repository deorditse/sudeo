# Design

The existing clean5051ee6 checkout is the source baseline; public PR initially remains on3b03f89. Apply only the reviewed compatible remediation from an isolated snapshot. Root direct version changes are react-router-dom7.18.4→7.18.8 and terser5.51.2→5.51.4; resolved Vite6.4.4→6.4.6 and compatible eslint/transitive patches remain in existing direct ranges. The updated typescript-estree8.76 parent declares internal minimatch^11.0.1; this nested change must be visible in review and npm ls, not hidden by a broad no-major assertion. React/react-dom19.1.0, TypeScript range, app source and UI tokens remain unchanged.

A check:dependencies npm script runs npm audit --audit-level=high over the full locked install, including build tools. CI runs it after install and before tests/lint/build without continue-on-error. Network/audit failures remain failures. Full and production JSON audit receipts distinguish clean state from a successful install.

Keep code, dependencies and build verification isolated until the candidate passes. Verify manifest/lock consistency with a fresh npm ci; audit; npm ls; tests; lint; full static build; unchanged gzip/style budgets; source privacy checks; and browser route/hydration smoke on the rebuilt runtime. Old browser/performance receipts do not automatically prove the new runtime's acceptance. Retain historical evidence without claiming full redesign completion.

Post the technical review once using the existing PR/head marker, never private Issue links. Read back body/author. Publication remains blocked if own GitHub credential/operator is unavailable; do not borrow shared credentials. Re-read PR head before comments/push and do not merge on a stale CI result.

Rollback restores only this manifest/lock/workflow/static-output delta from the saved baseline or a normal follow-up revert; never reset unrelated work or rewrite remote history.
