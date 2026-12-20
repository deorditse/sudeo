# URL migration map

No existing useful URL was removed. No production redirect, canonical move, DNS change or production deployment was performed.

| Existing URL | Treatment |
| --- | --- |
| / | New approved home composition; same address |
| /services | Three-group catalog; same address |
| /services/ai-agents | Same address; three business scenarios/control boundaries |
| /services/web-development | Same address; common service contract |
| /services/mobile-apps | Same address; common service contract |
| /services/digital-marketing | Same address; overview of four channels |
| /cases | Demo listing retained, no invented clients/results |
| /cases/knowledge-agent-demo | Existing explicitly labelled demo retained |
| /about | Roles/approach plus explicit founder-material readiness gap |
| /contacts | Editable service context, no invented response deadline |
| /blog | Preserved; accessible through secondary navigation/footer, not primary header |
| /blog/how-to-start-ai-pilot | Existing article retained |
| /privacy | Existing legal readiness page retained, not represented as final approved legal text |
| /success | Retained and non-indexable; explains that actual confirmation is inline in the form |
| /404 | Retained and non-indexable; unknown-page renderer preserved |

New destinations: /services/crm, /services/contextual-advertising, /services/seo, /services/targeted-advertising, /services/smm. Every new service is in routeManifest, grouped navigation, catalog, metadata and sitemap. All20 routes have a pre-rendered document;18 are indexable. Existing case/privacy/blog URLs are not silently discarded to fit the14 core-page inventory.

Preview redirects are a test-host compatibility measure only. They prevent serving home HTML to a different route and causing hydration recovery. They do not prove that the production host has approved301/308 migration rules.
