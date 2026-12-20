# Название
Готовый клиентский контент без внутренних заглушек и статусов разработки.
# Цель
Убрать на всех публичных страницах обещания заполнить позже, редакционные оговорки и инженерные комментарии; заменить содержательными текстами.
# Контекст
Прямое поручение пользователя: не оставлять незаполненные блоки/пометки «в разработке», «требует проверки/добавления»; отдельно отвергнуты пояснения о будущих профилях основателей и составе штата. Это bounded copy/presentation replacement в уже утверждённом редизайне, не право выдумывать биографии, клиентов, метрики, юридическое лицо или подключённую доставку.
# Что делаем
Полная инвентаризация visible copy/alt; готовые блоки экспертизы/подхода вместо персональных заглушек, завершённые примеры решений с ясной рамкой «пример/сценарий» без client-result claims. Инженерные статусы и недостающие данные — только в документации. Default contact surface показывает работающий mailto и полноценный бриф, не выключенную форму/кнопку. Настроенный HTTP form остаётся gated с прежним receipt contract. /privacy — полезная информация об обращениях и данных без выдуманной правовой политики. Материалы сценария — человекочитаемый текст и актуальное изображение/иллюстрация вместо необъяснённого raw JSON/устаревших публичных captions.
# Что НЕ делаем
Не создаём вымышленных сотрудников/основателей/клиентов/показателей/реквизитов; не маскируем примеры под выполненные клиентские проекты. Не включаем HTTP delivery без одобренных prerequisites, не отправляем реальные письма, не меняем аналитическую consent/legal scheme, host/permissions/deployment. Не трогаем замороженный approved ZIP и не считаем весь parent принятым.
# Критерии приёмки
- [x] Все20public routes имеют заполненный клиентский текст без отвергнутых placeholders и инженерных статусов.
- [x] Contact путь полностью доступен через подтверждённую почту без dead submit controls; configured HTTP client сохраняет validation/receipt/error/idempotency контракт.
- [x] SSR negative/positive copy contracts, full tests/lint/build и реальные browser reflow/contact checks проверены на новом candidate.
- [x] Материалы/links/alt/metadata согласованы; task progress и handoff прикреплены и прочитаны обратно.
# Вопросы
Фактические люди/кейсы, legal/operator/provider и реальная server delivery остаются private task inputs, не публичными пустыми блоками. Старое отдельное решение по orbit не повторяем.
# Evidence
Exact before.zip в manager/artifacts/redesign-sudeo-site/public-copy-completion/. Предыдущий cross-browser candidate и native comment1634 сохранены как история.
Выполнение этих четырёх критериев подтверждено поставкой comment1635/assets320–321 с точным download readback,50tests,520Chromium+520Firefox states, live-copy40/noJS40/contact-navigation4. Текущая проверка archive-push-audit/ повторила50tests/lint/build и configured HTTP fixture; source/public и весь runtime export byte-identical браузерному кандидату /assets/index-CYPUEp4l.js. Эти отметки относятся только к bounded public-copy scope, не к незавершённым критериям parent tasks.md.
# Rollback
Восстановить только scoped файлы из before.zip, сохранив предыдущий staged/unstaged state; не использовать reset/clean и не удалять историю.
