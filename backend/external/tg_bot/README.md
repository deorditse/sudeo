# SUDEO greeting Telegram bot

Independent Python3.13 application at `backend/external/tg_bot/` in the single repository. Its own [OpenSpec](openspec/changes/add-client-telegram-bot/proposal.md) defines the requested test scope.

## Behavior
`/start` replies exactly **Привет всем**. Unrelated text and unknown commands are ignored. No admin commands, CRM, payments, LLM or customer-intake workflow.

## Checks
From this directory:
```sh
uv sync --frozen --python 3.13
uv run --no-sync pytest -q
uv run --no-sync ruff check .
uv run --no-sync ruff format --check .
uv build
```
Tests dispatch genuine aiogram Updates and start the real polling process against a labelled loopback synthetic Bot API. This is not a real Telegram send. The separate package/image does not import backend internals.

## Runtime
After protected injection of `TELEGRAM_BOT_TOKEN`, run `uv run --no-sync sudeo-bot` or the image's default command. Never place the token in command arguments, Git, Docker build args, screenshots or ordinary logs. Missing/invalid configuration exits2 with a fixed message; startup failure exits1 without a traceback. SIGTERM stops polling gracefully. Only one poller may use a real token. The application does not delete webhooks or pending updates.

The default endpoint is `https://api.telegram.org`. A custom origin is rejected except explicit `SUDEO_BOT_TEST_MODE=true`, the fixed non-secret synthetic token used in tests, and an exact loopback or `telegram-fixture` origin with port. Never inject a real token in fixture mode. There is no token creation or live activation in this source change.

Readiness marker `/tmp/sudeo-bot-ready` records successful initial getMe and is removed on exit; it is a startup/process check, not a guarantee of continued Telegram availability or delivery. Ordinary framework/update logging is intentionally disabled to avoid token/PII disclosure.

## Container test and rollback
The Dockerfile uses frozen production dependencies, UID10001, pinned base and revision label. The root CI tests three separate application images on a private disposable hosted-runner network; an additional fixture container is synthetic test infrastructure, not a production service. No real Telegram or SMTP secrets are used. Tested image archives are retained7days if CI actually succeeds. Existing Pages deployment now waits for this test gate.

`ci-cd/test_stack.py` at repository root refuses non-hosted/nonmatching contexts before Docker. Persistent hosting, live token use, public HTTPS read-back and human acceptance are separate gates. Stop only the owning test processes/containers for rollback; do not alter BotFather, webhook settings or unrelated services. Source preparation and local fixture PASS do not prove hosted container execution.
