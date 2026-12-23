## ADDED Requirements

### Requirement: Reproducible isolated backend container
The backend SHALL run in one non-root application container built from reviewed source with frozen dependencies, runtime-only secrets and persistent enquiry storage outside the image and checkout.

#### Scenario: Container replacement
- **WHEN** the backend container is replaced by a compatible release
- **THEN** persisted enquiries and pending outbox work remain available
- **AND** the release records the exact source SHA and immutable image digest

#### Scenario: Build isolation
- **WHEN** the image is built
- **THEN** credentials, local virtualenvs and runtime databases are excluded
- **AND** required verification inputs are available

### Requirement: Verified protected backend delivery
CI/CD SHALL verify the backend and container on pull requests and SHALL activate only the reviewed immutable artifact through a protected, confirmed deployment target after integration. Frontend Pages delivery SHALL remain separate.

#### Scenario: Pull request
- **WHEN** an untrusted pull request runs checks
- **THEN** backend tests and container checks run without production secrets
- **AND** production is not activated

#### Scenario: Production activation
- **WHEN** an authorised release is activated
- **THEN** target identity, storage, runtime secret references and TLS routing have passed preflight
- **AND** readiness, exact image identity and the required public API flow are read back
- **AND** failure triggers the tested schema-compatible rollback without losing accepted enquiries

#### Scenario: Missing target
- **WHEN** required deployment bindings or authority are missing
- **THEN** deployment remains explicitly blocked rather than reporting a skipped or placeholder job as a successful rollout
