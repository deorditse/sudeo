# SUDEO client Telegram bot — DRAFT

Запрошенное место отдельного проекта в общем репозитории. Сейчас здесь только регистрационная заготовка, **не работающий и не запущенный бот**.

Собственный OpenSpec: [proposal](openspec/changes/add-client-telegram-bot/proposal.md), [design](openspec/changes/add-client-telegram-bot/design.md), [tasks](openspec/changes/add-client-telegram-bot/tasks.md), [verification](openspec/changes/add-client-telegram-bot/verification.md). OpenSpec-команды выполняются из `external/tg_admin/` с CLI2.4.1.

Предварительно предлагается Python + aiogram3. До регистрации отдельной задачи нужны подтверждённый человек-ответственный и первый сценарий. Далее — конкретный OpenSpec/apply approval, TDD, воспроизводимая установка и offline-проверки. Существующий frontend и backend не изменяются этим DRAFT.

Публичный контакт `@sudeo_bot` подтверждён пользователем для сайта. Это не проверка Bot API identity предоставленного credential и не доказательство работающего сценария/запуска бота.

Секреты и одноразовые ссылки сюда не помещаются. Polling, webhook, внешние отправки, CRM, административные команды и хостинг не включены автоматически.
