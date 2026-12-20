import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("privacy copy consumes the same contact setting as the shared email links", () => {
    const source = readFileSync(new URL("../../pages/privacy/model/selectors.ts", import.meta.url), "utf8");
    assert.match(source, /from "@shared\/content\/contactStatus"/);
    assert.match(source, /contactStatus\.email/);
    assert.doesNotMatch(source, /info@sudeo\.ru/);
});
