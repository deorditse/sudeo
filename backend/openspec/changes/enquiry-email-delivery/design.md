# Design

Bounded context: enquiries. Domain contains immutable enquiry data and validation/errors only. Application owns submit/deliver use-cases and repository/mail ports. Infrastructure implements transactional SQLite/idempotency/outbox/leases/retry and verified-TLS SMTP. Presentation owns HTTP parsing/validation/errors/composition and lifespan; outer layers depend inward, domain/application do not import FastAPI, SQLite or SMTP.

POST /api/enquiries accepts the existing camelCase payload and Idempotency-Key. Atomically persist enquiry+outbox before returning {status: accepted, durable: true, id}; this is durable acceptance, not proof of inbox delivery. Same-key/same-data retries return the same id; conflicting payload returns409. Enforce server validation, bounded bodies and per-client rate limits without logging PII.

A worker claims one persisted job with an expiring lease, sends via SMTP, marks success or retries with bounded backoff/attempts. Delivery is at-least-once across crash/SMTP ambiguity, not exactly-once; stable Message-ID helps correlate duplicates. SMTP recipient is server-fixed; user email may be Reply-To only after validation. TLS defaults verified; plaintext allowed only for explicitly configured loopback test SMTP, never production hosts.

Production frontend needs configured HTTPS endpoint/enable/privacy. Local development uses a same-origin /api proxy to loopback FastAPI, without embedding secrets or changing production HTTPS rules. Development acceptance is not approval for processing real customer data. Database must be outside Git on durable protected storage. SQLite suits the bounded single-host implementation; multi-host deployment requires an explicit persistence change, not hidden replicas.
