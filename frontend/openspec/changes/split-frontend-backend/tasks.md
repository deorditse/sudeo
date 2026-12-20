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
- [ ] Preserve the index/baseline and prepare a reviewed, privacy-safe explicit publication allowlist; do not publish .hermes.md or internal management references by broad staging.
- [ ] Commit/push the authorized frontend/layout source, verify exact remote SHA and actual CI for that SHA.
- [ ] Verify authorized frontend CD separately; do not claim a PR-only verify job deploys main or that an empty backend has a working deployment.

## 6. Explicit PR/merge continuation
- [x] Snapshot exact current documentation/local context before privacy cleanup, preserving planning originals.
- [x] Exclude local .hermes.md from tracking; redact only private URLs/host paths in public documentation and label the redacted planning copy.
- [x] Run fresh tests/lint/build and strict OpenSpec/diff checks after documentation cleanup; application source and workflow behavior remain unchanged.
- [ ] Commit only the reviewed cleanup paths without rewriting existing history; final commit and publication receipts belong in the live delivery record.
- [ ] Create or reuse the exact feature→main PR through an authorized operator, verify current-head CI and repository protections, then merge under the explicit owner request.
- [ ] Read back merged state/SHA, actual main workflow/deployment and public home/nested route; leave the parent redesign open without separate full-scope acceptance.
