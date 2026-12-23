# Разделение frontend/backend

## Current revision r3 — application-owned OpenSpec
Latest user correction: each application/root owns its OpenSpec instead of treating frontend/openspec as the whole repository's store. This is a bounded local documentation/layout continuation, not permission to implement unspecified backend/bot features or deploy services. Keep frontend/openspec for frontend, create backend/openspec for backend and external/openspec for collection boundaries, and move the client-bot draft to external/tg_admin/openspec. Keep one Git root; no common root openspec. Paired ownership changes live in backend/external; bot runtime approval remains separate. Update entrypoints and task evidence, preserve original draft bytes, and verify all stores independently. Repair strict-validator presentation warnings without removing any normative contract or scenario. Previous r1/r2 layouts below are historical where superseded.

## Критерии r3 и rollback
Every owning root must resolve its own config/specs, the bot draft must exist only in its owning store, all four stores must pass strict validation, and frontend tests/audit/lint/build must still pass. No unrelated source/index/history or runtime mutation. Restore only r3 path/documentation edits from the preserved originals if checks fail. Evidence is recorded in verification.md; unverified application/runtime criteria remain open rather than becoming deploy-ready by a checkbox.

## Explicit PR/merge continuation
The user now explicitly requests creating the feature→main PR and merging it. This supersedes the earlier absence of merge authorization, but not CI, privacy, repository protections or separate human acceptance of the full redesign. Before PR/merge, preserve exact local/private documentation snapshots, remove .hermes.md from the publishable tree while retaining it locally, and redact private tracker URLs/host-specific workspace paths from public documentation only. Keep the original planning bytes in private evidence; label the public planning copy as redacted. Do not rewrite published history or fabricate full product completion. Use a normal follow-up commit and prefer squash merge of the clean final tree after successful current-head CI and genuine required approvals. Main merge triggers the existing frontend Pages workflow; verify its actual run and public home/nested route. Backend remains untouched. Worker-owned credentials must come through the already-authorized secure broker route; no foreign credential fallback.

## Publication continuation — pending access/attribution
Новое прямое поручение: опубликовать текущее frontend/backend размещение в существующем удалённом Git и проверить реальный CI/CD. Это разрешение на commit/push текущего согласованного результата, не объявление всего редизайна завершённым, не archive и не автоматическое разрешение merge/production cutover. Существующий корневой `.github/workflows/deploy.yml` уже использует frontend cwd/lockfile/artifact; backend пока пуст и его раскатку не имитировать. До публикации проверить own GitHub credential/principal, согласовать repo-local author identity и исключить profile-local/внутренние материалы из публичного коммита, сохранив исходные bytes в manager evidence. Если публикация идёт через feature/PR, отдельно проверить CI и честно отметить неисполненный main-only CD. Не менять права/credentials/shared config самостоятельно.

## Current revision r2
После r1 пользователь уточнил: сохранить один Git-репозиторий, а в видимом корне оставить только `README.md`, `frontend/` и `backend/`. Это прямое поручение на ограниченную корректировку текущего переноса; Git root и deployment topology не меняются. Перенести AGENTS.md, rules.md, LICENSE, OpenSpec и ADR в frontend/, сохранить подробный README как frontend/README.md, а корневой README сделать входом в обе зоны. Скрытые .git/.github/.gitignore/.hermes.md/.agents остаются в корне, их навигация согласуется с новым путём OpenSpec. Ни backend framework, ни commit/push/deploy не входят в scope. Утверждённый пакет r1 сохраняется неизменным во вложении Issue31/comment1678/asset327; формулировки r1 ниже исторические и superseded только в части расположения общих файлов.

## Why
Пользователь просит поместить существующее приложение в frontend/ и создать рядом backend/.

## What Changes
- Перенести приложение, зависимости, ресурсы и app-specific конфигурацию в frontend/ без изменения содержимого исходников.
- Создать backend/.gitkeep без выбора стека и реализации сервера.
- Сохранить .git, .github, правила репозитория и OpenSpec в корне; согласовать пути CI и документацию.
- Сохранить все существующие staged/unstaged/untracked изменения; не выполнять commit, push или deploy.

## Impact
Меняется структура checkout и рабочая директория npm-команд. Применение требует отдельного одобрения по rules.md.
