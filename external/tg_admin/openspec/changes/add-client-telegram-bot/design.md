# DRAFT: архитектурное предложение

## Framework
Предварительный выбор — aiogram 3: async-native Python, Router/Dispatcher и FSM подходят для диалогового бота. python-telegram-bot также является asyncio-фреймворком и остаётся допустимой альтернативой; универсальное превосходство не заявляется. Собственный HTTP polling/Telegram protocol и MTProto здесь не нужны.

Официальные источники, реально прочитанные 2026-12-20:
- https://docs.aiogram.dev/en/latest/dispatcher/long_polling.html — HTTP200, документация aiogram3.34.0; polling lifecycle, shutdown/cancellation и отсутствие exactly-once гарантии.
- https://docs.aiogram.dev/en/latest/dispatcher/finite_state_machine/index.html — HTTP200, aiogram3.34.0; Router/FSM example.
- https://docs.python-telegram-bot.org/en/stable/ — HTTP200, python-telegram-bot22.8; asyncio/Application/ConversationHandler.

Версии заголовков документации не считаются результатом установки/проверкой совместимости или pinned dependency selection. Client-side web search не сработал из-за backend/transport, поэтому использованы прямые GET официальных источников без credentials.

## Proposed module boundaries
`external/tg_admin/` — отдельный Python package и tests, свой lockfile, окружение и OpenSpec в `openspec/`; один общий Git root. Родительский `external/openspec/` регулирует только границы коллекции приложений, не дублирует требования бота. Frontend npm/Pages workflow не запускает Python-бота. Backend остаётся заготовкой. Зависимости и CLI выбирать после регистрации/согласования конкретного сценария.

## Runtime proposal, not activated
Для одного экземпляра предлагается long polling без публичного ingress; webhook/scale/storage — только при отдельном обосновании. Нельзя молча удалять существующий webhook или pending updates. Нельзя запускать второй poller на том же токене. Redis/PostgreSQL не добавляются ради заготовки.

## Security
Не добавлять токен, complete one-time URL, реальные updates, телефоны и содержимое обращений в source/tests/logs. Получение секрета — только проверенным private-profile intake или согласованной защищённой формой; применение credential — отдельное разрешённое действие. Config validation/errors/logging должны исключать исходный credential. Никаких admin-команд, доступа к серверу/Hermes или чужим чатам по одному названию каталога. Нельзя выдавать MemoryStorage за durable queue или обещать exactly-once доставка.

## Open decisions
Клиентский сценарий, human assignee, администраторы/recipient, поля/срок хранения данных, production runtime и live acceptance не определены. До их согласования не проектируется фиктивная CRM/доставка.
