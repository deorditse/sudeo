# ADR 0011: Separate application and repository roots

- **Status:** Accepted for local implementation by the user's explicit apply approval in the current conversation; result acceptance remains separate.
- **OpenSpec change:** `split-frontend-backend`

**Ownership update:** ADR0013 supersedes only the r2 minimal-root/shared-frontend-OpenSpec placement below. Current frontend/backend/external roots own separate stores; the bot owns external/tg_admin/openspec. Original relocation evidence and runtime boundaries remain historical and are not rewritten as full-task acceptance.

## Context

The owner requested moving the existing application into `frontend/` and adding a sibling `backend/`. The checkout contains extensive staged, unstaged and untracked work which must not be discarded or restaged implicitly.

## Decision

- Keep one Git repository at `develop/`, including hidden `.github/` and `.agents/`. Per the user's r2 correction, its only visible entries are the concise README, `frontend/` and `backend/`.
- Keep the detailed application README, AGENTS, rules, license and OpenSpec under `frontend/`; npm/OpenSpec commands run there. Root entrypoints link to that canonical location.
- Move application code, assets, design, scripts, manifests, application configuration and existing dependency/build directories to `frontend/`.
- Keep source decisions in `frontend/docs/adr/`. The existing cleanup explicitly preserves the `adr/` subdirectory while regenerating the rest of `frontend/docs/`; verify every ADR survives a full build. Do not place any other source documentation in cleared output subdirectories.
- Add only `backend/.gitkeep`; choose no backend technology or service.
- Run CI npm steps from `frontend/`, use its lockfile for caching, and upload `frontend/docs/`.
- Preserve the existing Git index verbatim; do not stage, commit, push or deploy as part of this relocation.

## Verification and rollback

The relocation manifest and Git-index/docs snapshots live in the owning manager artifact directory `manager/artifacts/split-frontend-backend/` (r2 has its own subdirectory). Verify source bytes before and after the move, run the application quality gates from `frontend/`, and check preservation of `frontend/docs/adr/`. Reverse manifest-listed moves for rollback, restoring only this task's documentation/CI edits without discarding unrelated work. Existing generated docs bytes are retained in the pre-build snapshot. The immutable r1 package remains in Issue31/comment1678/asset327; the r2 placement correction is in comment1680/asset328.
