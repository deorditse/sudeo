import assert from "node:assert/strict";
import test from "node:test";
import { validateEnquiryForm } from "./slice.ts";

test("a general consultation does not require selecting a service", () => {
    assert.deepEqual(validateEnquiryForm({ name: "Евгений", contact: "@demo_user", service: "", task: "Нужно связать сайт и обработку обращений в CRM." }), {});
});

test("form rejects unusable contacts, unknown services and excessive input", () => {
    const valid = { name: "Demo", contact: "@demo_user", service: "crm", task: "Тестовая задача для обработки обращения в CRM." };
    for (const contact of ["invalid", "one@two", "12345", "@a b c"]) assert.ok(validateEnquiryForm({ ...valid, contact }).contact, contact);
    for (const contact of ["demo@example.invalid", "+7 999 000 00 00", "@demo_user"]) assert.equal(validateEnquiryForm({ ...valid, contact }).contact, undefined);
    assert.ok(validateEnquiryForm({ ...valid, service: "unknown" }).service);
    assert.ok(validateEnquiryForm({ ...valid, name: "A".repeat(101) }).name);
    assert.ok(validateEnquiryForm({ ...valid, task: "A".repeat(4001) }).task);
});
