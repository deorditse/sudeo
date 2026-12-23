## ADDED Requirements

### Requirement: Durable client acceptance
The frontend SHALL treat only the documented durable accepted receipt as successful submission and retain idempotency for unedited retries.

#### Scenario: An HTTP success is not sufficient
- **WHEN** an endpoint returns success without a durable accepted id
- **THEN** the form reports failure and preserves the user's fields

### Requirement: Scoped development transport
The frontend SHALL allow HTTP only for explicitly selected same-origin loopback development and SHALL retain credential-free HTTPS and enable/privacy production gates.

#### Scenario: Local development without production enablement
- **WHEN** the developer uses the local API proxy
- **THEN** the synthetic form can submit locally without enabling an unconfigured production endpoint
- **AND** external or cross-origin HTTP destinations are rejected before transport

### Requirement: Honest primary form
The form SHALL remain the primary contact method with verified alternatives, bounded requests and pending/success guards.

#### Scenario: Failure and recovery
- **WHEN** the API cannot accept an enquiry
- **THEN** no success is claimed, entered fields remain and a retry is possible
