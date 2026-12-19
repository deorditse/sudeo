import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("long badges shrink and wrap inside narrow card content without clipping", () => {
    const css = readFileSync(new URL("./Badge.module.scss", import.meta.url), "utf8");
    const badge = css.match(/\.badge\s*\{([^}]+)\}/)?.[1] ?? "";
    assert.match(badge, /min-width:\s*0/);
    assert.match(badge, /max-width:\s*100%/);
    assert.match(badge, /overflow-wrap:\s*anywhere/);
    assert.doesNotMatch(badge, /overflow:\s*(hidden|clip)|white-space:\s*nowrap/);
});
