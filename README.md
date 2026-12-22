# SUDEO

Один Git-репозиторий для frontend, backend и внешних приложений. Корень репозитория — этот каталог (`develop/`); Git-история общая, проверки приложений разделяются по их владельцам.

## Структура

- [`frontend/`](frontend/README.md) — текущее приложение, зависимости, конфигурация, подробная документация и лицензия (`frontend/LICENSE`).
- [`backend/`](backend/README.md) — расширяемый FastAPI-проект с DDD-модулями, typed API и TDD; первая фича — приём заявок и SMTP outbox. Production-подключение почты и размещение выполняются отдельно.
- [`backend/external/tg_bot/`](backend/external/tg_bot/README.md) — отдельное aiogram-приложение с собственным OpenSpec: `/start` → «Привет всем». Реальный polling проверен на синтетическом локальном Bot API; live Telegram и удалённый rollout этим не подтверждены. Не часть FastAPI-процесса.

Скрытые `.git/`, `.github/`, `.gitignore` и `.agents/` остаются в корне. Локальный `.hermes.md` не публикуется и исключён через `.gitignore`. Отдельных вложенных Git-репозиториев нет.

## Локальный запуск

```bash
cd frontend
npm ci
npm run dev
```

Проверки из `frontend/`: `npm run check:dependencies`, `npm test`, `npm run lint`, `npm run check:architecture`, `npm run build`. Результат сборки — `frontend/docs/`; исходные решения в `frontend/docs/adr/` сохраняются при пересборке. CI блокируется при high/critical findings или ошибке выполнения dependency audit; успешная установка сама по себе не означает чистый аудит.

## Контейнерный тест
У frontend, backend и бота отдельные Dockerfile. CI готовит временный изолированный тест трёх приложений и синтетического Telegram fixture; результат и точные image archives появляются только после реального успешного CI. `ci-cd/test_stack.py` не предназначен для запуска на общем сервере и проверяет hosted-runner/repository/revision до Docker. Эта проверка не заменяет постоянный хостинг, live Telegram/SMTP, HTTPS и человеческую приёмку. Existing Pages deploy ждёт общий test-stack gate.

## Правила изменений

Прочитать инструкции, `openspec/config.yaml`, применимый change и ADR соответствующего приложения. OpenSpec принадлежит owning-приложению: `frontend/openspec/`, `backend/openspec/`; отдельный бот должен владеть своим store у `backend/external/tg_bot/`, а не требованиями frontend. Старый корневой `external/tg_admin/` удалён отдельным пользовательским commit и не является текущим путём. Команды выполняются из соответствующего каталога с CLI2.4.1. Общего `develop/openspec/` и вложенных Git-репозиториев нет. Для frontend начать с [`frontend/AGENTS.md`](frontend/AGENTS.md) и [`frontend/rules.md`](frontend/rules.md). Перенос файлов не отменяет approval, TDD, secret-handling и acceptance gates. Текущая готовность компонентов: [release readiness](frontend/openspec/changes/split-frontend-backend/release-readiness.md).
