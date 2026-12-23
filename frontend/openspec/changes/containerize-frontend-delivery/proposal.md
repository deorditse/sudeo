# Frontend container test delivery

## Why
The requester explicitly asks for separate frontend/backend/bot containers for testing under Issue31.

## What Changes
Build the existing locked prerendered frontend into a non-root static image. Pair with backend containerize-backend-delivery and bot add-client-telegram-bot r4. Verify routes, missing-path404 and health in an ephemeral hosted CI stack; retain existing Pages behavior and form privacy gates.

## Non-goals
No new hosting provider, public ingress, live bot/SMTP, merge or production acceptance.

## Rollback
Remove only this run's test containers; previous deployed Pages/site is unchanged by source preparation.

## Bounded completion fix
The continuing instruction to finish the existing test delivery covers correcting its success receipt ordering: emit overall acceptance only after cleanup succeeds. Add fault-injection for partial network/volume creates, cleanup timeouts and the normal success path. This does not substitute temporary smoke for the still-required persistent test deployment or select a hosting target.
