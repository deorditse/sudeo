# Design — revision 2 DRAFT

## Current architecture and constraints
React19 + TypeScript + Vite; build-time prerendering; typed content; lazy routes; `app → pages → widgets → shared`; shared Page/MainContent/Container and spacing primitives; mobile-first 451/960 breakpoints. Keep consolidated CSS, stable hydration geometry, reduced-motion and ADR0007 budgets (95KiB eager gzip and at most eight pre-paint stylesheet requests). No CMS/no-code editor is claimed. `docs/` is generated output except `docs/adr/`; source requirements and evidence live in openspec/ and manager/, not in generated docs/.

The launch change is archived; the AGENTS active pointer is stale. Do not edit historical approval records or interpret the archive as r2 approval.

## Route and content contract
| Route | Responsibility | Required content |
| --- | --- | --- |
| / | home | proposition; five client tasks; three groups; approved evidence; four stages; FAQ; enquiry; no founder block |
| /services | catalog | all three groups, complete service destinations, help choosing |
| /services/ai-agents | AI | sales/marketing/analytics scenarios; sources, integrations, human control, pilot and support limits |
| /services/web-development | web | client task, deliverables, work, examples, stages, inputs, estimate factors, FAQ, enquiry |
| /services/mobile-apps | mobile | client/user scenarios, platform selection boundary, integrations, common service sections |
| /services/crm | CRM | custom development versus ready-made implementation; discovery, data, integration, rollout and selection help |
| /services/digital-marketing | marketing overview | four channels, choice/combinations, website/CRM/analytics connections, evidence, process, enquiry |
| /services/contextual-advertising | contextual advertising | client task, campaign preparation/management and measurement; no unapproved platforms, rates or promises |
| /services/seo | SEO | search task, scoped work/stages/results and measurement, common service sections |
| /services/targeted-advertising | targeted advertising | audience/material/campaign/measurement boundaries, common service sections |
| /services/smm | SMM | social presence/content/work outputs, no invented platform or volume commitments |
| /cases | evidence listing | real cases distinct from demos; no empty groups; only prepared materials |
| /about | company | two verified founders, their roles and prior experience distinguished from SUDEO work; missing data blocks final acceptance |
| /contacts | contact | verified channels, short form, next action, agreed response time/legal identity only when supplied |

Common service sections: hero/client problem/CTA; situations; work and deliverables; approaches/scenarios; evidence; stages and client inputs; estimate factors; FAQ; contextual enquiry/verified alternative contact. Links across services are optional complements, not mandatory bundles.

## Home composition and copy
Use the source brief's proposed home H1, supporting text, five client-task cards, three groups and four-stage process without treating them as already publication-approved. Hero primary action goes to the home form and secondary action to projects. No founder block on home. Until evidence is approved, existing explicitly labelled demo may remain as a demonstration, not a fictional client result. Visual direction must be decided on the home and one service prototype, including mobile states, before the rest of the pages are restyled. No new design tokens, theme replacement or hero behavior removal is silently approved by this planning package.

## Navigation
Header: services, projects, company, contacts, discuss-task action. Services opens by activation and groups AI/automation, development (web/mobile/CRM), marketing (overview/four channels), plus all-services link. Escape/outside activation and visible focus remain. On internal pages CTA targets contacts form, optionally selecting the source service using a validated non-PII service identifier. Form permits editing the context. Footer contains agreed service groups and verified contact/legal links. Prototype must show keyboard/touch/mobile states.

## URL migration policy
Retain current /, /services and four old service routes, /cases, /cases/knowledge-agent-demo, /about, /contacts, /privacy, /blog and /blog/how-to-start-ai-pilot. Add the five new service URLs. Preserve /success as compatibility only until an explicit decision; new success is inline and only after server acceptance. Blog/menu removal and redirects are decisions to resolve before applying any destructive migration. No unsupported server301 claim on static Pages. /404 stays routable, non-indexable and helpful.

## Enquiry and integrations
Fields: name (requiredness unresolved; keep current validation until resolved), one contact, optional service/consultation, task; approved consent if required by the actual data scheme. Client validation and preserved values on failure, pending lock/idempotency and accessible status. Server success must mean documented durable acceptance, not simulated local state. With no configured endpoint retain truthful unavailable state; that is safe development behavior, not completion of the full brief. No PII in URL/event/log payloads. Real recipient, endpoint/server-side validation/abuse controls/storage/retention, legal texts and analytics/consent are owner inputs and separately approved integration work.

## Verification
TDD uses real-shaped route/content/form contracts first; introduce a test command/runner only under the approved package. Existing architecture/lint/build and negative checks remain. Test 360,390,768,1280,1440 plus existing breakpoint regressions; keyboard/reduced motion/no-JS; home/service/contact browser flow. Chrome/Safari/Firefox availability must be reported honestly. Baseline budgets remain; agree Lighthouse environment and numeric full acceptance targets rather than weaken inherited budgets. Full delivery needs actual recipient read-back, owner-approved content and independent human acceptance.

## Open decisions
Approve r2 and proposed structure/copy; then visual prototype. Confirm name requiredness, blog/menu and success compatibility, desired case/founder assets, contacts/recipient, legal/operator/retention, analytics/consent, performance conditions, deadline/priority and independent acceptor. Routine local technical verification does not require another broad approval once its exact package is approved.
