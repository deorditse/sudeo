import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("bullet panel reserves only its marker and lets enlarged list text wrap", () => {
    const css = readFileSync(new URL("./BulletPanel.module.scss", import.meta.url), "utf8");
    assert.match(css, /grid-template-columns:\s*24px minmax\(0,\s*1fr\)/);
    assert.match(css.match(/\.bulletPanel\s*\{([^}]+)\}/)?.[1] ?? "", /overflow-wrap:\s*anywhere/);
});
