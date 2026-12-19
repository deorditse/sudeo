import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("text primitive can shrink and wrap enlarged words inside its own grid track", () => {
    const css = readFileSync(new URL("./AppText.module.scss", import.meta.url), "utf8");
    const root = css.match(/\.text\s*\{([^}]+)\}/)?.[1] ?? "";
    assert.match(root, /min-width:\s*0/);
    assert.match(root, /overflow-wrap:\s*anywhere/);
    assert.doesNotMatch(root, /overflow:\s*hidden|text-overflow:\s*ellipsis/);
});
