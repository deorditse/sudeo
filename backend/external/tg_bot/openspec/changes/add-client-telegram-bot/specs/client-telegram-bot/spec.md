## ADDED Requirements

### Requirement: Isolated client bot project
The system SHALL keep the greeting bot as an independently installable application in `backend/external/tg_bot/` within the single Git repository.

#### Scenario: Repository boundaries
- **WHEN** installing the bot
- **THEN** it uses its own lock, tests, package and OpenSpec store without importing backend internals

### Requirement: Greeting-only workflow
The bot SHALL reply exactly `Привет всем` to `/start` and implement no other client workflow.

#### Scenario: Start command
- **WHEN** an aiogram dispatcher receives a valid `/start` update
- **THEN** one greeting is sent to the originating chat

#### Scenario: Unrelated input
- **WHEN** unrelated text or an unknown command arrives
- **THEN** no response or extra workflow is triggered

### Requirement: Secret-safe configuration and verification
The bot SHALL fail safely on invalid configuration and keep credentials and update contents out of ordinary output.

#### Scenario: Missing credential
- **WHEN** the token is missing or malformed
- **THEN** startup exits with a fixed error without displaying the supplied value

#### Scenario: Synthetic transport isolation
- **WHEN** the local or CI fixture origin is selected
- **THEN** only explicit test mode with the fixed synthetic token permits that origin
- **AND** passing fixture checks is never reported as real Telegram delivery

#### Scenario: Runtime lifecycle
- **WHEN** polling starts and later receives termination
- **THEN** readiness is recorded only after getMe and removed during graceful shutdown

### Requirement: Independent test image
The system SHALL verify the non-root bot image alongside separate frontend and backend images in disposable CI without production secrets.

#### Scenario: Test rollout
- **WHEN** the authorised revision executes in hosted CI
- **THEN** image identity, health and synthetic greeting are checked before test success
- **AND** cleanup is limited to that run's resources
