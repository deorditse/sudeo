import assert from "node:assert/strict";
import test from "node:test";
import { services } from "./siteContent.ts";
import * as content from "./siteContent.ts";

test("catalog exposes all nine service destinations from the approved brief", () => {
    assert.deepEqual(services.map((service) => service.slug).sort(), [
        "ai-agents", "web-development", "mobile-apps", "crm", "digital-marketing",
        "contextual-advertising", "seo", "targeted-advertising", "smm",
    ].sort());
});


test("home FAQ preserves all six approved decision topics", () => {
    assert.deepEqual(content.homeFaq.map((item) => item.question), [
        "Можно заказать одну услугу?",
        "Я понимаю задачу, но не знаю, какое решение нужно.",
        "Как определяется стоимость?",
        "Сколько времени занимает работа?",
        "Вы разрабатываете CRM с нуля или внедряете готовые?",
        "Что происходит после запуска?",
    ]);
    assert.ok(content.homeFaq.every((item) => item.answer.trim().length > 40));
});

test("service taxonomy has exactly three groups and owns each service once", () => {
    const groups = (content as unknown as { serviceGroups: { id: string; slugs: string[] }[] }).serviceGroups;
    assert.ok(Array.isArray(groups), "three-group catalog is missing");
    assert.deepEqual(groups.map((group) => group.id), ["ai", "development", "marketing"]);
    const members = groups.flatMap((group) => group.slugs);
    assert.deepEqual([...members].sort(), services.map((service) => service.slug).sort());
    assert.equal(new Set(members).size, members.length);
});
