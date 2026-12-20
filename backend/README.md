# SUDEO backend

Собственный OpenSpec находится в `openspec/`; команды выполняются из `backend/` с CLI2.4.1. Frontend requirements не являются серверным API-контрактом.

Сейчас здесь нет executable server, framework, dependency lock, target или live delivery. Получатель писем подтверждён пользователем: `info@sudeo.ru`. Не раскатывать `.gitkeep` и документацию как работающий backend. Для реальной отправки остаются почтовый provider/SMTP/API, sender и защищённые credentials, API/data/anti-spam/idempotency контракт и применимое согласование; после — TDD, настоящая доставка, rollback и операторский preflight. Адрес получателя не является SMTP-доступом.

Границы текущей локальной корректировки: [proposal](openspec/changes/application-openspec-ownership/proposal.md), [tasks](openspec/changes/application-openspec-ownership/tasks.md). Парный пакет — `../frontend/openspec/changes/split-frontend-backend/`.
