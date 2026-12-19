# SUDEO site redesign — revision 2 DRAFT

Tracking: maintained in the private project tracker; its URL is omitted from this public copy.
Branch: `feature/31-sudeo-redesign`
Source: brief 0.4, comment1550/asset285, SHA256 `c36de99845e1143b2bb51aaef7e678e4755cf3eb702a50bcec9db2380731d206`.
Approval: NOT APPROVED. Implementation and prototype approval remain separate; no production code is changed by this proposal.
Canonical approval artifacts are retained in private project documentation. This public copy omits host-specific workspace paths.

## Why
The approved service inventory now includes custom/ready-made CRM and four marketing services. The supplied brief proposes three service groups, five client tasks, a new home copy and no founders block on the home page. Existing canonical requirements still describe four directions and a home team block, so implementing against the archived launch change would be contradictory.

## What Changes
- Agree the proposed positioning, 14 core routes, home/service copy, migration treatment, and prototype scope against the actual brief.
- Prepare home and service prototypes with mobile states after this revision is approved; require visual approval before implementation across routes.
- Add CRM, contextual advertising, SEO, targeted advertising and SMM pages; preserve existing useful URLs and the existing architecture.
- Implement the specified grouped navigation, home block order and contextual enquiry flow under TDD after the applicable gates.
- Keep real case/founder/contact/legal/server/analytics inputs visible as unresolved delivery criteria, never fabricated substitutes.
- Add a repeatable requirements-to-evidence matrix and preserve existing semantic, motion, prerender and delivery contracts.

## Impact
Production candidates: shared typed content and routes, application route configuration, home/services/service/about/contacts pages, header/footer/lead form widgets, artifact checks and new contract tests. No dependency upgrade, CMS, hosting migration or production mutation is proposed. Existing accepted ADR0001–0008 remain unless a specific later approved decision supersedes them. Update the stale active-change pointer in AGENTS.md only as part of approved documentation changes.

## Approval and delivery boundaries
Approval of this exact r2 package authorizes local prototypes and the bounded local implementation only after prototype acceptance; it does not approve later archive, merge, production deployment, external test messages, analytics vendor, legal text or publication of unknown company facts. The complete task cannot be accepted while delivery to the real recipient and required content/integration inputs are missing. Priority, deadline and independent acceptor are not invented.
