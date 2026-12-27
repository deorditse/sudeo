# SUDEO backend

Расширяемый Python **3.13 / FastAPI** backend по принятому архитектурному ориентиру: `app`, `domain`, `infrastructure`, `common`. Первая фича — приём обращений, транзакционная SQLite outbox и SMTP-доставка. Один Git root — выше `backend/`.

## Ответственность слоёв

```text
src/
  app/
    api/api.py                  # create_app: composition factory
    api/routers/                # versioned enquiries + health
    api/schemas/                # Pydantic request/receipt/error DTO
    api/dependencies/           # получение use cases через Depends
    api/errors.py               # безопасный envelope и request metadata
    api/middleware.py           # bounded JSON/origin boundary
    use_cases/enquiries/        # SubmitEnquiry / DeliverNext
    config/api_config.py        # сборка SMTP-адаптера из данных настроек
    run.py                      # guarded CLI, безопасный --help
    version.py                  # версия из metadata pyproject distribution
  domain/
    enquiries/entities.py       # immutable enquiry, валидация, ошибки
    services/enquiries.py       # Protocol-порты и нейтральные records/errors
  infrastructure/
    persistence/enquiries.py    # SQLite/idempotency/outbox/leases
    mail/smtp.py                # fixed-recipient verified-TLS SMTP
  common/
    config/settings/            # typed Pydantic models + loader
    config/settings*.toml       # только публичные defaults/mode settings
    lifecycle.py                # фоновые задачи и корректная остановка
```

Domain и use cases не импортируют FastAPI, Pydantic settings, SQLite, SMTP, файлы или сеть. Адаптеры зависят от domain Protocol, а не от HTTP DTO. Настройки содержат данные, не экземпляр SMTP-клиента. Импорт runtime и `python -m app.run --help` не открывает БД или SMTP.

Точная раскладка адаптирована к заявкам, а не копирует фармацевтические сценарии Generator. LLM, Pandoc, Gateway/auth-service, DEV admin и trusted user headers не добавлены. Бот в `external/tg_bot/` — отдельное приложение; прямых Python-импортов между ним и backend быть не должно.

## Установка и проверки

Все команды — из `backend/`:

```bash
make sync
make check
make build
```

`make sync` выполняет `uv sync --frozen --python 3.13`. `make test` действительно запускает `pytest`, а не только compileall/Ruff. Прямой эквивалент: `uv run --no-sync pytest`, `uv run --no-sync ruff check .`, `uv run --no-sync ruff format --check .`. Зависимости и build backend зафиксированы в `pyproject.toml`/`uv.lock`.

Каждое новое исполняемое поведение начинается с наблюдаемого RED → GREEN. Архитектурный guard проверяет все слои и намеренно сломанные fixtures, а не только наличие каталогов. Backend владеет собственным `openspec/`; source-проверка не равна production acceptance.

## Конфигурация

Порядок: публичный `settings.toml` → `settings.dev.toml` или `settings.prod.toml` → явно выбранный development dotenv → переменные процесса → типизированная валидация. Dynaconf не подбирает секретный `.env` автоматически. `SUDEO_DEV_DOTENV_PATH` разрешён только при `SUDEO_ENV=development`; файл разбирается без изменения окружения и без интерполяции. В production dotenv запрещён. Переменные процесса всегда имеют приоритет.

[`.env.example`](.env.example) — только публичный шаблон. Реальные credentials передавать через согласованный защищённый runtime/Vault; не хранить в checkout, TOML, build args или логах. Обязательно задать абсолютный `SUDEO_DATABASE_PATH` в приватном постоянном каталоге **вне checkout**, разрешённые origins и SMTP host/sender. Ошибки настроек и repr не раскрывают секретные значения.

## Запуск

```bash
uv run --no-sync python -m app.run
# Эквивалент ASGI factory:
uv run --no-sync uvicorn app.api.api:create_app --factory --host 127.0.0.1 --port 8000 --no-access-log --no-proxy-headers
```

По умолчанию production mode требует полной конфигурации. В явно выбранном development доступны `/docs` и `/openapi.json`; в production они отключены. Для согласованного стенда явный `SUDEO_STAND_DOCS=true` включает только `/api/docs/` и `/api/openapi.json` на домене проекта, без development mode и изменения SMTP/TLS-проверок. По умолчанию флаг `false`; допустимы только буквальные `true`/`false`. Ingress сохраняет `/api` без `root_path` и повторного префикса. Dev-процесс не является production deployment. Доверенные proxy headers по умолчанию выключены; будущий ingress требует явного trusted-proxy контракта, а не доверия любому `X-Forwarded-For`.

Frontend dev-server проксирует `/api/enquiries` на `http://127.0.0.1:8000`; `SUDEO_DEV_API_TARGET` допускает только loopback HTTP. Нужны оба процесса. Для production frontend отдельно задаются согласованные HTTPS endpoint и enable/privacy gates.

Локальный SMTP sink без почтовой учётки:

```bash
uv run --no-sync python -m aiosmtpd -n -l 127.0.0.1:1025 -c aiosmtpd.handlers.Sink
```

Sink отбрасывает сообщения, не отправляет их в настоящий ящик и не печатает содержимое. Только для такого теста разрешены development + loopback host + `plain` + `SUDEO_ALLOW_INSECURE_LOOPBACK=true` и тестовый sender. Production допускает проверяемый STARTTLS/SMTPS.

## API и данные

- `POST /api/v1/enquiries` — основной endpoint; `POST /api/enquiries` — совместимый alias без дублирования Swagger.
- `GET /health/live` — процесс жив; `/health/ready` — хранилище доступно, **не доказательство доставки в ящик**.
- `Idempotency-Key` обязателен. `201 {status: accepted, durable: true, id}` появляется только после атомарной записи enquiry + outbox. Повтор key/payload возвращает тот же id; конфликт —409.
- Ошибки:400/422 validation,415 content type,413 body size,429 rate limit,503 storage/capacity. Реальные error DTO документированы в OpenAPI. Envelope содержит `success=false`, `error.code/message/details`, очищенные `request` metadata, `service` и `status`; значения формы/исключений не отражаются.
- Request-ID ограничен допустимыми символами/размером, иначе создаётся UUID. Это корреляция, не авторизация. CORS также не является авторизацией.
- Получатель фиксирован сервером: `info@sudeo.ru`. Worker использует lease, bounded retry/backoff и до пяти попыток, затем `dead` для операторского разбора. Семантика SMTP — at-least-once при сбое между ответом SMTP и фиксацией результата, не exactly-once. Message-ID стабилен для одной заявки.
- Миграция каталогов не изменяет SQLite schema, request hashes или сохранённые заявки. Защищённые права БД/sidecars и durable storage остаются обязательны.

## Добавление фичи

1. Создать backend OpenSpec change и наблюдаемый RED тест.
2. Добавить domain сущности/Protocol, orchestration в `app/use_cases/<feature>`, I/O адаптер в `infrastructure`, HTTP DTO/роутер/Depends в `app/api`.
3. Собрать конкретные зависимости в composition root; подключить роутер явно. Фабрика поддерживает `additional_routers`, что проверено реальным TestClient без изменения бизнес-логики заявок.
4. Определить отдельную авторизацию, limits, persistence и lifecycle. Публичный endpoint формы не является permission-моделью для новых непубличных функций.
5. Проверить domain/use-case guards, существующие сценарии и wheel outside-checkout. Не вводить универсальные BaseRepository, динамический discovery или shared Python imports между приложениями без требования.

## Контейнер и предел готовности

[`Dockerfile`](Dockerfile) использует digest-pinned Python3.13, frozen runtime-only dependencies и UID/GID10001. Данные — отдельный volume `/var/lib/sudeo`. CI stage `verify-backend-image` собирает образ, выполняет реальный disposable readiness/persistence smoke и сохраняет exact-revision archive+SHA256. Frontend Pages release зависит и от image check. Наличие YAML не означает, что удалённый CI уже выполнялся.

Операторский порядок и rollback: [`ci-cd/README.md`](ci-cd/README.md). Production host/ingress, защищённые SMTP bindings, deadline/lease, dead backlog, retention/backup/restore, реальная inbox-приёмка и activation должны быть подтверждены отдельно. Локальный sink, wheel и зелёные source tests не доказывают production rollout. Docker на общем сервере — только через согласованный операторский маршрут.
