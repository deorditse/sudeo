# Greeting-only r4 verification

## Scope
Latest explicit request: `/start` replies exactly `Привет всем`, plus separate-container test rollout. This resolves the historical missing first scenario, not the broader client-service product or persistent hosting.

## Executed locally
- RED: missing greeting module; GREEN: genuine aiogram Dispatcher/Router sends exactly one SendMessage to chat42. Unknown text/command ignored.
- RED: missing configuration module; GREEN: fixed errors, token excluded from repr, arbitrary origins and real-looking synthetic token to fixture rejected.
- RED: process never ready before runtime implementation. GREEN: actual HTTP getMe/getUpdates/sendMessage against labelled loopback fixture; SIGTERM exit0 and readiness removed. Fixture adjusted to installed aiogram BotFullInfo schema, not a fictional live response.
- Package: frozen uv lock, Python3.13, aiogram3.34.0. Wheel and sdist build pass. Separate clean environment installed hashed frozen runtime dependencies and built wheel; all3 process tests pass outside source cwd.
- Bot suite12/12 passes, Ruff lint/format pass. Includes fixed CLI errors on malformed config and failed getMe, stale marker cleanup, refusal of non-hosted Docker execution and image/CI source contracts.
- Independent source review found fail-fast cleanup and stale summaries. Cleanup was reproduced RED then fixed GREEN: all scoped removals attempted and partially created container names registered before run. Two targeted regression tests pass. No local Docker calls occur in these transport-stubbed cleanup tests.
- Fresh backend85/85 tests, lint/format/wheel/sdist PASS; frontend53/53 tests, lint, dependency audit and complete20-route build PASS. Frontend source/UI behavior unchanged by container packaging.

## Prepared, not executed remotely
Separate pinned non-root bot/frontend images, existing backend image, hosted CI build/boot/health/route404/synthetic-greeting/shutdown smoke and exact image archive/checksum/receipt upload are source-prepared. Actual Docker build/boot, remote branch/PR/head CI and image receipt have not run. Tests of Docker source are not actual image acceptance.

## Remaining gates
A fresh own-Vault publication-auth probe did not execute because native consent timed out; no retry or alternate credential discovery was performed. Historical browser login is not Git/API authentication. No real Telegram token consumed, live Telegram/SMTP message, persistent host activation, merge, acceptance or archive. Publication and hosted rollout remain open. Local fixture evidence must not be reported as real Telegram delivery.
