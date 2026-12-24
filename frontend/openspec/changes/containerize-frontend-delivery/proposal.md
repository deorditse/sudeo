# Frontend container test delivery

## Why
The requester explicitly asks for separate frontend/backend/bot containers for testing under Issue31.

## What Changes
Build the existing locked prerendered frontend into a non-root static image. Pair with backend containerize-backend-delivery and bot add-client-telegram-bot r4. Verify routes, missing-path404 and health in an ephemeral hosted CI stack; retain existing Pages behavior and form privacy gates.

## Non-goals
No new hosting provider, public ingress, live bot/SMTP, merge or production acceptance.

## Owner-directed mail completion: public build configuration
The continuing owner instruction requires working enquiries, not permanently disabled release output. The current Dockerfile and workflow do not yet accept the existing three public Vite lead settings. Add explicit public-only build arguments with disabled defaults, and map the corresponding repository variables only into non-PR main builds. Leave tests and PR images unconfigured/disabled. Both Pages output and the exact tested frontend image must use the same selected public configuration; preserve immutable artifact/digest verification instead of rebuilding accepted images during activation.

No SMTP credential enters a build argument, Vite variable, source, image or public artifact. The endpoint and enable/privacy flags are public deployment settings, not proof that legal conditions or live delivery have been approved. Defaults remain fail-closed. Verify the configuration contract and an isolated configured production build with a clearly synthetic endpoint; do not send a real request or publish the synthetic export. Actual DNS choice, protected SMTP binding and recipient-side acceptance remain separate prerequisites.

## Rollback
Remove only this run's test containers; previous deployed Pages/site is unchanged by source preparation.

## Bounded completion fix
The continuing instruction to finish the existing test delivery covers correcting its success receipt ordering: emit overall acceptance only after cleanup succeeds. Add fault-injection for partial network/volume creates, cleanup timeouts and the normal success path. This does not substitute temporary smoke for the still-required persistent test deployment or select a hosting target.

## First hosted execution diagnostic
PR2 run51353939996 built all images and passed backend persistence, but the stack failed at fixture host-port discovery. Upstream Moby daemon/network.go explicitly skips port mappings for internal networks. Preserve the existing isolated bridge and probe its exact-network RFC1918 container addresses directly from the hosted Linux runner, without published ports or an additional egress network. Capture only explicit safe container/network fields if discovery fails, never Env or whole inspect objects. This corrects the already approved disposable test, not production routing or hosting topology.
