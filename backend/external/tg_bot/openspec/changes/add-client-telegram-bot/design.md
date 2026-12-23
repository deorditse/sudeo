# Greeting-only test design r4

Standalone installable `sudeo_bot` package in backend/external/tg_bot; never import backend internals. aiogram Router/Dispatcher owns `/start`, MemoryStorage is not a durable queue. Long polling does not delete webhooks or pending updates and must have one consumer per real token.

Default Bot API origin is official Telegram HTTPS. Custom HTTP origins are permitted only in explicit test mode with a synthetic fixed token, loopback or the exact CI fixture name; a real token cannot be sent to a fixture. No secrets in Docker build args, client bundles, ordinary logs or tracebacks. CLI emits fixed errors only; suppress framework logs which can contain user text or request URLs.

CI creates disposable frontend/backend/bot containers plus a labelled transport fixture, not a fourth production service. Backend retains independent SQLite persistence smoke. Frontend serves the prerendered site as static content on an unprivileged port. Existing HTTPS/privacy enquiry gates are not weakened. No persistent hosting destination, live Telegram delivery or production SMTP acceptance is inferred.

Official framework references: https://docs.aiogram.dev/en/latest/dispatcher/long_polling.html and https://docs.aiogram.dev/en/latest/dispatcher/filters/command.html. Resolve exact supported dependency version against PyPI and frozen lock before tests.
