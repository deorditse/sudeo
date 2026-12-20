# ADR0013: application-owned OpenSpec stores

Status: local user-directed layout correction; no new runtime/production approval.

## Context
The user requires each frontend/backend/external root to own its OpenSpec. Keeping a bot specification in frontend falsely couples application ownership. Previous ADR0011 remains historical for its frontend relocation evidence.

## Decision
Keep one Git root and independent stores at frontend/openspec, backend/openspec and external/openspec. The external parent owns collection boundaries only; external/tg_admin/openspec owns the bot draft. No common develop/openspec, nested Git, duplicated bot requirements or global store registration. Commands run from the owning directory with CLI2.4.1.

## Alternatives
A shared frontend store was rejected by the user's correction. Independent Git repositories are not requested.

## Consequences
Cross-application changes link owning packages. Each store validates independently. Passing structural validation does not make backend/bot runnable or waive factual/integration/acceptance gaps. Backend still has no runtime; bot remains DRAFT.

## Governing packages
Frontend: ../../openspec/changes/split-frontend-backend/; backend/external: their local application-openspec-ownership changes; bot: its local add-client-telegram-bot DRAFT.
