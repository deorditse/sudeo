import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

test("service hero follows the approved flat surface and readable title scale", async () => {
    const css = await readFile(new URL("./DetailHero.module.scss", import.meta.url), "utf8");
    const hero = css.match(/\.hero\s*\{([^}]+)\}/)?.[1] ?? "";
    assert.doesNotMatch(hero, /gradient/);
    assert.match(hero, /background:\s*#11130f/);
    assert.match(css, /\.hero\s+\.title\s*\{/);
});
