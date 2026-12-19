import { services } from "@shared/content/siteContent";
import type { ServicePageModel } from "./types";
export const selectServiceBySlug = (slug?: string): ServicePageModel | undefined => services.find((service) => service.slug === slug);

export const selectRelatedServices = (slug: string): ServicePageModel[] => {
    const slugs = slug === "digital-marketing"
        ? ["contextual-advertising", "seo", "targeted-advertising", "smm"]
        : slug === "crm" ? ["web-development", "ai-agents"]
        : slug === "ai-agents" ? ["crm", "web-development"]
        : slug === "web-development" || slug === "mobile-apps" ? ["crm", "digital-marketing"]
        : ["digital-marketing", "web-development"];
    return slugs.flatMap((id) => services.filter((service) => service.slug === id));
};
