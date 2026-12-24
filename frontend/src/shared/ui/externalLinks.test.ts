import assert from "node:assert/strict";
import { mkdir, writeFile } from "node:fs/promises";
import { before, test } from "node:test";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { createElement, type ComponentType, type ReactNode } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { build } from "vite";

type Control = "AppLink" | "AppButton";
type LinkProps = { to: string; children: ReactNode; rel?: string; target?: string };
let controls: Record<Control, ComponentType<LinkProps>>;

before(async () => {
    const entry = path.resolve("node_modules/.tmp/external-links-entry.ts");
    const output = path.resolve("node_modules/.tmp/external-links-contract");
    await mkdir(path.dirname(entry), { recursive: true });
    await writeFile(entry, 'export { AppLink } from "@shared/ui/AppLink/AppLink"; export { AppButton } from "@shared/ui/AppButton/AppButton";');
    await build({
        logLevel: "silent",
        build: {
            ssr: entry,
            outDir: output,
            emptyOutDir: true,
            rollupOptions: { output: { entryFileNames: "links.js" } },
        },
    });
    controls = await import(pathToFileURL(path.join(output, "links.js")).href);
});

const anchor = (control: Control, to: string, props: Partial<LinkProps> = {}) => {
    const html = renderToStaticMarkup(createElement(MemoryRouter, null,
        createElement(controls[control], { to, children: "Перейти", ...props }),
    ));
    const tag = html.match(/<a\b[^>]*>/)?.[0];
    assert.ok(tag, `${control} did not render an anchor`);
    return tag;
};

test("both shared controls open external web destinations in a safe separate context", () => {
    for (const control of ["AppLink", "AppButton"] as const) {
        for (const to of ["https://t.me/sudeo_bot", "http://example.test/", "//example.test/", "HTTPS://example.test/"]) {
            const tag = anchor(control, to);
            assert.match(tag, /\btarget="_blank"/, `${control}: ${to}`);
            assert.match(tag, /\brel="[^"]*\bnoopener\b[^"]*"/);
            assert.match(tag, /\brel="[^"]*\bnoreferrer\b[^"]*"/);
        }
    }
});

test("external link safety cannot be overridden while unrelated rel tokens survive", () => {
    const tag = anchor("AppLink", "https://example.test/", { target: "_self", rel: "nofollow opener" });
    assert.match(tag, /\btarget="_blank"/);
    assert.match(tag, /\brel="[^"]*\bnofollow\b[^"]*"/);
    assert.doesNotMatch(tag, /\bopener\b/);
    assert.match(tag, /\bnoopener\b/);
    assert.match(tag, /\bnoreferrer\b/);
});

test("relative navigation and native contact handlers are not forced into a new context", () => {
    for (const control of ["AppLink", "AppButton"] as const) {
        for (const to of ["/contacts", "/#contact", "/contacts?service=crm#contact", "mailto:info@sudeo.ru", "tel:+70000000000", "/demo/knowledge-agent-guide.txt"]) {
            const tag = anchor(control, to);
            assert.doesNotMatch(tag, /\btarget="_blank"/, `${control}: ${to}`);
            assert.doesNotMatch(tag, /\brel=/, `${control}: ${to}`);
            if (to.startsWith("mailto:") || to.startsWith("tel:")) assert.ok(tag.includes(`href="${to}"`));
        }
    }
    const explicit = anchor("AppLink", "/contacts", { target: "_blank", rel: "help" });
    assert.match(explicit, /\btarget="_blank"/);
    assert.match(explicit, /\brel="help"/);
});
