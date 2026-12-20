# ADR0010 — Temporary editorial content and native email

## Status
Implemented locally under the user's bounded temporary-content request on Issue31. Full-task factual/integration and independent acceptance remain pending.

## Context
The owner confirmed info@sudeo.ru and requested provisional content/media to be replaced later. A static frontend has no approved server transport or legal/operator scheme. Existing project policy forbids inventing employees, clients, results and integrations.

## Decision
Publish the confirmed address through a small shared contactStatus module and native mailto links in enquiry blocks/footer. Mail-client activation is not sending or durable server acceptance and must not emit form_success. Keep the existing HTTPS client contract disabled without all explicit endpoint/enable/legal flags.
Use four original procedural WebP illustrations, with dimensions, alt and provenance hashes; they are not portraits or client screenshots. Two role descriptions and two web/CRM concepts are visibly temporary editorial examples. Keep their source in temporaryContent.ts for replacement with owner-approved real material. Do not select a provider, server or legal identity implicitly.

## Alternatives
- Alter third-party corporate photos: not used; avoids ambiguity about rights and depicted identities.
- Fabricate founders/client results: rejected as misleading.
- Treat mailto click or HTTP200 as delivery: rejected; actual acceptance is a separate contract and verification.
- Import the entire service catalog for footer contact: rejected after measured eager-transfer regression; contact settings have their own small module.

## Consequences
The presentation is reviewable now; real profiles/cases, mailbox delivery, protected server transport/legal/analytics and independent acceptance remain explicit gates. No additional runtime dependency, public send or production mutation was introduced. Preserve frozen approvals and previous evidence.

## Governing scope and evidence
- openspec/changes/redesign-sudeo-site/temporary-content.md
- openspec/changes/redesign-sudeo-site/completion-sweep.md
- openspec/changes/redesign-sudeo-site/verification.md
- Owning task: maintained in the private project tracker; its URL is omitted from this public copy.
- Actual client transport/lifecycle contract: ADR0009.
