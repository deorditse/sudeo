# Verification

## Baseline
The published home page contains two Telegram anchors with href=https://t.me/sudeo_bot and no target/rel. Home discussion links point to /#contact. Its real form has name/contact/service/task controls, but the submit button is disabled. Browser inspection did not send any personal data or enquiry.

Baseline source ownership: AppLink emitted external anchors without target/rel; AppButton used the router link without an external policy. The existing redesign contact-channels and lead-capture requirements make the form primary and require a durable backend receipt. getLeadConfiguration still requires an endpoint plus production enable/privacy settings; success must never be invented.

## Local implementation and regression evidence
The rendered-component regression reproduced the missing external target. A second regression reproduced dropped caller `nofollow`; both were fixed in the shared policy. AppLink and link-mode AppButton now request a separate context for external web destinations with noopener/noreferrer, preserving unrelated rel tokens and rejecting an unsafe opener override. Relative routes, anchors, mailto/tel and local files retain existing behavior.

Final Node 22.24.0 test run: 57 passed, 0 failed, process exit 0. ESLint, dependency audit (0 vulnerabilities), and the production build passed. The build includes architecture, motion, generated-site, delivery and negative-fixture checks. Pinned OpenSpec 2.4.1 strict validation of this change passed after using a project-local CLI cache; the bare `openspec` command was not installed on PATH.

Detailed evidence is outside generated site output at `../manager/artifacts/redesign-sudeo-site/external-links-enquiry-check/` relative to the Git root: `baseline.json`, `focused-tests.log`, `node22-tests.log`, `node22-build.log`, `lint.log`, `dependencies.log`, `openspec.log` and `browser-verification.json`.

## Real browser evidence
- A real pointer click on local Telegram created a new page at https://t.me/sudeo_bot, with `canAccessOpener=false`; the original local page remained open.
- The home discussion action reached its own visible contact section and existing form in the same page.
- The CRM discussion action reached `/contacts?service=crm#contact`; the real form selected `crm`. Its contact section was visible in the tested 1440-by-1000 viewport. No captured runtime errors were observed.
- The published CRM scenario was also read back. Navigation and service selection work, but submission is disabled and published Telegram anchors still lack the new target/rel.
- Off-viewport pointer attempts were corrected as harness errors, not treated as application regressions. A browser artifact-save NameError occurred after successful UI assertions; evidence was saved with the file tool and published CRM assertions were re-read successfully.

## Publication and enquiry acceptance remain separate
The local candidate uses `/assets/index-DuttnU5T.js`; the checked published page still uses `/assets/index-MSSRFQek.js`. This change is not published, and no new commit, push or deployment is claimed.

The form remains primary per the existing lead-capture and enquiry-form-integration specifications. A visible form and correct service selection do not satisfy durable accepted receipt or real recipient delivery. No real enquiry was sent, no production enable/privacy gate was removed, and full production enquiry delivery is not accepted. The narrow local link implementation is verified; publication and parent operational acceptance remain incomplete. Keep this change active until human acceptance; do not close or archive the parent task.
