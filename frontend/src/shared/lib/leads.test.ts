import assert from "node:assert/strict";
import test from "node:test";

const payload = { name: "Demo", contact: "@demo_user", service: "crm", task: "Тестовая задача без персональных данных.", page: "/contacts", submittedAt: "2026-12-17T00:00:00.000Z", utm: { source: null, medium: null, campaign: null } };
const load = async () => {
    const path = "./leads.ts";
    const module = await import(path).catch(() => ({}));
    assert.equal(typeof module.deliverEnquiry, "function", "lead adapter is missing");
    return module;
};

test("lead adapter accepts only the documented durable receipt and carries idempotency", async () => {
    const { deliverEnquiry } = await load();
    let sent: RequestInit | undefined;
    const transport = async (_url: string, init: RequestInit) => {
        sent = init;
        return new Response(JSON.stringify({ status: "accepted", durable: true, id: "fixture-lead-1" }), { status: 201, headers: { "Content-Type": "application/json" } });
    };
    const receipt = await deliverEnquiry("https://example.invalid/leads", payload, "fixture-key", transport);
    assert.equal(receipt.id, "fixture-lead-1");
    assert.equal((sent?.headers as Record<string, string>)["Idempotency-Key"], "fixture-key");
    assert.deepEqual(JSON.parse(String(sent?.body)), payload);
});

test("HTTP success without an explicit durable acceptance is never delivery success", async () => {
    const { deliverEnquiry } = await load();
    for (const [status, response] of [
        [200, {}], [200, { status: "accepted", id: "x" }],
        [200, { status: "accepted", durable: false, id: "x" }],
        [200, { status: "queued", durable: true, id: "x" }],
        [200, { status: "accepted", durable: true, id: "" }],
        [500, { status: "accepted", durable: true, id: "x" }],
    ] as const) {
        await assert.rejects(() => deliverEnquiry("https://example.invalid/leads", payload, "fixture-key", async () => new Response(JSON.stringify(response), { status })));
    }
});

test("unsafe lead URLs are rejected before transport", async () => {
    const { deliverEnquiry } = await load();
    let calls = 0;
    for (const endpoint of ["http://example.invalid/leads", "/leads", "https://fixture:***@example.invalid/leads", "https://example.invalid/leads#fragment"]) {
        await assert.rejects(() => deliverEnquiry(endpoint, payload, "fixture-key", async () => { calls += 1; return new Response("{}"); }));
    }
    assert.equal(calls, 0);
});

test("lead requests are bounded and cannot forward cookies or follow redirects", async () => {
    const { deliverEnquiry } = await load();
    let sent: RequestInit | undefined;
    await deliverEnquiry("https://example.invalid/leads", payload, "fixture-key", async (_url: string, init: RequestInit) => {
        sent = init;
        return new Response(JSON.stringify({ status: "accepted", durable: true, id: "fixture-lead" }));
    });
    assert.equal(sent?.redirect, "error");
    assert.equal(sent?.credentials, "omit");
    assert.ok(sent?.signal instanceof AbortSignal);
});

test("an already cancelled owner cannot start a lead request", async () => {
    const { deliverEnquiry } = await load();
    const controller = new AbortController();
    controller.abort();
    let calls = 0;
    await assert.rejects(() => deliverEnquiry("https://example.invalid/leads", payload, "fixture-key", async () => {
        calls += 1;
        return new Response(JSON.stringify({ status: "accepted", durable: true, id: "fixture-lead" }));
    }, controller.signal));
    assert.equal(calls, 0);
});

test("local development uses the same-origin API without enabling unconfigured production", async () => {
    const { getLeadConfiguration } = await load();
    assert.equal(typeof getLeadConfiguration, "function", "delivery configuration is missing");
    assert.deepEqual(getLeadConfiguration({ DEV: true }), { endpoint: "/api/enquiries", enabled: true, localDevelopment: true });
    assert.equal(getLeadConfiguration({ DEV: false }).enabled, false);
    assert.equal(getLeadConfiguration({ DEV: true, VITE_LEAD_ENABLED: "false" }).enabled, false);
    assert.equal(getLeadConfiguration({ DEV: true, VITE_LEAD_ENDPOINT: "https://example.invalid/api" }).enabled, false);
    assert.equal(getLeadConfiguration({ DEV: false, VITE_LEAD_ENDPOINT: "https://example.invalid/api", VITE_LEAD_ENABLED: "true", VITE_PRIVACY_APPROVED: "true" }).enabled, true);
});

test("HTTP exception is restricted to explicit same-origin loopback development", async () => {
    const { deliverEnquiry } = await load();
    const sent: string[] = [];
    const transport = async (url: string) => {
        sent.push(url);
        return new Response(JSON.stringify({ status: "accepted", durable: true, id: "local-fixture" }));
    };
    await deliverEnquiry("/api/enquiries", payload, "fixture-key", transport, undefined, { origin: "http://localhost:5173", development: true });
    assert.deepEqual(sent, ["http://localhost:5173/api/enquiries"]);
    for (const [endpoint, context] of [
        ["/api/enquiries", { origin: "http://localhost:5173", development: false }],
        ["http://example.invalid/api", { origin: "http://localhost:5173", development: true }],
        ["http://localhost:8000/api", { origin: "http://localhost:5173", development: true }],
        ["/api/enquiries", { origin: "http://192.0.2.1:5173", development: true }],
    ] as const) await assert.rejects(() => deliverEnquiry(endpoint, payload, "fixture-key", transport, undefined, context));
    assert.equal(sent.length, 1);
});
