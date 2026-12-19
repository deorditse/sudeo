import assert from "node:assert/strict";
import { mkdir, mkdtemp, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import test from "node:test";
import { preview } from "vite";

test("preview resolves extensionless public routes to their own static document", async () => {
    const cache = path.resolve("node_modules/.tmp");
    await mkdir(cache, { recursive: true });
    const fixture = await mkdtemp(path.join(cache, "preview-contract-"));
    await mkdir(path.join(fixture, "services"));
    await writeFile(path.join(fixture, "index.html"), "<h1>HOME FIXTURE</h1>");
    await writeFile(path.join(fixture, "services/index.html"), "<h1>CATALOG FIXTURE</h1>");
    await writeFile(path.join(fixture, "404.html"), "<h1>NOT FOUND FIXTURE</h1>");
    const server = await preview({ logLevel: "silent", build: { outDir: fixture }, preview: { host: "127.0.0.1", port: 0, strictPort: true } });
    try {
        const address = server.httpServer.address();
        assert.ok(address && typeof address !== "string");
        const origin = `http://127.0.0.1:${address.port}`;
        const response = await fetch(`${origin}/services?service=crm`, { redirect: "manual" });
        assert.equal(response.status, 308);
        assert.equal(response.headers.get("location"), "/services/?service=crm");
        const document = await fetch(`${origin}/services/`);
        assert.match(await document.text(), /CATALOG FIXTURE/);
        const missing = await fetch(`${origin}/unknown-route`);
        assert.equal(missing.status, 404);
        assert.match(await missing.text(), /NOT FOUND FIXTURE/);
    } finally {
        await new Promise<void>((resolve, reject) => server.httpServer.close((error) => error ? reject(error) : resolve()));
        await rm(fixture, { recursive: true, force: true });
    }
});
