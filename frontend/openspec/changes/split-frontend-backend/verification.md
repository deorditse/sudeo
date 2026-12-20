# Verification

## Current checkpoint r3 — local ownership correction verified
The user's latest instruction supersedes the shared-frontend-store layout for other applications. This revision splits ownership, not Git or deployment topology. Exact original bot draft and two canonical files were preserved outside public Git with matching SHA256 manifests. Backend/bot runtime, credentials, data handling and human acceptance are not introduced or accepted by this correction.

Publication facts superseding the historical preflight below: corrected7b55e7e was externally pushed, PR1 merged on2026-12-20T12:54:47Z, main e9112e8 Actions50627839726 verify/deploy succeeded, and DNS/HTTPS home/CRM read back successfully. Own agent GitHub write credential is still unavailable, but that is not an outstanding frontend publication gate. Prepared technical PR comment remains unpublished and must not be checked off by inference.

Actual local r3 results: CLI2.4.1 independently resolves frontend, backend, external and external/tg_admin; strict validation8/8,1/1,1/1,1/1 respectively, no failures. The previous4 paragraph-length warnings are repaired without removing any original contract wording or changing requirement/scenario heading sequences. All5 bot draft documents exist only under the bot's own store. Seventeen current entrypoint links resolve; each module resolves the same original Git root and contains no nested .git.

Fresh Node22.24 gates: tests50/50, dependency audit gate, lint, full build including architecture/static/delivery/negative checks and git diff --check PASS; all13 source ADRs preserved byte-for-byte through cleanup. Application source/public/scripts/package/lock/workflow remain unchanged. Root README, module instructions, local excluded context and workspace navigation reflect local ownership. No new commit, push, archive, secret intake, runtime launch or production mutation. See release-readiness.md for explicit unfinished product/runtime criteria rather than treating local spec validity as full delivery.

## Explicit PR/merge preparation
The externally created and pushed branch commit3b03f899adcccb4372c8bfe841cf855b49a139f4 is the new baseline. A normal follow-up documentation/privacy commit is being prepared; no published history is rewritten. Eleven exact original files (including local context and original planning) are preserved outside this public tree and checked against a hash manifest. The local .hermes.md remains available but is removed from tracking and ignored. Public documents redact private tracker URLs/host paths only; the redacted planning derivative is labelled and does not replace the exact private approval record.

Fresh tests50/50, lint and full build pass after the redaction, as do strict validation of this change and git diff --check. Application source/public assets and frontend workflow behavior were not changed by this cleanup. Remote PR/CI/merge/Pages verification are still separate pending gates. Existing private metadata already published in the feature branch history is not erased by this follow-up; prefer a squash merge of the clean final tree rather than importing that intermediate commit into main history. Full redesign acceptance is not implied by the owner's bounded create-PR/merge instruction.

## Latest publication preflight — blocked before commit/push

Latest update: the user explicitly supplied repo-local author `deorditse` / `deorditse.d@yandex.com`; both values were set with `git config --local` and read back. This attribution gate is resolved. assistant_deor also confirmed the existing canonical private owner approval for the bounded GitHub credential setup; a parallel ADMIN session owns secure intake preparation. This is authorization, not evidence that a token was issued or saved: interactive intake, GitHub principal/permissions and Vault read-back are not yet confirmed. No duplicate flow/prompt was started; no new user action is required until the protected step is actually ready. The original preflight below records the earlier unset/missing state, not the current author state.
The user now requests remote publication and actual CI/CD verification; this is a new bounded continuation, not a retroactive claim that prior publication happened. Remote origin is public deorditse/sudeo, local feature/31-sudeo-redesign, current main and local HEAD0950ab122ab117b75491dae2162defdfc739fee4. Fetch succeeds; no existing open PR was returned. Local gh is unavailable, so public read-only GitHub REST was used instead.

Own GitHub Vault path agents/sukhochev/github returned HTTP404; no GH_TOKEN/GITHUB_TOKEN is present in the process or own profile .env. No foreign/default credential store was inspected. Repository-local author name/email are unset; global configured identity is only an unconfirmed candidate. Do not copy it silently or guess authorship.

Latest existing main run43271750085 is completed/success with verify and Deploy GitHub Pages both successful. It is for the old0950ab1 commit, not the current uncommitted relocated tree. Current local workflow is at .github/workflows/deploy.yml and correctly references frontend cwd, frontend/package-lock.json and frontend/docs; backend has no application/target. Nine candidate text files reference internal management/workspace paths and .hermes.md is staged locally: a privacy-safe explicit publication set is required before any public push. No commit/push/PR/merge/new Actions run/deploy performed. Evidence: manager/artifacts/split-frontend-backend/publication-preflight/preflight.json. Access and attribution blockers are routed to assistant_deor; never request or paste credential values in chat.

## Current r2 correction
The user directly requested keeping one repository with a root README after clarifying repository topology. r2 changes only file/documentation placement: visible root README.md + frontend/ + backend/, detailed docs/rules/license/OpenSpec/ADRs under frontend, hidden Git/CI metadata retained at root. r1 evidence below is historical; its root ADR/governance paths are superseded by r2.

r2 package: Issue31/comment1680/asset328, actual downloaded ZIP hash verified. Evidence: `sudeo/manager/artifacts/split-frontend-backend/r2/` — baseline/index and source snapshots, ADR pre-build hashes, actual test/lint/build logs, final `verification.json`.

- 68 relocated documentation/spec/license files were byte-verified before scoped path edits; no destination overwrites.
- Exact visible root checked programmatically: `README.md`, `backend`, `frontend`. Root README links resolve. No nested .git; `git rev-parse --show-toplevel` from frontend and backend resolves the same original develop root.
- HEAD and Git index are unchanged. Existing source/configuration and original ADR bytes remain identical for all 280 immutable files verified in r1.
- Tests50/50, lint and full production build PASS from frontend after the correction. All 11 current source ADRs survive the build with their exact pre-build hashes. No cleanup-script behavior changes required.
- `npx --no-install @fission-ai/openspec validate split-frontend-backend --strict` PASS from frontend. `git diff --check` PASS.
- Root .hermes and .agents entrypoint navigation, frontend README/AGENTS/rules, current redesign execution record and workspace navigation point at the new canonical paths.
- No commit, push, deployment, archive, parent closure or human acceptance performed. Broader redesign scope remains incomplete and open.

## Historical r1 verification

Status: local implementation verified; ready for human acceptance. No acceptance, archive, commit, push or deployment claimed. Parent redesign Issue remains open and in progress.

## Evidence
User explicitly approved the presented r1 package/structure with «выполняй» in the current Desktop conversation. The exact pre-implementation package is attached to owning Issue31, comment1678, asset327; downloaded bytes matched. source_commit=null.

Baseline and evidence: `sudeo/manager/artifacts/split-frontend-backend/` (outside generated output). `baseline.json`, `index.backup`, staged/unstaged patches, full `docs.before/`, `relocation.json`, before/after command logs and `verification.json` are retained there. Read workspace/repository rules, the move design, package/build scripts, current execution record and relevant accepted ADRs first.

Branch `feature/31-sudeo-redesign`, HEAD `0950ab122ab117b75491dae2162defdfc739fee4` unchanged. Fetch succeeded; pull skipped because the worktree is dirty and the branch has no upstream. The approved scope expressly preserves that existing local work. No Git index mutations; its SHA256 still equals the backup.

## Acceptance
- Existing application relocated: PASS, 343 file hashes matched immediately after relocation. After quality gates, 280 source/configuration/ADR files still match the baseline exactly; the deliberately updated prototype README is excluded from that post-build comparison. Generated output is separately rebuildable and its original bytes remain in `docs.before/`.
- backend/.gitkeep present: PASS, zero-byte file; no backend runtime/dependencies added.
- CI and docs paths coherent: PASS, parsed workflow verifies npm cwd `frontend`, cache lockfile `frontend/package-lock.json`, Pages upload `frontend/docs`. Root README, AGENTS, rules, project navigation and workspace map updated. Source ADRs remain at root `docs/adr/`; ADR0011 records the layout decision.
- Before and after relocation: npm test PASS (50/50 after), lint PASS, architecture PASS. After relocation full production build PASS, including TypeScript, architecture, motion, prerender, delivery/site checks and negative fixtures; 20 routes verified. Node v26.2.0/npm11.17.0 locally; hosted CI itself was not triggered.
- Local preview HTTP checks: home200, CRM200, nonexistent route404, slash redirect308; actual JS/CSS assets200 with non-HTML content types. Preview process stopped after checks.
- `npx --no-install @fission-ai/openspec validate split-frontend-backend --strict`: PASS. `git diff --check`: PASS.

## Remaining boundary

Human acceptance of this relocation remains separate. Broader redesign criteria/blockers are unchanged; this delivery does not claim their completion. Existing index paths intentionally retain the original layout until a separately requested staging/commit operation.

## Rollback
Reverse only manifest-listed moves and this change's path edits; preserve all baseline changes. Recover pre-build generated files from `docs.before/` if needed. No code push, deployment, repository administration or destructive cleanup is included. Technical Gitea comments/approved-file attachment are recorded on the existing owning Issue; no new task was created.
