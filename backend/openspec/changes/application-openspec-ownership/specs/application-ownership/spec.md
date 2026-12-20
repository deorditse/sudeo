## ADDED Requirements

### Requirement: Local specification ownership
The root SHALL own its local OpenSpec configuration and requirements without duplicating specifications belonging to another application.

#### Scenario: An application owns its lifecycle
- **WHEN** a change is prepared for this root
- **THEN** its OpenSpec commands resolve this root and its delta validates locally
- **AND** cross-application work links the other owner's change rather than replacing that owner's contract

### Requirement: Deployment remains an evidence gate
Passing specification validation SHALL NOT be represented as proof of runnable services, successful deployment, real recipient delivery or human acceptance.

#### Scenario: Only planning files exist
- **WHEN** no application entrypoint, locked dependencies or authorized runtime target exists
- **THEN** application deployment remains blocked even if the ownership specification validates successfully
