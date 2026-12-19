# SUDEO redesign — local handover

## Scope
Actual React application implementation, not the earlier two HTML prototypes. Branch: feature/31-sudeo-redesign. No push, merge, production deployment or independent human acceptance is implied.

## Run and verify
Validated runtimes: Node22.24.0 and Node26.2.0. CI uses Node22. No new dependency or lock-file upgrade was required.

```sh
npm ci
npm test
npm run lint
npm run build
npm run preview -- --host 127.0.0.1 --port 4194 --strictPort
```

Open the preview root in a browser. The preview-only middleware redirects known extensionless route URLs to their own directory documents, preserving queries. Unknown extensionless URLs get the built404 document with HTTP404 instead of a misleading home fallback. This is local preview behavior, not a claim about production redirects or DNS.

The current 50 native Node tests include actual SSR rendering built by Vite into node_modules/.tmp, finished copy and metadata across all public routes, approved FAQ and case/material contracts, grouped navigation/breadcrumbs, route/content contracts, reflow ownership, same-URL navigation guards, enquiry validation/receipt checks, analytics filtering, and a hermetic HTTP preview fixture. Tests are discovered explicitly by src/**/*.test.ts; zero tests is not an accepted result. Browser fixtures for asynchronous form responses and future clocks are labelled boundary fixtures, not real recipient delivery or production verification.

## What changed
- Three service groups and nine destination pages, including CRM and four marketing channels;20 total preserved/new public/system routes.
- Approved home composition, no founder/team block on home, grouped responsive navigation and contextual discussion links.
- CRM approach comparison, AI sales/marketing/analytics scenarios and control boundaries, marketing overview with four channel links.
- Consistent service layouts, FAQs, estimate factors, cross-service links and finished example-solution content.
- Optional service/consultation, editable contextual selection, accessible validation and retained values, request lock, stable retry key/body, inline durable confirmation, unmount abort/stale-owner protection.
- Delegated link activation emits one contact_click event on actual pointer/keyboard activation; events allow only known public route/service identifiers and fixed error reasons, never href/contact/query contents.
- Old blog/article/case/privacy/success/404 URLs retained; direct success URL does not claim delivery or an unapproved response deadline.
- Audit F05–F16 local repairs are verified: native mobile group disclosures, same-route close/repeated-anchor behavior, breadcrumbs, restored six-topic FAQ/home actions, project/company/case continuations, enlarged-text grids/footer, actual copyright reconciliation, channel choice and404 shortcuts. See repair-verification.md and audit-fixes/DELIVERY.md, not the superseded audit status.
- The company page now has complete expertise cards, not notices about future founder profiles. Projects and the example solution contain readable explanatory copy and original illustration. public/demo/ publishes a finished text guide; raw teaching fixtures/provenance remain internal source/test material, and the obsolete editorial screenshot is retained only in private task evidence.
- Without enabled server integration, each enquiry offers a finished email brief with info@sudeo.ru and a service-specific subject. It does not show a disabled form or unfinished-integration notices. Native email activation is verified without dispatching mail. The contact-data and legacy success pages give complete visitor guidance without asserting legal approval or a delivery receipt.
- The current copy candidate is /assets/index-CYPUEp4l.js. public-copy-completion/ holds 520 Chromium +520 Firefox viewport/text states, 40 live rendered-copy checks, 40 no-JS checks, four contextual CRM/email transitions and 16 labelled screenshots. Removed three raw/obsolete public assets after retaining exact recoverable source/evidence copies; a byte comparison proves that all rendered HTML/runtime assets remained identical to that browser-tested candidate.

## Lead integration contract — NOT provisioned
Public frontend configuration fields are VITE_LEAD_ENDPOINT, VITE_LEAD_ENABLED and VITE_PRIVACY_APPROVED. The last two must be explicitly true, and an endpoint supplied, to enable submission. Never put secrets, private API keys, credential-bearing URLs or CRM credentials in any VITE variable. The client rejects non-HTTPS/credential-bearing/fragment URLs, omits cookies, rejects redirects and bounds each request to15seconds; unmount cancels its owner.

POST JSON contains name, one contact, optional service, task, origin page, timestamp and optional UTM fields. Idempotency-Key is fixed across an unchanged retry, with the exact same body. A successful response must be2xx JSON with status=accepted, durable=true and a non-empty server-issued id. Anything else is an error, not success. The server must actually provide durable acceptance, idempotency, validation, abuse controls, retention and approved routing; the browser cannot prove these by itself.

No real backend, recipient, CRM, notifications or analytics vendor was configured. Production enquiry delivery remains blocked until that system and the legal/data scheme are selected, authorized and tested. Local fixtures do not satisfy that criterion.

## Content editing and release
Typed content remains in src/shared/content/siteContent.ts; route metadata/navigation in src/shared/config/routes.ts. This is repository-backed editing, not a CMS/no-code promise. Use the approved change/review process, then repeat tests/lint/build/browser checks. Keep owner-provided founder/case/contact/legal facts separate from invented examples.

docs/ is tracked generated output in this inherited checkout, with source ADRs under docs/adr/. The build preserves ADRs and regenerates the rest. A pre-build backup is retained in manager/artifacts/redesign-sudeo-site/implementation/docs-before-implementation-build.zip. Do not mix local runtime .hermes.md, node_modules, .ssr, raw QA receipts or credentials into a future source commit.

Production publishing and rollback need a separately authorized release decision. A local build, preview, test fixture or source diff does not establish production availability. The complete task stays open until owner inputs, integrations and human acceptance are resolved.