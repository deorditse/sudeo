# Telegram greeting bot — r4, bounded test implementation

## Why
The requester now explicitly instructs implementation of a single greeting and test rollout under the existing privately tracked SUDEO31 task. This supersedes the unanswered workflow portion of registration draft r3, not the broader client-service product or its separate human assignment.

## What Changes
- Independent Python 3.13 application using pinned aiogram 3, its own lock, tests and image.
- `/start` replies exactly `Привет всем`; other input is ignored.
- Frozen non-root image and separate CI verification, paired with frontend containerize-frontend-delivery and backend containerize-backend-delivery.
- Test rollout means disposable GitHub-hosted CI containers with a labelled synthetic Telegram API fixture. No live token or production host is implied.

## Scope and authority
The latest direct instruction approves this concrete greeting-only implementation/test delta. No intake, CRM, payments, LLM, administrative commands, webhook mutation or production cutover. The older broader client-bot draft is retained in private evidence; it is not falsely marked delivered.

## Acceptance
- Reproducible install, wheel, tests and lint.
- Actual aiogram dispatch returns the exact greeting and ignores unrelated messages.
- Missing/invalid token fails without exposing it; runtime errors do not print updates or tokens.
- Graceful polling shutdown; health evidence after getMe, removed on exit.
- Independent image; CI builds all three apps and verifies ephemeral test boot and greeting with synthetic transport.
- Remote execution and live Telegram remain separate unclaimed gates until observed.

## Rollback
Stop only the scoped test processes/CI containers. No persistent customer data, webhook change or external resources are created by local fixtures. Preserve existing source and history.
