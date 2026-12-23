# Integrate the enquiry API — r3 DRAFT

## Why
The form was present but could not submit. The frontend must consume the real backend receipt without exposing SMTP settings or inventing inbox delivery.

## What Changes
Keep the primary form and verified email/Telegram alternatives. Add a loopback-only same-origin Vite development proxy, narrowly scoped local HTTP transport, existing HTTPS/enable/privacy production gates, durable receipt validation and retained retry input. Backend implementation and its modular FastAPI architecture are owned by backend/openspec/changes/enquiry-email-delivery, not this frontend store.

## Scope and authority
The user explicitly requests the existing form delivery requirement and selects the backend framework/architecture separately. Local execution authority is not editorial approval of these DRAFT files, production configuration or human acceptance. No secrets, screenshots or personal fixture values are included.

## Acceptance
RED→GREEN adapter/config tests; full frontend tests/lint/audit/build; real browser→API receipt; controlled local SMTP evidence supplied by backend; honest errors and no duplicate request on double-click. Production endpoint/provider/privacy/rollout remain separate gates.

## Questions
Production HTTPS endpoint and operational approval remain unresolved.

## Evidence
Actual command/browser receipts are recorded in verification.md.

## Rollback
Revert only the scoped client/proxy changes; preserve unrelated edits, stored enquiries and secret configuration.
