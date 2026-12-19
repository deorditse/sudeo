# Requirement-by-requirement completion continuation

## Название
Сверка всех действующих SUDEO спецификаций с текущей реализацией.
## Цель
Выполнить доступные локальные недоделки и составить полную проверяемую матрицу без формального закрытия внешних gates.
## Контекст
Прямое поручение пользователя «выполни до конца и пройдись по всем спекам» продолжает утверждённые r2/visual и временный контент. Они повторно не согласуются. Owning Issue31 сохраняется.
## Что делаем
Механическая инвентаризация canonical5 + активные delta3 и source56assertions; сверка каждого Requirement/Scenario. Исправление нарушений семантики временных карточек и дублирования контактной конфигурации через RED→GREEN; все обязательные responsive widths из канона; actual UI form fault-injection в герметичном fixture без внешних sends; обновление текущего verification с сохранением исторического r2 snapshot.
## Что НЕ делаем
Не выбираем произвольно server/provider/legal entity, не отправляем реальные письма, не меняем production/DNS/GitHub permissions, не повышаем budgets, не переписываем молча принятые каноны/approval и не возвращаем старый дизайн ради устаревшего требования. Независимую приёмку и внешние интеграции не имитируем.
## Критерии приёмки
- [x] Каждое действующее требование/сценарий отражено в матрице с evidence или точным blocker.
- [x] Локальные исправления прошли наблюдаемый RED→GREEN и общие quality gates.
- [x] Требуемые430/440/1024 widths дополнены к полной матрице; current candidate receipts не подменены историческими.
- [x] verification актуален, original planning bytes сохранены, Issue содержит реальный progress/readback.
## Вопросы
Фактические профили/кейсы, server+mail delivery, operator/legal/analytics, unavailable browsers/devices, независимый принимающий и release остаются owner/authorization-dependent. Canonical legacy orbit requirement конфликтует с текущей принятой статической home presentation: не объявлять выполненным без явного нормативного supersession.
## Evidence
manager/artifacts/redesign-sudeo-site/spec-completion/inventory.json; before.zip. Дальнейшие raw receipts в этом каталоге.
## Rollback
Восстановить только scoped изменения из before.zip, не трогать прежний staged/unstaged state. Исторический planning snapshot/прошлые evidence не удалять.
Current evidence: inventory45/92+delta6/18→effective47/104; actual46tests Node22/26,520responsive states, menu/FAQ/CTA/noJS/reduced motion, clean6hydration pairs, real delayed lazy loader, hermetic8groups form checks,6isolatedLH reports. Original first-run98/failing harness receipts retained. Canonical full-library strict warnings and legacy animation conflict NOT silently cleared. External full-task criteria remain open; current verification.md states this explicitly.
