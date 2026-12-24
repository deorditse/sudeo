import { getRouteDefinition, normalizePathname, routeManifest, siteUrl } from "../../config/routes.ts";
import { contactStatus } from "../../content/contactStatus.ts";

const telegramContact = new URL(contactStatus.telegramHref);

export type AnalyticsEventName =
    | "service_view"
    | "contact_click"
    | "form_start"
    | "form_success"
    | "form_error";

export const emitSafeEvent = (name: AnalyticsEventName, details: Record<string, string> = {}) => {
    if (typeof window === "undefined") return;
    const safe: Record<string, string> = { name };
    if (details.page) safe.page = getRouteDefinition(details.page.split(/[?#]/)[0]).path;
    if (details.service && routeManifest.some((route) => route.path === `/services/${details.service}`)) safe.service = details.service;
    if (["validation", "delivery", "endpoint_unavailable"].includes(details.reason)) safe.reason = details.reason;
    window.dispatchEvent(new CustomEvent("sudeo:analytics", { detail: safe }));
};

export const trackContactClick = (href: string, page: string) => {
    let url: URL;
    try { url = new URL(href, new URL(page, siteUrl)); } catch { return; }
    if (url.protocol === "mailto:" || url.protocol === "tel:"
        || (url.origin === telegramContact.origin && url.pathname === telegramContact.pathname)) {
        emitSafeEvent("contact_click", { page });
        return;
    }
    const path = normalizePathname(url.pathname);
    const knownForm = url.hash === "#contact" && routeManifest.some((route) => route.path === path);
    if (url.origin !== siteUrl || (path !== "/contacts" && !knownForm)) return;
    const service = url.searchParams.get("service");
    emitSafeEvent("contact_click", { page, ...(service ? { service } : {}) });
};
