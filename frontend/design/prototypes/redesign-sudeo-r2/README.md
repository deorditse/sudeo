# SUDEO — prototype r2

Issue: https://gitea.sudeo.ru/sudeo/management/issues/31
Approved planning package: native comment1584/asset296. Visual approval: pending.

Open `home.html` directly; top review navigation switches to `crm.html`. Both documents are self-contained, no remote assets, no dependencies and no lead submission. Mobile/desktop adapt at the repository 451/960 breakpoints. Native disclosures and links remain useful without JavaScript; Escape/outside close enhance the service menu.

These are review prototypes, not production React implementation. Only home and CRM have full screens; other service links intentionally lead to the catalog or enquiry and are labelled as such. Missing founder/case/contact/legal inputs are not fabricated.

Run static contracts: `python3 design/prototypes/redesign-sudeo-r2/test_prototype.py` from `frontend/` (the application root).

Browser receipts and screenshots: `/home/dmitrii/work/sukhochev/sudeo/manager/artifacts/redesign-sudeo-site/prototype-r2/`. Production files `src/`, package/lock and build scripts remain unchanged at this stage.
