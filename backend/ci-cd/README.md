# Backend image delivery

## Local preparation versus activation

Repository-owned image/CI preparation is independent from production activation. A PR does not authorise merge, a server deployment, installing a runner, DNS changes or handling production secrets. The existing frontend deploy is GitHub Pages; it cannot host this FastAPI process.

## Exact-source candidate

The operator builds only reviewed committed source with one explicit revision. From the repository root, on an authorised disposable Docker runner:

```bash
SOURCE_REVISION=$(git rev-parse HEAD)
BACKEND_IMAGE="sudeo-backend-test:${SOURCE_REVISION}"
docker build --file backend/Dockerfile --build-arg SOURCE_REVISION="$SOURCE_REVISION" --tag "$BACKEND_IMAGE" backend
python3 backend/ci-cd/smoke.py --image "$BACKEND_IMAGE" --revision "$SOURCE_REVISION"
```

The build context is an allowlist: lock, manifest, README and runtime source. It contains neither local environment nor a virtualenv/database. The runtime dependencies are installed non-editably from the frozen lock. The Python base is digest-pinned; updating it requires revalidation, not a mutable live release.

The smoke accepts only an exact local `sudeo-backend-test:<40-hex-revision>` image with matching project/revision labels. It creates uniquely named labelled test containers/volume, publishes only loopback, checks non-root UID and durable acceptance, recreates the container and requires the same idempotent receipt on the same volume. Its SMTP target is the container's own closed loopback port9 with TLS mode, not a real mail account. Retry/dead behavior is exercised in the backend suite; this smoke proves persistence, not SMTP success. Cleanup removes only the exact disposable names created by that invocation. No global prune or production resource is used.

CI performs this smoke on PR and main runs, then uploads a compressed Docker archive with SHA256. A PR run can test a synthetic merge SHA; use the workflow's recorded revision, not an assumed PR-head tag. Activation must consume the exact verified archive/image identity, never rebuild from mutable source.

## Production preflight — still required

Confirm the actual target/operator identity, image transport/registry, protected workflow environment, pinned connection identity, host-loopback binding and external HTTPS route before adding a target-specific activation stage. No target-specific deploy job is claimed by this package.

Provision protected persistent storage writable by UID/GID10001 outside the checkout. Supply required allowed origins, verified TLS SMTP host/port/mode, approved sender and authentication through the protected runtime, not Docker build arguments or source. `/var/lib/sudeo/enquiries.sqlite3` is the image default; mount the whole directory so SQLite sidecars persist. Keep one replica with the current SQLite design. Readiness checks storage availability, not mail delivery. A future trusted reverse proxy must have an explicit allowlist; arbitrary forwarded headers must not become the client identity.

Before live traffic resolve retention, backup/restore, dead-queue operations and SMTP cumulative deadline versus outbox lease. Keep the previous compatible image and a consistent backup. Rollback must not replace the live database with an old snapshot and lose newly accepted enquiries.

Production activation requires read-back of exact image/revision, health, protected storage, HTTPS API and frontend integration, plus an explicitly authorised real inbox acceptance. Neither a successful smoke nor green PR CI satisfies these criteria. Telegram bot is a separate application and is not included in this image.
