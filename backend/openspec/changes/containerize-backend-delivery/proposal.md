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

## R2 execution boundary
The user's explicit follow-up, after the audit, instructs completion and delivery through a PR. Continue the bounded repository-local image/CI implementation under that instruction: digest-pinned Python image, frozen runtime-only dependencies, non-root execution, persistent data directory, actual image boot/replacement smoke and downloadable exact-SHA image artifact. The package remains an editorial planning record, not an assertion of human file acceptance. Target-specific production activation remains blocked on the confirmed host/ingress/secret bindings and operator preflight; do not insert a placeholder deploy job or infer merge authority. The bot remains separate and unresolved rather than being silently counted as implemented.

## Paired greeting-only test continuation
The latest explicit test instruction pairs this existing backend image/persistence smoke with frontend containerize-frontend-delivery and bot add-client-telegram-bot r4. Disposable GitHub-hosted CI tests separate application images and a labelled synthetic Telegram fixture. Backend data/API/SMTP behavior is unchanged; production-target and live-recipient gates remain open. No old exact-source review is attributed to the new CI changes.
