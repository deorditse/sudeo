## ADDED Requirements

### Requirement: Durable accepted enquiry
The API SHALL validate and atomically persist an enquiry and its outbox job before returning a durable accepted receipt.

#### Scenario: Safe retry
- **WHEN** the same idempotency key and payload are retried
- **THEN** one enquiry and one job exist and the same receipt is returned
- **AND** a changed payload with that key is rejected

### Requirement: Controlled email delivery
The backend SHALL deliver queued enquiries through a separate SMTP adapter to the fixed recipient with bounded retry and secret-safe errors.

#### Scenario: Local delivery evidence
- **WHEN** a synthetic enquiry is accepted and a real loopback SMTP sink is configured
- **THEN** the worker transfers its message to that sink and persists delivery state
- **AND** this is not reported as production inbox receipt

### Requirement: Safe boundaries
The service SHALL enforce input/body/rate restrictions, dependency direction, verified production TLS and no customer or credential values in ordinary logs.

#### Scenario: Missing production configuration
- **WHEN** the real SMTP or production endpoint is not configured
- **THEN** the system fails honestly without claiming successful production delivery

### Requirement: Modular FastAPI foundation
The backend SHALL expose a general application factory, explicit router registry, typed HTTP schemas and an enquiries bounded context with inward-only DDD dependencies.

#### Scenario: A new feature router
- **WHEN** an independent APIRouter is connected
- **THEN** its endpoint and OpenAPI operation work without changes to enquiry business logic
- **AND** existing durable submission and SMTP tests continue to pass

#### Scenario: Developer API documentation
- **WHEN** development documentation is enabled
- **THEN** the versioned enquiry API documents its body, required idempotency header and receipt
- **AND** production does not implicitly expose docs or duplicate the legacy alias
