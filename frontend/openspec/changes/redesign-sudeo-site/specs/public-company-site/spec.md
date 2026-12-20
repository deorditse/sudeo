## MODIFIED Requirements

### Requirement: Public information architecture
The site SHALL provide the core route inventory defined below, prepared case/legal routes and not-found content, while preserving useful legacy URLs until an approved migration decision. New submissions SHALL use inline confirmation only after documented server acceptance.

#### Scenario: Core route inventory is generated
- **WHEN** the public route graph is built
- **THEN** it includes `/`, `/services`, `/services/ai-agents`, `/services/web-development`, `/services/mobile-apps`, `/services/crm`, `/services/digital-marketing`, `/services/contextual-advertising`, `/services/seo`, `/services/targeted-advertising`, `/services/smm`, `/cases`, `/about`, and `/contacts`

#### Scenario: Visitor opens a public route
- **WHEN** a visitor opens any declared public route directly
- **THEN** the route returns the intended page content with site navigation and footer rather than an unrelated copied page or generic application shell

#### Scenario: Unknown route
- **WHEN** a visitor opens an undeclared route
- **THEN** the site presents a branded not-found experience with a working path back to the home page

#### Scenario: Visitor opens the expanded catalog
- **WHEN** a visitor opens CRM or one of the four new marketing service routes
- **THEN** its own meaningful service content, title, description and H1 are present and it is reachable from catalog and grouped service navigation

#### Scenario: A legacy content URL has no approved migration
- **WHEN** a visitor opens an existing blog, article, case or transactional URL
- **THEN** useful content and routing are preserved rather than silently removed or falsely claimed to redirect at server level


### Requirement: Home page content order
The home page SHALL present the brief0.4 proposition and “Обсудить задачу” action, five client tasks, three service groups (AI/automation, development, marketing), approved cases or marked demos, four work stages, FAQ and enquiry, followed by the footer. It SHALL NOT contain a founders/team block; founders belong on the company page. Home primary CTA SHALL target its own enquiry section and secondary CTA SHALL target projects.

#### Scenario: Visitor reviews the home page
- **WHEN** a visitor proceeds from the first screen through the home page
- **THEN** the required sections appear in the specified order and each service direction links to its detail page

#### Scenario: Visitor follows an enquiry action
- **WHEN** a visitor activates the main discussion action on home or an internal service page
- **THEN** home targets its own form and the internal service targets the contacts form with an editable non-PII service identifier


### Requirement: Service detail content
Each service detail page SHALL explain the client problem, scenarios, work, deliverables, stages, client inputs, evidence, FAQ, enquiry and estimate factors without unapproved prices or guarantees. The catalog SHALL group AI, web/mobile/CRM and marketing into three directions with the specialized scenarios below.

#### Scenario: Visitor evaluates business AI scenarios
- **WHEN** a visitor opens AI agents
- **THEN** sales, marketing and analytics each explain the initial task, agent action, result, data/integrations and human-control boundaries

#### Scenario: Visitor evaluates a service
- **WHEN** a visitor opens any service detail page
- **THEN** the page contains every required decision-support section and avoids invented fixed prices, delivery dates, or results

#### Scenario: Visitor evaluates AI automation
- **WHEN** a visitor opens the AI agents page
- **THEN** the page additionally explains permitted knowledge sources, integrations, action controls, human handoff, logging, testing, and support boundaries

#### Scenario: Visitor compares CRM approaches
- **WHEN** a visitor opens the CRM page
- **THEN** custom development and ready-made implementation have distinct suitable situations, work and results without invented vendor commitments

#### Scenario: Visitor compares marketing channels
- **WHEN** a visitor opens marketing overview or a channel page
- **THEN** the overview explains channel selection and all four channel pages contain the common service sections without invented platform, price or performance promises

