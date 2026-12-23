# Уточнение контактов — форма основная, Telegram дополнительный

## Основание и границы
Пользователь прямо указал `@sudeo_bot` как дополнительный контакт и подтвердил основной путь: форма обращения с отправкой письма на `info@sudeo.ru`. Это уточнение текущего frontend scope, не approval backend-стека, credential intake, реальных внешних отправок или запуска бота.

## Что делаем
- Централизовать публичные Telegram handle/URL рядом с email; вывести ссылку в блоке контактов и общем footer.
- Вернуть существующую форму на главную/контакты/встраиваемые enquiry-блоки независимо от наличия runtime endpoint, сохранив service context, валидацию и введённые значения.
- Сделать форму основным интерфейсом; email и Telegram — дополнительные прямые способы связи.
- Сохранить fail-closed gates endpoint/enable/privacy и подтверждённый receipt. Без настроенного обработчика честно показать недоступность онлайн-отправки и оставить дополнительные контакты; не утверждать, что письмо уже отправлено.

## Что не делаем
Не подменять отправку формы mailto и не помещать SMTP credentials в frontend. Не обращаться к Telegram Bot API, не использовать токен, не выбирать владельца/права бота по публичному handle. Не отправлять реальные тестовые письма до отдельной разрешённой проверки.

## Критерии
- [x] SSR contacts и footer содержат корректный `https://t.me/sudeo_bot` и видимый `@sudeo_bot`; наблюдался RED→GREEN.
- [x] Home/contacts/service enquiries содержат настоящую форму, labels и submit; дополнительные контакты не заменяют её; наблюдался RED→GREEN.
- [x] Валидный service query выбирается в форме, неизвестный не отражается как произвольный текст; SSR и browser подтверждены.
- [x] Без обработчика submit недоступен и UI не обещает подтверждённую отправку; сообщение связано с формой через aria-describedby.
- [x] Существующие configured transport/negative receipt/privacy unit-проверки проходят; это synthetic transport, не реальная почта.
- [x] Node22:51/51 tests, audit-gate, lint, full build и frontend strict8/8 PASS; compiled Chromium24 уникальных route/viewport/font-состояния без overflow/runtime errors. На реальных controls synthetic input сохранён, CRM выбран, submit заблокирован без endpoint. Это локальная UI-поставка, не production mail delivery.

## Evidence и ограничения
Private receipts: manager/artifacts/contact-form-telegram/. Telegram/forms/copy RED→GREEN и full-gates.log; compiled release matrix home/contacts/CRM ×390/451/960/1440 ×100/200% root text, плюс native input check. Первый browser harness вызов имел JS selector quoting error; исправлена только диагностическая строка, не приложение. Safari/native/production и реальная доставка не проверялись. Ранее tool-confirmation timeout снят продолжением пользователя и новым штатным разрешённым запуском; старые сообщения о блокировке тестов теперь исторические.

## Серверная граница
Получатель теперь подтверждён: info@sudeo.ru. Нужны разрешённый SMTP/почтовый API, sender credentials через защищённый intake, endpoint и deployment/operator scope. Исторический launch9cb2c95 уже использовал только VITE_LEAD_ENDPOINT и блокировал submit без него; рабочего почтового backend в нём не было. Поэтому восстановление UI не доказывает доставку в почтовый ящик.

## Rollback
Вернуть только изменения contact settings, shared form/footer и связанных тестов/текстов; не откатывать независимые OpenSpec ownership изменения и не трогать секреты/историю.
