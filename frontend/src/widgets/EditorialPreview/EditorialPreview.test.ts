import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("information-dense editorial cards remain one column before the desktop breakpoint", () => {
    const source = readFileSync(new URL("./EditorialPreview.tsx", import.meta.url), "utf8");
    const grid = source.match(/<AppGrid\b[^>]*>/)?.[0] ?? "";
    assert.match(grid, /columns=\{1\}/);
    assert.match(grid, /tabletColumns=\{1\}/);
    assert.match(grid, /desktopColumns=\{2\}/);
});
