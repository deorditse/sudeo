# enquiry-email-delivery — FastAPI DDD/TDD delivery slice

## Why
The enquiry UI is present but disabled and cannot deliver mail. The user explicitly requests actual implementation against the existing lead-capture specification, choosing FastAPI, DDD and TDD. This continues the existing website task; an unavailable submit button is not acceptance.

## What Changes
Backend owns a FastAPI API and durable SQLite outbox with pure domain validation, application use-cases/ports and SQLite/SMTP adapters. Frontend owns API integration and a dev-only same-origin loopback proxy; production remains credential-free HTTPS and explicitly configured. Recipient is fixed to info@sudeo.ru server-side. Implement vertical RED→GREEN slices, actual API/SQLite/restart/SMTP integration, input/error/idempotency/abuse boundaries, and a reproducible locked Python project.

## Scope and authority
Direct user request selects FastAPI+DDD+TDD for the existing email-delivery requirement. The existing direct user request bounds local implementation/verification only; this DRAFT package does not itself grant host administration, production configuration, real outbound mail, credential intake, legal approval, bot runtime or new GitHub permissions. No user screenshot/personal form data is copied into fixtures.

## Acceptance
Durable receipt only after atomic persistence, retries and stable idempotency, rate/body/input restrictions, separate SMTP worker, fixed recipient/header safety, secret-safe configuration, real local SMTP sink receipt, frontend browser→API→SMTP proof using synthetic data, unchanged frontend gates and independent review. Real production inbox delivery/deploy are separate blocked criteria.

## R2 — modular FastAPI project
The user's explicit follow-up selects a general extensible FastAPI project, not an SMTP-only script. Use src/sudeo_backend, an application factory, shared core/lifecycle/settings, an API router registry and a self-contained enquiries bounded context (domain/application/infrastructure/api). Add typed request/response schemas, a versioned API and a compatibility route for the current frontend. Keep transport and persistence outside business logic. Prove a new router can be added without modifying enquiry business code; retain all delivery tests. R2 files remain an editorial DRAFT; the user's concrete implementation instruction is recorded separately and is not misrepresented as file approval or production acceptance.

## Questions
Production SMTP/provider/sender/credentials and target/operator remain unresolved; they do not prevent local code and controlled SMTP tests.

## Evidence
Initial state: screenshot shows unavailable form; backend has ownership docs only. Execution receipts go in verification.md after actual runs.

## Rollback
Revert only this feature's code/config/docs; do not rewrite history or delete persisted production enquiries. Keep database and secrets outside Git. No schema-destructive migration is included.
