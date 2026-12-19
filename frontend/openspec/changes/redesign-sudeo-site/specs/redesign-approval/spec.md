## ADDED Requirements

### Requirement: Staged design and delivery approval
The redesign SHALL use the exact source brief0.4 and an approved revision of the proposal/design/deltas before production implementation. Home and one representative service prototype with mobile states SHALL be accepted before restyling all production routes. Separate archive, merge and deployment gates SHALL remain in effect.

#### Scenario: Only planning is complete
- **WHEN** the feature branch and proposal artifacts exist but the concrete package is not approved
- **THEN** production code is unchanged and the team requests approval of that exact package rather than inferring it from a generic start instruction

#### Scenario: Prototype direction is not accepted
- **WHEN** the package is approved but the home and service visual direction has not been accepted
- **THEN** the prototype is prepared and reviewed before production restyling begins

### Requirement: Honest full-scope acceptance
The complete redesign SHALL NOT be declared accepted merely because local frontend checks pass. Owner-approved content, verified founders and evidence, actual recipient/server delivery, selected analytics/consent/legal scheme, migration map, responsive/browser checks and the handover SHALL each have explicit evidence or an unresolved blocker.

#### Scenario: A required integration is missing
- **WHEN** the frontend is code-complete but real enquiry receipt or another required owner integration is unverified
- **THEN** the delivery matrix distinguishes implementation, content readiness, production integration and production verification and leaves complete task acceptance pending
