# SUDEO backend

Общий расширяемый **FastAPI-проект**, а не отдельный SMTP-скрипт. Первый работающий bounded context — `enquiries`: приём обращений, транзакционная outbox и SMTP-доставка. Python 3.13–3.14; зависимости зафиксированы в `pyproject.toml` и `uv.lock`. Один Git root остаётся выше `backend/`.

## Структура

```text
src/sudeo_backend/
  main.py                       # application factory и composition root
  core/{config,lifespan}.py      # общие настройки и lifecycle фоновых задач
  api/
    router.py                   # явный реестр роутеров
    health.py                   # liveness/readiness
    middleware.py               # ограничение и проверка входящего JSON
    errors.py                   # безопасный формат ошибок
  modules/enquiries/
    config.py                   # настройки первой фичи
    api/                        # роутер, Pydantic-схемы, Depends
    domain/                     # чистые бизнес-правила и immutable values
    application/                # use cases и Protocol-порты
    infrastructure/             # SQLite и SMTP-адаптеры
tests/                          # unit, integration, архитектурные проверки
```

Зависимости направлены внутрь. `domain`/`application` не импортируют FastAPI, Pydantic, SQLite, SMTP или HTTP; DTO не являются доменными сущностями. Импорт `main.py` не открывает БД или SMTP. HTTP-обработчик сохраняет заявку; письмо отправляет отдельный worker.

## Установка и проверки

Все команды — из `backend/`:

```bash
uv sync --frozen
uv run --no-sync pytest
uv run --no-sync ruff check .
uv run --no-sync ruff format --check .
```

Новую функциональность начинать с наблюдаемого RED → GREEN → REFACTOR. Архитектурный тест содержит отрицательные fixtures, чтобы проверка импортов не была формальной. Backend владеет собственным `openspec/`; frontend requirements не подменяют серверный контракт.

## Запуск

[`.env.example`](.env.example) содержит только публичный шаблон. Обязательно задать абсолютный `SUDEO_DATABASE_PATH` в приватном постоянном каталоге **вне checkout**, разрешённые origins и SMTP-настройки. Credentials передавать через согласованный защищённый runtime/Vault, не хранить в проекте и не печатать. Некорректная обязательная конфигурация останавливает запуск без вывода секретов.

```bash
uv run --no-sync uvicorn sudeo_backend.main:create_app --factory --host 127.0.0.1 --port 8000 --no-access-log
```

В `SUDEO_ENV=development` доступны Swagger `/docs` и `/openapi.json`; в production они отключены. Для разработки можно добавить `--reload`. Запуск dev-процесса не является production deployment.

Для локальной проверки без почтовой учётки development-группа содержит безопасный SMTP sink. Он отбрасывает сообщения, **не отправляет их в настоящий ящик и не печатает содержимое**:

```bash
uv run --no-sync python -m aiosmtpd -n -l 127.0.0.1:1025 -c aiosmtpd.handlers.Sink
```

Только для такого теста: development, host `127.0.0.1`, port `1025`, mode `plain`, `SUDEO_ALLOW_INSECURE_LOOPBACK=true` и тестовый sender. Остальные обязательные настройки всё равно нужны. Production допускает проверяемый STARTTLS/SMTPS; `plain` для внешних адресов запрещён.

Frontend dev-server проксирует `/api/enquiries` на `http://127.0.0.1:8000`; переопределение `SUDEO_DEV_API_TARGET` разрешает только loopback. Нужны оба dev-процесса — frontend и API. Для production frontend отдельно задаются согласованные HTTPS endpoint и enable/privacy gates.

## API и доставка

- `POST /api/v1/enquiries` — основной документированный endpoint.
- `POST /api/enquiries` — совместимый alias существующей формы, не дубль в Swagger.
- `GET /health/live` — процесс жив.
- `GET /health/ready` — хранилище доступно; **не доказательство SMTP/inbox delivery**.

`Idempotency-Key` обязателен. `201 {status: accepted, durable: true, id}` появляется только после атомарной записи enquiry + outbox. Это сохранение обращения, не подтверждение получения письма человеком. Повтор того же key/payload возвращает тот же id; конфликт —409. Неверный ввод —400/422, content type —415, большой body —413, ограничение частоты —429, заполненная очередь/недоступная БД —503. Ошибки не отражают контактные значения. CORS не заменяет авторизацию.

Серверный получатель фиксирован: `info@sudeo.ru`. Worker использует lease, ограниченный backoff и до пяти попыток, затем `dead` для операторского разбора. Семантика SMTP — at-least-once при сбое между ответом SMTP и фиксацией результата, не exactly-once. Message-ID стабилен для одной заявки. БД создаётся с защищёнными правами; runtime и credentials не включаются в Git.

## Как добавить новую фичу

1. Создать backend OpenSpec change и сначала тест требуемого поведения.
2. Добавить `modules/<feature>/`: бизнес-правила в `domain`, use cases/порты в `application`, I/O в `infrastructure`, HTTP DTO/роутер/Depends в `api`.
3. Настройки хранить у фичи; зависимости собрать в `main.py`. Не добавлять её логику в `enquiries` или SMTP-адаптер.
4. Подключить `APIRouter` в `api/router.py` под `/api/v1/<feature>`. Для внешней/тестовой сборки фабрика принимает `additional_routers`; тест доказывает подключение независимого роутера без изменения заявок.
5. Явно определить авторизацию, CORS, лимиты входа, persistence и lifecycle. Публичный endpoint формы **не является** моделью разрешений для непубличных новых функций.
6. Выполнить unit/integration/architecture checks и regression существующих модулей. Не вводить универсальные BaseRepository или динамический discovery плагинов без потребности.

## Граница готовности

Код и локальная цепочка HTTP → БД → реальный loopback SMTP проверяются без боевых секретов. Production-провайдер/sender, защищённое подключение, runtime, backup/restore, retention/deletion policy и реальная приёмка почты требуют отдельного операторского preflight. Sink receipt и зелёные тесты не означают выполненный production rollout.

## Контейнер и image CI

[`Dockerfile`](Dockerfile) собирает runtime из зафиксированного digest Python 3.14 и frozen `uv.lock`, без dev-зависимостей. Приложение работает как UID/GID `10001`, данные — в отдельном volume `/var/lib/sudeo`. SMTP credentials не включаются в образ. Production HTTP публиковать только через согласованный TLS ingress, доверенные proxy headers по умолчанию отключены.

CI stage `verify-backend-image` после backend tests собирает образ, запускает реальный smoke с read-only rootfs и проверяет сохранение заявки/идемпотентности после удаления и повторного создания контейнера на том же временном volume. SMTP smoke направлен только на закрытый loopback-порт внутри тестового контейнера: внешних писем он не отправляет. Проверенный образ и SHA256 архива сохраняются как CI artifact; это ещё не production CD. Frontend Pages release зависит и от image check.

Операторский порядок и границы production-конфигурации: [`ci-cd/README.md`](ci-cd/README.md). Запуск Docker на общем сервере — через согласованного оператора; наличие команд в документации не даёт прав на изменение Docker daemon.
