# External application ownership

This root owns collection boundaries only; read README.md and openspec/config.yaml. Each child application owns its own OpenSpec and lifecycle. Do not put bot business/runtime requirements in the collection store or in frontend. Keep one Git root; no credentials, client data or runtime artifacts in Git. Material work requires applicable approval; executable code requires TDD. Spec validation is not runtime/production/human acceptance.
