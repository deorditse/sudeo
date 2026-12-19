# ADR0009 — Enquiry receipts, lifecycle ownership and honest local preview

- Status: client implementation under approved redesign scope; real backend/provider and production integration unapproved.
- Change: redesign-sudeo-site.
- Refines: ADR0003 success confirmation. Preserves ADR0001/0005 prerendering and ADR0007 delivery budgets.

## Decision
Keep the current stack, typed content and lazy route composition. Use native Node tests (validated on22.24.0/26.2.0), with an actual Vite SSR build for render contracts and hermetic fixtures for preview HTTP behavior. No test framework dependency or lock upgrade is introduced.

A client success state requires an explicit documented2xx JSON receipt: status accepted, durable true and a non-empty server id. HTTP200 alone cannot mean durable receipt. This is a proposed server boundary, not a claim that a real server/CRM has adopted it. Integration remains disabled without the explicit public enable/legal flags and endpoint. No client secret is supported.

Keep one request owner per mounted form, suppress duplicate pending activation, preserve retry id/body, combine a15second timeout with owner abort, and ignore stale completion after unmount. Preserve entered values on ordinary failure. Success is inline, locked against immediate resubmission; the legacy success URL cannot attest to an arbitrary visitor's delivery.

Analytics accepts only known public route/service ids and fixed reasons. It cannot carry raw form fields or arbitrary caller details.

The local Vite preview must serve the route's own prerendered document. Known extensionless paths receive a directory-URL308 (query retained); unknown extensionless requests receive the fixed built404 document. Do not confuse this test-host behavior with production redirect provisioning. Browser evidence separately checks no-JS markup, hydration geometry, console/runtime errors and interactions.

## Alternatives
- Treat any2xx as success: rejected; not proof of durable acceptance.
- Client-to-CRM credentials or simulated local receipt: rejected; violates security and truthful delivery.
- Drop old URLs or fall back to home HTML everywhere: rejected; breaks useful content and hydration consistency.
- Replace framework/CMS/hosting or add a new test dependency: outside this scope and unnecessary for these contracts.

## Consequences
Real recipient delivery, abuse controls, legal texts, analytics provider, release and independent acceptance remain external criteria. A mock transport or local Lighthouse report cannot satisfy them. No production deployment authority is inferred from this ADR.
