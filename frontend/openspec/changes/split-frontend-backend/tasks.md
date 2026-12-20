## 1. Approval
- [x] Obtain explicit apply approval for this package — user replied «выполняй» to the concrete proposed structure/package in the current conversation.

## 2. Relocation
- [x] Inspect script path dependencies, generated-output cleanup and existing ADRs; record exact baseline and move manifest.
- [x] Move existing application into frontend/ without losing local changes.
- [x] Create backend/.gitkeep; retain repository governance and .git in root.
- [x] Adjust CI paths and navigation/documentation for the new layout.

## 3. Verification
- [x] Verify moved bytes against baseline and check Git state without resetting index.
- [x] Run tests, architecture checks, lint and build from frontend/; record actual results.
- [x] Present for human acceptance; do not commit, push, deploy or archive without authorization. The implementation is delivered for review, not accepted or archived.

## 4. User-directed r2 correction — one repository, minimal visible root
- [x] Capture the direct instruction retaining one repository and root README; revise the existing package without changing Git/deployment topology.
- [x] Preserve an r2 baseline/index; move visible application-owned docs/rules/license/OpenSpec into frontend without overwrites.
- [x] Keep a concise root README; update relative documentation and hidden agent-entrypoint navigation.
- [x] Verify the exact visible root entries, unchanged Git index/HEAD and ADR preservation after tests/lint/build.
- [x] Record the corrected delivery on the same owning Issue without accepting/closing the parent redesign; approval package comment1680/asset328, final execution evidence follows on the same Issue.

## 5. Requested remote publication and CI/CD verification
- [x] Inspect current branch/remote/workflow and retrieve the actual latest existing remote run; distinguish it from the unpushed tree.
- [ ] Resolve own GitHub authenticated write/API access through the credential broker; current own Vault record is absent (HTTP404), own profile/inherited GitHub auth keys absent.
- [x] Confirm exact repo-local author name/email before committing: user supplied deorditse / deorditse.d@yandex.com explicitly; set via git config --local and read back. No global config changes.
- [x] Preserve the index/baseline and prepare a reviewed, privacy-safe explicit publication allowlist; verified cleanup5051ee6 excludes local context/internal URLs; originals retained outside public Git.
- [x] Verify externally published corrected7b55e7e and its exact successful CI50627057689; do not attribute the external push to this agent.
- [x] Verify frontend CD separately: main e9112e8 run50627839726 verify/deploy SUCCESS; DNS and HTTPS home/CRM read back. Backend deployment remains unimplemented.

## 6. Explicit PR/merge continuation
- [x] Snapshot exact current documentation/local context before privacy cleanup, preserving planning originals.
- [x] Exclude local .hermes.md from tracking; redact only private URLs/host paths in public documentation and label the redacted planning copy.
- [x] Run fresh tests/lint/build and strict OpenSpec/diff checks after documentation cleanup; application source and workflow behavior remain unchanged.
- [x] Verified reviewed cleanup5051ee6 and remediation4b48ea4/7b55e7e in the merged tree; no history rewrite by this agent.
- [x] External operator merged PR1 on2026-12-20T12:54:47Z after current-head CI; no agent-side protected merge or native approval claimed.
- [x] Read back main e9112e8, successful verify/deploy50627839726 and public home/CRM200; parent remains open without full-scope acceptance.

## 7. User-directed r3 — separate OpenSpec ownership
- [x] Record explicit root-ownership correction and preserve exact original draft/spec bytes outside public source.
- [x] Initialize backend/external/bot OpenSpec stores using CLI2.4.1 with project scope, tools none and no nested Git.
- [x] Relocate all5 bot draft documents into its own store; update active entrypoints, local context and ownership references without copying runtime requirements into frontend.
- [x] Repair4 strict requirement presentation warnings; verify exact original normative contracts and requirement/scenario heading sequences are preserved.
- [x] Independently validate all4 stores; verify17 entrypoint links and one Git root; rerun50 tests, audit, lint/full build and preserve13 source ADRs.
- [x] Record release-readiness.md: frontend publication verified, backend/bot placeholders and missing product inputs explicitly blocked.
