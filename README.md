# SUDEO

Один Git-репозиторий для frontend и backend. Корень репозитория — этот каталог (`develop/`); Git-история и CI общие для обеих зон.

## Структура

- [`frontend/`](frontend/README.md) — текущее приложение, зависимости, конфигурация, подробная документация и лицензия (`frontend/LICENSE`).
- `backend/` — пока только `.gitkeep`, без выбранного стека и серверной реализации.

Скрытые `.git/`, `.github/`, `.gitignore` и `.agents/` остаются в корне. Локальный `.hermes.md` не публикуется и исключён через `.gitignore`. Отдельных вложенных Git-репозиториев нет.

## Локальный запуск

```bash
cd frontend
npm ci
npm run dev
```

Проверки из `frontend/`: `npm run check:dependencies`, `npm test`, `npm run lint`, `npm run check:architecture`, `npm run build`. Результат сборки — `frontend/docs/`; исходные решения в `frontend/docs/adr/` сохраняются при пересборке. CI блокируется при high/critical findings или ошибке выполнения dependency audit; успешная установка сама по себе не означает чистый аудит.

## Перед изменениями

Прочитать [`frontend/AGENTS.md`](frontend/AGENTS.md), [`frontend/rules.md`](frontend/rules.md), `frontend/openspec/config.yaml`, применимый change в `frontend/openspec/changes/` и ADR в `frontend/docs/adr/`. OpenSpec-команды выполнять из `frontend/`. Перенос файлов не отменяет действующие approval, TDD, secret-handling и acceptance gates.
