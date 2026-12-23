# Current readiness and historical ownership evidence

## Current implementation override
The source implementation milestone is committed at6a3a5dc on plan/client-telegram-bot, ahead of the published main e9112e8. Backend is no longer a placeholder: app/domain/infrastructure/common, typed API, SQLite/outbox and SMTP are implemented;85tests, lint/format and wheel/sdist checks passed. Frontend has53tests, passing lint/dependency audit/build. Backend Dockerfile and image CI/smoke source exist, but actual image/container/production receipts remain outstanding. This does not claim that these local changes reached main.

The separate bot path is backend/external/tg_bot/, not external/tg_admin/. The latest concrete instruction supersedes the first-scenario draft with greeting-only r4: `/start` replies «Привет всем». Its independent package and real polling process pass against a synthetic loopback API, also from a clean installed wheel. Frontend and bot Dockerfiles plus hosted three-application test CI are prepared; actual image build/boot and remote publication remain unverified. The bot's own OpenSpec store remains distinct from frontend/backend. Browser GitHub login is not Git/API authentication; connector failure is not proof of denied native Git networking. No live Telegram, persistent deployment, merge or full human acceptance is claimed. Old exact6a3 publication/review receipts do not certify new bytes.

The table and checks below describe the historical2026-12-20 ownership checkpoint. Its backend-placeholder and old external paths are not current runtime statements.

## Historical readiness — 2026-12-20

This is an evidence matrix, not a waiver of incomplete tasks or permission to launch services.

| Component | OpenSpec owner | Executable/release state | Remaining gate |
|---|---|---|---|
| Frontend | frontend/openspec | Existing site published: main e9112e8, verify/deploy50627839726 SUCCESS, DNS/HTTPS home/CRM200 | Full redesign still lacks actual server enquiry delivery/analytics, verified founder/client materials, legacy hero normative decision, Safari/native and independent acceptance |
| Backend | backend/openspec | Planning/ownership only; no runnable service, lockfile or target; email recipient confirmed info@sudeo.ru | SMTP/API/provider/sender credential, approved API/data/legal/anti-spam/idempotency and operator/rollback contract before implementation/launch |
| External collection | external/openspec | Collection boundary, not a deployable service | Child applications qualify individually; no umbrella green status |
| Client bot | external/tg_admin/openspec | Registration DRAFT only; no executable bot | Confirmed human native assignee, first client scenario and concrete apply package; protected secret intake/use, tests and runtime target remain separate |

## Technical corrections delivered locally
- Bot draft moved out of frontend; all roots resolve their own config and validate with CLI2.4.1.
- Four strict-validator warnings repaired while preserving the original four normative contract paragraphs verbatim and the exact requirement/scenario heading sequences.
- Publication/push/main-CD tasks whose real effects were read back are synchronized. Missing own GitHub credential and unposted technical PR comment remain truthful open items, not simulated successes.
- No nested Git repository or common develop/openspec. No production source/dependency/workflow changes in this ownership correction.

## Execution boundaries
Subsequent local contact correction restores the real primary form and adds @sudeo_bot;51/51 tests/audit/lint/build and24 compiled Chromium states PASS. Main/production publication above is still the earlier e9112e8. Without approved endpoint/enable/privacy the local form is intentionally unavailable for actual send, not a mailto replacement masquerading as server delivery. See the frontend redesign contact-channels.md. The prior test-confirmation timeout no longer blocks this verified local candidate.
Existing frontend can follow its already-working Pages release path after review of local changes. This does not make the entire original redesign complete. Do not deploy backend/.gitkeep or bot documentation as working services. No host configuration, BotFather, DNS, Telegram calls, real client-data collection, secret consumption, public PR comment, new commit/push/merge or service deployment was performed by this correction. Human acceptance and archive remain separate.

## Evidence
Independent strict validation: frontend8/8; backend1/1; external1/1; bot1/1. Detailed machine receipts and exact pre-edit originals are retained privately in the owning project. Fresh frontend quality-gate receipt is recorded in verification.md after execution. This matrix names missing criteria rather than checking them off to obtain a false deploy-ready result.
