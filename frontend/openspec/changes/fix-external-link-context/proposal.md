# External web links and enquiry contract check

## Why
The user requires Telegram and other external web links to open a separate browsing context without replacing the site. The published shared link currently omits target/rel. The user also asks whether the discussion CTA fulfils the existing enquiry specification.

## What Changes
- Apply one shared external-web navigation policy to AppLink and link-mode AppButton.
- HTTP(S) and protocol-relative destinations open a new context with noopener/noreferrer; retain unrelated caller rel tokens.
- Keep relative site navigation, contact anchors, downloads and native email/telephone actions unchanged.
- Add rendered component and complete public-route regressions, then verify actual browser navigation.
- Audit the discussion CTA against the existing primary-form contract; record the real disabled production submission separately.

## Boundaries
This is the user's explicit bounded frontend correction within the active redesign, not a new visual architecture. Do not enable an unconfigured endpoint, remove privacy/receipt gates, send real mail, choose a Telegram credential or assert deployed changes from local tests. Do not archive the parent redesign.
