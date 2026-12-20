## ADDED Requirements

### Requirement: Isolated client bot project
The system SHALL keep the approved client Telegram bot in `external/tg_admin/` as an independently installable application within the existing Git repository.

#### Scenario: Repository boundaries
- **WHEN** the bot project is installed and tested
- **THEN** its dependency environment, tests and own OpenSpec store are independent of frontend and backend
- **AND** no nested Git root or automatic bot deployment is introduced

### Requirement: Approved client workflow
The bot SHALL implement only the explicitly approved first client workflow and authorization model.

#### Scenario: Missing product decision
- **WHEN** the client workflow or responsible human has not been confirmed
- **THEN** implementation and dispatch remain blocked
- **AND** no client-data collection, recipient or administrative access is invented

### Requirement: Secret-safe configuration and verification
The bot SHALL keep credentials and client data out of source, tests, exception output and ordinary logs.

#### Scenario: Missing credential
- **WHEN** required configuration is absent or invalid
- **THEN** startup fails safely without displaying the supplied credential

#### Scenario: Offline evidence is not live delivery
- **WHEN** synthetic Update tests pass using mock Telegram transport
- **THEN** the receipt identifies those tests as offline
- **AND** no live polling, message send or real recipient delivery is claimed
