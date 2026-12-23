# Design
## Current revision r3
One Git root, independent OpenSpec stores: frontend/openspec, backend/openspec, external/openspec, external/tg_admin/openspec. The external parent owns collection layout only; the bot owns its behavior, dependencies and runtime requirements. There is no duplicated bot specification in frontend or external parent. Run OpenSpec from the owning directory using the same pinned CLI2.4.1. Cross-application work links paired changes rather than declaring one module the normative owner of another.

Backend remains without framework/runtime; the bot remains a DRAFT. An empty store or green documentation validation is not a deployable service. Existing frontend CI continues to build only frontend/docs. Source ADRs remain protected by frontend build cleanup. Preserve the four overlong original normative paragraphs inside explicit all-scenario contract blocks while shortening their introductory text for strict parser compatibility; preserve requirement/scenario heading sets and exact original contract wording.

## Historical revision r2
Корень develop/ остаётся единственным Git-репозиторием. Его видимая поверхность — только README.md, frontend/ и backend/. frontend/ содержит приложение, зависимости, конфигурацию, дизайн, подробный README, AGENTS.md, rules.md, LICENSE и openspec/. ADR находятся в frontend/docs/adr/: существующий prepare-build.mjs уже сохраняет подкаталог adr при пересборке frontend/docs/. Другие исходные документы нельзя помещать в очищаемые части output. backend/ содержит только .gitkeep.

В корне остаются скрытые .git, .github, .gitignore, .hermes.md и .agents; .git не переносится. CI продолжает использовать frontend как cwd npm, frontend/package-lock.json для cache и frontend/docs для artifact. Скрытые agent-entrypoints получают указатель на frontend/openspec и frontend/AGENTS.md. Production deployment не запускается.

Перед переносом составить точный manifest, отдельно сохранить Git index и baseline внутри проектного артефакта, проверить hidden paths и абсолютные ссылки в scripts. Не использовать git reset/clean/stash. Перенос обычным rename без перезаписи целевых файлов.

Rollback: обратные rename по manifest; вернуть только изменения путей этой задачи, не трогая существующие пользовательские правки.

Для r2 сохранить отдельный baseline и index, проверить коллизии frontend/docs/adr и frontend/README.md до rename; не перезаписывать существующие назначения. Проверить сохранность всех ADR после полного build и отсутствие других видимых корневых entries. Подробный исходный README сначала переносится без потерь, затем корректируется его относительная навигация. Корневой README создаётся заново как краткий вход в frontend/backend и обязательные правила.
