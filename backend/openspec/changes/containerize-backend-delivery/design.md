# Design — proposed, pending target discovery

One application container runs the existing FastAPI factory and enquiry worker. Run as non-root with loopback-only host publishing behind the confirmed existing ingress; do not install a proxy or Cloudflare connector by assumption. SQLite requires a protected persistent directory mounted at runtime, never an image layer or checkout path. Keep a single replica with the current SQLite/outbox design. No Telegram polling in this container.

Build from reviewed committed source with frozen dependencies. Exclude credentials, local virtualenvs, caches, Git and runtime DBs from build context; include required test fixtures. Record exact source SHA and immutable image digest. Runtime healthcheck uses GET /health/ready; readiness proves storage, not inbox delivery. SMTP remains verified STARTTLS/SMTPS with runtime secret injection. Never put secrets in build args, workflow logs or source.

CI graph: frontend verify + backend tests/lint + container build/smoke; release artifact publication and protected backend deploy after approved integration. Fork PR jobs receive no credentials and never reach production. Build once, deploy the same immutable artifact. Keep least-privilege job permissions and separate frontend/backend concurrency so one release cannot cancel an in-flight backend activation.

Deploy transport/registry/runner/environment are intentionally unresolved until authoritative operator preflight. Do not add a self-hosted runner, SSH endpoint, guessed secret names or a no-op deploy stage merely to make CI look complete. Protected stage needs exact target, pinned identity/host verification, bounded activation and independent read-back. Preserve previous image and consistent SQLite backup; rollback image must remain schema-compatible, never restore an old DB over newly accepted requests.

Before production resolve SMTP total deadline vs worker lease and dead-queue operations identified in technical review, trusted proxy boundaries and storage/retention. Real outbound smoke requires explicit authority and controlled recipient; do not fabricate a receipt from local sink tests.

## Paired greeting-only test continuation
The latest explicit test instruction pairs this existing backend image/persistence smoke with frontend containerize-frontend-delivery and bot add-client-telegram-bot r4. Disposable GitHub-hosted CI tests separate application images and a labelled synthetic Telegram fixture. Backend data/API/SMTP behavior is unchanged; production-target and live-recipient gates remain open. No old exact-source review is attributed to the new CI changes.
