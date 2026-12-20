## ADDED Requirements

### Requirement: Separate frontend and backend directories
The repository SHALL keep the existing application under frontend/ and provide a sibling backend/ placeholder without implementing a backend.

#### Scenario: Existing application is moved safely
- **WHEN** the approved relocation is applied
- **THEN** application source, assets, dependencies and application configuration exist under frontend/
- **AND** existing modified and untracked file bytes are preserved
- **AND** the Git repository remains rooted at develop/

#### Scenario: Commands remain functional
- **WHEN** validation runs from frontend/
- **THEN** tests, lint, architecture checks and production build pass, or inherited failures are explicitly distinguished
- **AND** CI paths and developer instructions match the new structure

#### Scenario: Backend is only a placeholder
- **WHEN** relocation is complete
- **THEN** backend/.gitkeep exists and no backend framework, dependency or service is added

#### Scenario: Repository root has a minimal visible surface
- **WHEN** the user's r2 layout and latest r3 ownership correction are applied
- **THEN** the only non-hidden entries at the Git root are README.md, frontend/, backend/ and external/
- **AND** Git metadata remains at the root and both application directories belong to that single repository
- **AND** frontend documentation, rules, license, OpenSpec and ADRs remain available under frontend/
- **AND** backend and external applications own their own OpenSpec stores instead of placing their requirements under frontend/
- **AND** rebuilding the site preserves every source ADR

### Requirement: Publish a privacy-safe final tree through verified CI
The merged repository tree SHALL exclude profile-local context and private management URLs, while preserving required application source and local evidence.

#### Scenario: Explicit PR and merge request
- **WHEN** the owner requests publication and merge
- **THEN** a follow-up commit removes local-only profile context from tracking without deleting its local file
- **AND** public documentation omits private tracker links and host-specific workspace paths
- **AND** exact original planning and evidence bytes remain recoverable outside the public tree
- **AND** current-head CI and required repository protections pass before merge
- **AND** frontend deployment and public read-back are checked separately from PR CI

### Requirement: Application-owned specification stores
Each application SHALL own its OpenSpec configuration and requirements, while the repository retains one Git root and no common root OpenSpec store.

#### Scenario: An external application has its own lifecycle
- **WHEN** a client Telegram bot is planned under external/tg_admin/
- **THEN** its change lives under external/tg_admin/openspec/ rather than frontend/openspec/
- **AND** external/openspec/ owns only collection boundaries, not duplicated bot requirements

#### Scenario: Specification validation is not deployment acceptance
- **WHEN** an owning store validates successfully
- **THEN** runtime, secrets, recipient delivery, production rollout and human acceptance remain separately verified criteria
