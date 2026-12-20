# Fix frontend review findings

## Why
The current PR contains profile-local/private references, and the unchanged inherited dependency lock reports high/critical advisories. The user explicitly requested posting the review to the PR and starting the reported corrections during the already-approved frontend execution.

## What Changes
- Retain the existing privacy cleanup; post only a public-safe technical review through the authorized provider identity.
- Pin react-router-dom7.18.8 and terser5.51.4; refresh vulnerable resolved dependencies within existing direct major ranges, preserving React19.1.0 and TypeScript5.8.
- Permit upstream internal dependency changes only when declared by the compatible parent and verified by npm ls; no overrides/force or unrelated direct-major upgrades.
- Add a blocking full-install npm audit --audit-level=high gate after npm ci in the frontend workflow.
- Preserve route/output, frontend API behavior, accessibility and existing delivery limits.

## Impact
Only frontend manifest/lock, root CI workflow, regenerated static assets and governing documentation are in scope. No backend, provider/permissions change, automatic merge/deploy, acceptance or archive is authorized by this maintenance package. A major direct dependency or security/topology rewrite requires a new decision.
