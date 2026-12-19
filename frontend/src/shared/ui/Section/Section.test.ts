import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

test("enquiry surface uses the approved pale-green background and dark ink", async () => {
    const source = await readFile(new URL("./Section.module.scss", import.meta.url), "utf8");
    const form = source.match(/\.form\s*\{([^}]+)\}/)?.[1] ?? "";
    assert.match(form, /background:\s*#e5e9d9/);
    assert.match(form, /color:\s*#11130f/);
});
