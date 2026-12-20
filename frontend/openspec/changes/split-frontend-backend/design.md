# Design
## Current revision r2
Корень develop/ остаётся единственным Git-репозиторием. Его видимая поверхность — только README.md, frontend/ и backend/. frontend/ содержит приложение, зависимости, конфигурацию, дизайн, подробный README, AGENTS.md, rules.md, LICENSE и openspec/. ADR находятся в frontend/docs/adr/: существующий prepare-build.mjs уже сохраняет подкаталог adr при пересборке frontend/docs/. Другие исходные документы нельзя помещать в очищаемые части output. backend/ содержит только .gitkeep.

В корне остаются скрытые .git, .github, .gitignore, .hermes.md и .agents; .git не переносится. CI продолжает использовать frontend как cwd npm, frontend/package-lock.json для cache и frontend/docs для artifact. Скрытые agent-entrypoints получают указатель на frontend/openspec и frontend/AGENTS.md. Production deployment не запускается.

Перед переносом составить точный manifest, отдельно сохранить Git index и baseline внутри проектного артефакта, проверить hidden paths и абсолютные ссылки в scripts. Не использовать git reset/clean/stash. Перенос обычным rename без перезаписи целевых файлов.

Rollback: обратные rename по manifest; вернуть только изменения путей этой задачи, не трогая существующие пользовательские правки.

Для r2 сохранить отдельный baseline и index, проверить коллизии frontend/docs/adr и frontend/README.md до rename; не перезаписывать существующие назначения. Проверить сохранность всех ADR после полного build и отсутствие других видимых корневых entries. Подробный исходный README сначала переносится без потерь, затем корректируется его относительная навигация. Корневой README создаётся заново как краткий вход в frontend/backend и обязательные правила.
