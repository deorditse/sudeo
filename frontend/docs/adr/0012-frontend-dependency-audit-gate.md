# ADR 0012: Compatible security updates and a blocking frontend audit gate

- **Status:** Implemented and locally verified under the explicitly requested bounded review corrections; independent acceptance and external release are separate.
- **OpenSpec change:** `fix-frontend-review-findings`
- **Preserves:** ADR0007 runtime pins, static rendering, CSS graph and delivery thresholds.

## Context

The existing locked dependency graph has high/critical advisories even though install, tests and build pass. The lockfile itself was only relocated by the frontend PR, so these versions are inherited rather than a newly introduced dependency regression. The owner requested implementing the reported review corrections.

## Decision

- Use exact patch pins react-router-dom7.18.8 and terser5.51.4, and compatible resolved security updates within existing direct dependency majors/ranges.
- Preserve React/react-dom19.1.0, the TypeScript5.8 range, application source/API behavior and delivery thresholds.
- Review internal graph changes explicitly: the updated typescript-estree8.76 parent declares minimatch^11.0.1. An upstream internal major is not a direct API upgrade; validate all parent constraints with npm ls and the existing full gates. Do not conceal it or add overrides/force.
- Add check:dependencies as npm audit --audit-level=high over the full locked install, including development/build tools. Run it immediately after npm ci in CI. Failures are not suppressed; the existing deployment already requires the verification job.
- Record full/production JSON audit results, actual clean install/test/lint/build and browser smoke against the exact runtime. A green build is not a security audit or independent human acceptance.

## Alternatives

- Ignore audit because dependencies were inherited: rejected as inadequate release verification.
- Blind audit fix --force or a direct major migration: excluded from this bounded maintenance scope.
- Audit production packages only: insufficient for the build pipeline, which also executes development tools.
- Change budgets or React pins to accommodate the update: excluded; preserve and verify the existing contract instead.

## Consequences

Advisory-service unavailability or future high/critical findings stop CI rather than silently permitting deployment. Dependency metadata can change independently of source; do not treat today's clean report as a permanent guarantee. Moderate findings, if any, must still be recorded even though this gate blocks at high. Updating the runtime invalidates automatic reuse of historical browser/performance acceptance. This change does not configure a backend, real lead recipient or production analytics and does not close the parent redesign.

## Rollback

Restore only the saved manifest/lock/workflow/static-output delta or revert the scoped follow-up commit through normal Git history. Do not overwrite unrelated work, relax protections, disable TLS/audit failures, or rewrite the published feature branch.
