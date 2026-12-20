## ADDED Requirements

### Requirement: Compatible security maintenance
The frontend SHALL resolve reviewed dependency advisories without changing direct dependency majors, React pins, application behavior or delivery thresholds.

#### Scenario: Locked compatible remediation
- **WHEN** the approved review corrections are applied
- **THEN** react-router-dom and terser use the reviewed exact patch versions
- **AND** remaining resolved updates satisfy their declared parent ranges with no overrides or force
- **AND** a clean npm ci and npm ls complete successfully
- **AND** full and production audits report no high or critical findings

#### Scenario: Runtime invariants remain intact
- **WHEN** the updated dependency graph is used
- **THEN** existing tests, lint and full static build pass
- **AND** route, stylesheet and delivery limits remain unchanged
- **AND** browser smoke and limitations are recorded against the exact rebuilt runtime

### Requirement: Blocking dependency gate in frontend CI
The frontend workflow SHALL fail before deployment when the installed locked graph has high or critical audit findings or the audit cannot complete.

#### Scenario: Vulnerable or unavailable audit
- **WHEN** the dependency gate returns a nonzero exit
- **THEN** the verification job fails without continue-on-error
- **AND** its dependent deployment does not execute

#### Scenario: Clean audit and scoped release
- **WHEN** the audit gate and remaining quality gates pass
- **THEN** normal PR verification may complete
- **AND** only the existing authorized main workflow may deploy frontend
- **AND** neither the review comment nor passing CI is human acceptance of the full redesign
