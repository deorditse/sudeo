## MODIFIED Requirements

### Requirement: Minimum enquiry fields
The primary enquiry form SHALL request a name, exactly one contact channel/value, an optional editable service including consultation, and a task description. Name requiredness SHALL be agreed before changing its current validation. The form MUST NOT require both phone and email and MUST NOT upload files in the first version.

#### Scenario: Visitor completes the minimum form
- **WHEN** a visitor provides a name, one usable contact, a service, and a task description
- **THEN** the form is eligible for submission without requesting a second contact channel

#### Scenario: Visitor requests general consultation
- **WHEN** a visitor supplies the agreed required contact and task fields without selecting a service
- **THEN** the form accepts consultation or an empty optional service rather than blocking submission solely for missing service

#### Scenario: Visitor arrives from a service
- **WHEN** a visitor opens the enquiry form from a service CTA
- **THEN** a validated service context is preselected and remains editable without exposing personal data in the location

