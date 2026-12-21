# Design — adapted reference, DRAFT r1

## Reference and provenance
User-supplied ARCHITECTURE-2.md is the structural reference, not a requirement to clone Generator business logic. Reference SHA256: 5ed7df977f0f2570073cc44b3b88ca4085c64a223a6c576a4a6e08c3737503c4. The file's comments about old version duplication, import-time SQLite, fake HTML validation, dotenv override=True and ignored tests are pitfalls to avoid, not patterns to reproduce.

## Target ownership
```text
backend/
  src/
    app/
      api/
        api.py                 # create_app composition factory
        errors.py
        middleware.py
        routers/{enquiries,health}.py
        schemas/enquiries.py
        dependencies/enquiries.py
      config/api_config.py     # explicit assembly, not business logic
      use_cases/enquiries/{submit,deliver}.py
      run.py                   # guarded CLI launch, no network on import
      version.py               # project-distribution metadata, one version source
    domain/
      enquiries/{entities,errors}.py
      services/{enquiry_store,outbox,mailer}.py
    infrastructure/
      persistence/enquiries.py
      mail/smtp.py
    common/
      config/settings/{models,loader}.py
      config/{settings,settings.dev,settings.prod}.toml
      lifecycle.py
  external/tg_bot/              # separate application, no cross-app Python imports
  tests/
  .python-version
  .env.example
  Makefile
  pyproject.toml
  uv.lock
  Dockerfile
  ci-cd/
  openspec/
```
Only add meaningful modules. No empty auth, policies/prompts, enums/utils, converter, LLM or debug scaffolds without actual use. A deploy Compose file requires the confirmed target/secret/persistence contract; it must not be copied from VN1 or be presented as working production CD.

## Existing-to-target map
| Current path below src/sudeo_backend | Target below src |
|---|---|
| main.py | app/api/api.py: create_app composition factory |
| api/router.py | explicit registration in app/api/api.py |
| api/health.py | app/api/routers/health.py |
| api/errors.py, api/middleware.py | app/api/errors.py, app/api/middleware.py |
| modules/enquiries/api/router.py | app/api/routers/enquiries.py |
| modules/enquiries/api/schemas.py | app/api/schemas/enquiries.py |
| modules/enquiries/api/dependencies.py | app/api/dependencies/enquiries.py |
| modules/enquiries/application/submit.py, deliver.py | app/use_cases/enquiries/submit.py, deliver.py |
| modules/enquiries/domain/enquiry.py | domain/enquiries/entities.py plus explicit domain errors |
| modules/enquiries/application/ports.py | domain/services/enquiry_store.py, outbox.py, mailer.py and domain errors/value records |
| modules/enquiries/infrastructure/sqlite.py | infrastructure/persistence/enquiries.py |
| modules/enquiries/infrastructure/smtp.py | infrastructure/mail/smtp.py |
| core/config.py, modules/enquiries/config.py | common/config/settings models/loader; SMTP adapter construction in app/config/api_config.py |
| core/lifespan.py | common/lifecycle.py |

## Dependency rules
Domain owns immutable data, validations, errors and Protocol contracts. It imports neither app/common/infrastructure nor frameworks or I/O. Use cases import domain plus pure stdlib only. Infrastructure implements domain contracts and never imports HTTP schemas or use cases. Common settings/lifecycle cannot import feature adapters or app. Composition root may import all outer components; API routers receive use cases through Depends and do not construct storage/mail clients. Bot and backend communicate through a separately specified HTTP contract if later required; no direct cross-application imports.

## Compatibility
Keep POST /api/v1/enquiries and POST /api/enquiries; required Idempotency-Key; camelCase request; 201 accepted/durable/id only after atomic persistence; same-key/data receipt;409 conflict; safe validation/size/type/rate/capacity errors. Preserve existing database schema, persisted request hashes, outbox state, retry/lease tokens, Message-ID and fixed info@sudeo.ru recipient. Do not rename or rewrite live data during a layout migration. Preserve liveness/readiness and extra-router factory extension.

Public error codes/field whitelists remain compatible. Adapt the reference's structured error envelope with success/error/request/service/status metadata and bounded validated request IDs without reflecting PII, secret values or arbitrary headers. A public form remains public: no copying of the reference's DEV admin user/trusted X-VN1 headers. New authenticated features require their own contract and permission tests.

## Configuration and runtime
Primary Python minor3.13; resolve a maintained patch and image digest during implementation rather than assume the example's old3.13.5 patch remains appropriate. Declare directly imported settings libraries explicitly in pyproject and regenerate uv.lock without unrequested major upgrades.

Public defaults TOML → mode TOML → optional explicitly selected development dotenv → actual process environment → typed validation. Production rejects dotenv loading. Development dotenv uses override=False; no secrets are committed in TOML. Retain SUDEO_* names, production TLS enforcement, safe masked configuration repr/errors and outside-checkout protected absolute SQLite path. Settings objects contain data, not SmtpMailer instances; adapter construction belongs to composition. No secret I/O in domain/use cases, and imports never open SQLite/SMTP or start an ASGI server.

Retain current persisted abuse checks; do not replace them with process-local SlowAPI state as part of a directory refactor. The document's rate-limit package is an example, not authority to weaken existing durability guarantees. No Redis/Celery/Postgres/extra microservice is introduced. Existing in-process outbox worker remains domain-specific behavior, not a copied Generator LLM workflow.

## Entrypoints, version and build
Target ASGI command: uvicorn app.api.api:create_app --factory. app/run.py is a guarded local entrypoint. Preserve factory-based initialization rather than create a persistent store on module import. Update Docker command, package wheel targets, Makefile, README, test imports and architecture guards in one reviewed slice; remove old namespace only after all consumers migrate. Derive API version from distribution metadata backed by pyproject, not a duplicate constant.

The non-root container, persistent whole-directory SQLite mount, frozen runtime-only dependencies, source revision label, loopback-only disposable image smoke and exact-artifact CI remain required. Packaging must include all four top-level namespaces and TOML resources; verify wheel/sdist with a clean installed consumer outside checkout. No host administration or target-specific deploy is authorised by a directory choice.

## Rollback
Retain a path/hash manifest and the prior commits. Revert only this refactor/config/build slice; no database deletion, downgrade, global cleanup, resets or history rewrite. Keep unrelated user commit3260a61 and pending container work intact. Production activation remains separately gated; neither the prior container review nor prior70-test run proves the new architecture.
