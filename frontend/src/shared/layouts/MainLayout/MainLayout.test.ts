import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

test("footer columns adapt to text size and bottom actions may wrap", () => {
    const css = readFileSync(new URL("./MainLayout.module.scss", import.meta.url), "utf8");
    const sitemap = css.match(/\.footerSitemap\s*\{([^}]+)\}/)?.[1] ?? "";
    assert.match(sitemap, /repeat\(auto-fit,\s*minmax\(min\(100%,\s*9rem\),\s*1fr\)\)/);
    const bottom = css.match(/\.footerBottom\s*\{([^}]+)\}/)?.[1] ?? "";
    assert.match(bottom, /flex-wrap:\s*wrap/);
});

test("corporate footer email has a touch-sized target", () => {
    const source = readFileSync(new URL("./MainLayout.tsx", import.meta.url), "utf8");
    const css = readFileSync(new URL("./MainLayout.module.scss", import.meta.url), "utf8");
    assert.match(source, /className=\{styles.footerEmail\} to=\{contactStatus.emailHref\}/);
    assert.match(css, /\.footerEmail\s*\{[^}]*min-height:\s*44px/s);
});

test("shared email settings do not hoist the complete service catalog into the eager layout", () => {
    const source = readFileSync(new URL("./MainLayout.tsx", import.meta.url), "utf8");
    assert.match(source, /from "@shared\/content\/contactStatus"/);
    assert.doesNotMatch(source, /from "@shared\/content\/siteContent"/);
});
