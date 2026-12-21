# Containerize backend delivery — DRAFT r1

## Why
The user requests a separate backend container, a required CI/CD stage, then push and a new PR. Backend tests exist, but the current workflow deploys only static frontend to GitHub Pages. Pages cannot run the API.

## What Changes
Prepare one non-root backend application image, persistent SQLite storage outside the checkout, runtime-only SMTP secrets, health/readiness checks, immutable commit/image provenance and rollback. PR checks verify the backend and image; production activation is a separate protected stage after integration, not on pull_request. Preserve frontend Pages delivery and require backend checks before release.

## Authority and boundaries
This is a planning package, not approval of a concrete topology or proof of rollout. Publication instruction is recorded; no merge/auto-merge is requested. Host Docker operations, protected environment/secret setup and production routing belong to assistant_deor through the canonical decision surface. Existing unrelated edits/deletions are excluded. Telegram bot is separate scope and is not launched by this backend release.

## Unresolved decisions
Confirm target host/operator route, image registry and deployment transport, public API URL/TLS and frontend wiring, SMTP provider/sender/secret references, persistence and data policy. Retrieve existing SUDEO bindings before asking for new infrastructure. Do not copy CARGI deployment settings.

## Acceptance
Exact-head backend/frontend checks, image build and boot verification, persistent storage across replacement, working API/readiness, real approved SMTP receipt, public frontend-to-API verification, protected main-only deploy and proven rollback. No criterion is complete from a DRAFT or YAML alone.
