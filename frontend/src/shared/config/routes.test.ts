import assert from "node:assert/strict";
import test from "node:test";
import { services } from "../content/siteContent.ts";
import { routeManifest, getNavigationItem } from "./routes.ts";

test("every approved service is indexable and discoverable in public navigation", () => {
    for (const service of services) {
        const path = `/services/${service.slug}`;
        const route = routeManifest.find((item) => item.path === path);
        assert.ok(route, `missing route ${path}`);
        assert.ok(route.indexable && route.sitemap);
        assert.equal(route.clientEntry, "src/pages/service/ui/ServicePage/ServicePage.tsx");
        assert.ok(getNavigationItem(path), `missing navigation ${path}`);
    }
});

test("discussion links stay local on home and use only known service context", async () => {
    const routing = await import("./routes.ts");
    const target = (routing as unknown as { getEnquiryHref: (path: string) => string }).getEnquiryHref;
    assert.equal(typeof target, "function", "contextual discussion routing is missing");
    assert.equal(target("/"), "/#contact");
    assert.equal(target("/services/crm/"), "/contacts?service=crm#contact");
    assert.equal(target("/about"), "/contacts#contact");
    assert.equal(target("/services/unknown"), "/contacts#contact");
});
