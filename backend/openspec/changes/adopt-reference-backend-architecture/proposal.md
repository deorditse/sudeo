# Adopt reference backend architecture — DRAFT r1

## Why
The user supplies ARCHITECTURE-2.md as the required backend architecture during ongoing SUDEO delivery. The current backend is arranged as src/sudeo_backend/modules/enquiries; this does not match the requested app/domain/infrastructure/common top-level ownership. Adopt the reference's engineering structure without copying the Generator product or its integration assumptions.

## What Changes
Migrate the existing enquiry/SMTP backend into src/app (API, config, use_cases, run and version), src/domain (entities and Protocol contracts), src/infrastructure (SQLite and SMTP adapters), and src/common (typed settings, configuration sources and lifecycle utilities). Keep one Git root, one application-owned OpenSpec and an independently developed bot under backend/external/tg_bot.

Use Python 3.13 as the primary runtime, FastAPI/Uvicorn/Pydantic, uv/frozen lock, Ruff, full executable tests and a non-root image with persistent SQLite. Adopt public TOML configuration through Dynaconf plus optional development dotenv loading, with injected environment taking precedence and no production dotenv files. Keep SMTP secrets runtime-only. Add Makefile targets that actually run the test suite. Update packaging, imports, factory path, Docker, smoke and CI together.

## Scope and approval
The user has selected the reference architecture. This package makes the concrete migration and deviations explicit; the selected reference is not a claim that this newly authored package has already been accepted. Material structural/settings changes require one consolidated pre-implementation decision through the configured approval surface. Inventory/specification is allowed now. Do not publish the prior architecture as the requested final delivery, merge or activate production while this replacement is unresolved.

## Non-goals
No pharmaceutical generation, Pandoc, LangChain/LangGraph, XLSX, vn1 shared packages, authentication service, API Gateway, Nginx or production topology is added merely because the example uses them. No DEV admin identity or trusted user header bypass is copied. This is not a request to implement new business features in the bot. Existing durable form/SMTP requirements remain mandatory.

## Acceptance
Approved ownership mapping, observed architecture/config RED→GREEN tests, preserved public API and SQLite data contracts, full regressions, wheel installation outside checkout, controlled browser/API/outbox/SMTP proof, exact-source image smoke, matching entrypoints and CI checks. Push/new PR and hosted exact-head checks are separately verified; merge, activation and real inbox acceptance remain separate gates.
