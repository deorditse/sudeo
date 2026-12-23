## ADDED Requirements

### Requirement: Static frontend test image
The frontend SHALL build from locked dependencies into a non-root static image with no production credentials.

#### Scenario: Route serving
- **WHEN** the test image serves a home route, nested route and health request
- **THEN** it returns the built site and health response on port8080
- **AND** unknown paths return404 instead of an SPA200 fallback

### Requirement: Cross-application CI gate
CI SHALL test separate frontend, backend and greeting-bot containers before the existing Pages release.

#### Scenario: Disposable test rollout
- **WHEN** hosted CI runs on an authorised revision
- **THEN** images are revision-labelled and health and synthetic greeting are verified
- **AND** resources are scoped to that run and cleaned up without production secrets

#### Scenario: Cleanup failure prevents acceptance
- **WHEN** application checks pass but any required scoped cleanup fails
- **THEN** CI exits unsuccessfully and emits no overall successful acceptance receipt
- **AND** all remaining scoped resources still receive cleanup attempts

#### Scenario: Internal test network without published ports
- **WHEN** hosted Linux CI probes the isolated stack
- **THEN** it uses container IPv4 addresses from that exact per-run bridge, restricted to RFC1918 ranges
- **AND** all containers remain on the internal network with no published host ports or added egress network
- **AND** missing or invalid addresses fail before HTTP and scoped cleanup still runs
