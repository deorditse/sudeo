import type { ContactsPageModel } from "./types";
export const selectContactsPageModel = (): ContactsPageModel => ({
    responseTime: "Расскажите о компании, задаче и желаемом результате — это поможет перейти к предметному обсуждению.",
    privacyNotice: "Контактные данные используются только для ответа на запрос.",
});