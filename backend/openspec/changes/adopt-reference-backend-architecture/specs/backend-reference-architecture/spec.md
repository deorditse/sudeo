## ADDED Requirements

### Requirement: Reference-aligned layer ownership
The backend SHALL use src/app, src/domain, src/infrastructure and src/common, with API, use cases, domain contracts and external adapters separated according to the supplied architecture reference, adapted to the enquiry domain.

#### Scenario: Dependency boundaries
- **WHEN** architecture checks enumerate all runtime modules
- **THEN** domain and use cases do not import frameworks, configuration loaders or I/O adapters
- **AND** deliberately invalid imports fail the guard
- **AND** app composition explicitly assembles adapters while routers receive use cases

#### Scenario: No unrelated Generator features
- **WHEN** the enquiry backend adopts the reference
- **THEN** it does not gain pharma, LLM, document-conversion, gateway or DEV-admin behavior merely from the example
- **AND** external bot source is not imported directly by backend modules

### Requirement: Configuration and startup safety
The backend SHALL combine public mode-specific TOML defaults and explicitly selected development dotenv with highest-priority process environment, validate typed settings without exposing secrets and start persistent resources only through application creation and lifecycle.

#### Scenario: Platform secret precedence
- **WHEN** development dotenv and process environment define the same key
- **THEN** the process environment wins
- **AND** production refuses development dotenv loading
- **AND** representations and errors do not disclose secret values

#### Scenario: Side-effect-free imports
- **WHEN** app, use cases or settings modules are imported without a runtime configuration
- **THEN** they do not open SQLite, connect to SMTP or start a server

### Requirement: Compatible enquiry delivery after migration
The reference-aligned backend SHALL preserve the existing public request, durable receipt, idempotency, rate-limit and fixed-recipient contracts and the SQLite schema/data without destructive migration.

#### Scenario: Durable regression
- **WHEN** an existing correctly configured synthetic enquiry is submitted and retried after restart
- **THEN** it retains its idempotent durable receipt and existing data
- **AND** controlled SMTP delivery uses the same fixed server recipient

#### Scenario: Safe HTTP errors
- **WHEN** an enquiry is invalid, oversized, rate limited or cannot be persisted
- **THEN** compatible error codes and statuses are returned without echoing PII
- **AND** structured request/service metadata does not create an authentication bypass

### Requirement: Reproducible reference runtime and delivery
Python 3.13 SHALL be the primary runtime. Wheel, guarded launch command, factory entrypoint, container and CI SHALL agree on the new layout, use frozen dependencies and derive the service version from one project source.

#### Scenario: Installed artifact
- **WHEN** the wheel is installed in a clean environment outside the checkout
- **THEN** all runtime namespaces and configuration resources are present
- **AND** the factory serves the documented API without source-directory assumptions

#### Scenario: Actual verification
- **WHEN** the delivery candidate is evaluated
- **THEN** Makefile invokes actual tests and architecture checks
- **AND** image smoke verifies non-root readiness and persistence across container replacement
- **AND** PR, hosted CI and production activation are reported as distinct verified stages
