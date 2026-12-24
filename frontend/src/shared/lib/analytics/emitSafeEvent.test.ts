import assert from "node:assert/strict";
import test from "node:test";
import { emitSafeEvent } from "./emitSafeEvent.ts";
import * as analytics from "./emitSafeEvent.ts";

const withEvents = (run: (captured: unknown[]) => void) => {
    const target = new EventTarget();
    const previous = Object.getOwnPropertyDescriptor(globalThis, "window");
    Object.defineProperty(globalThis, "window", { value: target, configurable: true });
    const captured: unknown[] = [];
    target.addEventListener("sudeo:analytics", (event) => captured.push((event as CustomEvent).detail));
    try { run(captured); } finally {
        if (previous) Object.defineProperty(globalThis, "window", previous);
        else Reflect.deleteProperty(globalThis, "window");
    }
};

test("analytics emits only public route/service identifiers and never enquiry text", () => withEvents((captured) => {
    emitSafeEvent("form_success", { page: "/contacts", service: "crm", contact: "demo@example.invalid", task: "fixture content", name: "override" });
    assert.deepEqual(captured[0], { name: "form_success", page: "/contacts", service: "crm" });
    emitSafeEvent("form_error", { page: "/unknown/private-value?contact=fixture", service: "private-value", reason: "private-value" });
    assert.deepEqual(captured[1], { name: "form_error", page: "/404" });
}));

test("enquiry activations emit one safe click event without contact or arbitrary URL data", () => {
    const track = (analytics as unknown as { trackContactClick?: (href: string, page: string) => void }).trackContactClick;
    assert.equal(typeof track, "function", "enquiry-click tracking is missing");
    withEvents((captured) => {
        track!("/#contact", "/");
        track!("/contacts?service=crm&contact=fixture", "/services/crm");
        track!("#contact", "/about");
        track!("mailto:fixture@example.invalid", "/contacts");
        track!("tel:+10000000000", "/contacts");
        for (const href of ["/services/crm", "https://example.invalid/contacts", "/unknown#contact", "#faq"]) track!(href, "/");
        assert.deepEqual(captured, [
            { name: "contact_click", page: "/" },
            { name: "contact_click", page: "/services/crm", service: "crm" },
            { name: "contact_click", page: "/about" },
            { name: "contact_click", page: "/contacts" },
            { name: "contact_click", page: "/contacts" },
        ]);
        assert.doesNotMatch(JSON.stringify(captured), /fixture|example|contact=|100000/);
    });
});

test("the published Telegram contact emits a safe click without destination data", () => withEvents((captured) => {
    analytics.trackContactClick("https://t.me/sudeo_bot?start=private-fixture#private-fixture", "/contacts?contact=private-fixture");
    for (const href of [
        "https://t.me/another_bot",
        "https://t.me/sudeo_bot_extra",
        "https://t.me.example.invalid/sudeo_bot",
        "https://example.invalid/sudeo_bot",
    ]) analytics.trackContactClick(href, "/contacts");
    assert.deepEqual(captured, [{ name: "contact_click", page: "/contacts" }]);
    assert.doesNotMatch(JSON.stringify(captured), /private-fixture|sudeo_bot|https|start=/);
}));
