# SUDEO

Один Git-репозиторий для frontend, backend и внешних приложений. Корень репозитория — этот каталог (`develop/`); Git-история общая, проверки приложений разделяются по их владельцам.

## Структура

- [`frontend/`](frontend/README.md) — текущее приложение, зависимости, конфигурация, подробная документация и лицензия (`frontend/LICENSE`).
- [`backend/`](backend/README.md) — расширяемый FastAPI-проект с DDD-модулями, typed API и TDD; первая фича — приём заявок и SMTP outbox. Production-подключение почты и размещение выполняются отдельно.
- [`external/`](external/README.md) — границы внешних приложений и собственный OpenSpec коллекции; каждое приложение хранит свои поведенческие требования у себя.
- [`external/tg_admin/`](external/tg_admin/README.md) — регистрационный DRAFT клиентского Telegram-бота; реализация и запуск ещё не выполнены.

Скрытые `.git/`, `.github/`, `.gitignore` и `.agents/` остаются в корне. Локальный `.hermes.md` не публикуется и исключён через `.gitignore`. Отдельных вложенных Git-репозиториев нет.

## Локальный запуск

```bash
cd frontend
npm ci
npm run dev
```

Проверки из `frontend/`: `npm run check:dependencies`, `npm test`, `npm run lint`, `npm run check:architecture`, `npm run build`. Результат сборки — `frontend/docs/`; исходные решения в `frontend/docs/adr/` сохраняются при пересборке. CI блокируется при high/critical findings или ошибке выполнения dependency audit; успешная установка сама по себе не означает чистый аудит.

## Перед изменениями

Прочитать инструкции, `openspec/config.yaml`, применимый change и ADR соответствующего приложения. OpenSpec принадлежит каждому корню: `frontend/openspec/`, `backend/openspec/`, `external/openspec/` и `external/tg_admin/openspec/`; команды выполняются из соответствующего каталога с CLI2.4.1. Общего `develop/openspec/` и вложенных Git-репозиториев нет. Для frontend начать с [`frontend/AGENTS.md`](frontend/AGENTS.md) и [`frontend/rules.md`](frontend/rules.md). Перенос файлов не отменяет approval, TDD, secret-handling и acceptance gates. Текущая готовность компонентов: [release readiness](frontend/openspec/changes/split-frontend-backend/release-readiness.md).
