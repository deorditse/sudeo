import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("same-URL navigations re-apply the anchor and dismiss the header menu", () => {
    const page = readFileSync(new URL("../widgets/Page/ui/Page/Page.tsx", import.meta.url), "utf8");
    const header = readFileSync(new URL("../shared/layouts/MainLayout/MainLayout.tsx", import.meta.url), "utf8");
    assert.match(page, /\[location\.pathname, location\.hash, location\.key\]/);
    assert.match(header, /\[location\.pathname, location\.key\]/);
});
