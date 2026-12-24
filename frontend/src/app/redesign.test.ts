import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { before, test } from "node:test";
import { pathToFileURL } from "node:url";
import path from "node:path";
import { build } from "vite";

let render: (url: string) => Promise<{ html: string }>;
let publicRoutes: { path: string; title: string; description: string }[];
before(async () => {
    const output = path.resolve("node_modules/.tmp/redesign-test-ssr");
    await build({ logLevel: "silent", build: { ssr: "src/entry-server.tsx", outDir: output, emptyOutDir: true } });
    const entry = await import(pathToFileURL(path.join(output, "entry-server.js")).href);
    render = entry.render;
    publicRoutes = entry.routeManifest;
});
const text = (value: string) => value.replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim();

test("verified Telegram contact is available in contacts and the shared footer", async () => {
    const { html } = await render("/contacts");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    const footer = html.match(/<footer\b[\s\S]*?<\/footer>/)?.[0] ?? "";
    for (const section of [main, footer]) {
        assert.match(section, /href="https:\/\/t\.me\/sudeo_bot"/);
        assert.match(text(section), /@sudeo_bot/);
    }
});

test("home renders the approved proposition and ordered blocks without a team section", async () => {
    const { html } = await render("/");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1];
    assert.ok(main);
    const h1 = text(main.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/)?.[1] ?? "");
    assert.equal(h1, "Разрабатываем сайты, приложения и ИИ-агентов. Помогаем привлекать клиентов.");
    let previous = -1;
    for (const id of ["tasks", "catalog", "projects", "process", "faq", "contact"]) {
        const index = main.indexOf(`id="${id}"`);
        assert.ok(index > previous, `missing or disordered ${id}`);
        previous = index;
    }
    assert.doesNotMatch(main, /Собираем роли вокруг результата/);
    assert.match(main, /href="\/#contact"|href="#contact"/);
});

test("home project and process sections each offer their promised next action", async () => {
    const { html } = await render("/");
    const projects = html.match(/<section\b[^>]*id="projects"[\s\S]*?<\/section>/)?.[0] ?? "";
    const process = html.match(/<section\b[^>]*id="process"[\s\S]*?<\/section>/)?.[0] ?? "";
    assert.match(projects, /href="\/cases"/);
    assert.match(text(projects), /Все проекты/);
    assert.match(process, /href="\/#contact"/);
});

test("CRM renders the accepted comparison and carries service context to contacts", async () => {
    const { html } = await render("/services/crm");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(text(main), /Внедрение готовой CRM/);
    assert.match(text(main), /Разработка CRM с нуля/);
    assert.match(main, /href="\/contacts\?service=crm#contact"/);
    assert.match(main, /id="approaches"/);
    assert.match(main, /id="estimate"/);
});

test("AI service explains three business scenarios with data and human boundaries", async () => {
    const { html } = await render("/services/ai-agents");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(main, /id="business-scenarios"/);
    for (const title of ["Продажи", "Маркетинг", "Аналитика"]) assert.ok(text(main).includes(title));
    assert.match(text(main), /Необходимые данные/);
    assert.match(text(main), /Участие человека/);
});

test("marketing overview leads to four detailed channel pages", async () => {
    const { html } = await render("/services/digital-marketing");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(main, /id="channels"/);
    for (const slug of ["contextual-advertising", "seo", "targeted-advertising", "smm"]) {
        assert.ok(main.includes(`href="/services/${slug}"`), `missing channel ${slug}`);
    }
});

test("marketing overview explains channel selection and the website-to-sales path", async () => {
    const { html } = await render("/services/digital-marketing");
    const choice = html.match(/<section\b[^>]*id="channel-choice"[\s\S]*?<\/section>/)?.[0] ?? "";
    for (const phrase of ["Сформированный спрос", "Новый продукт", "Долгосрочный поиск", "От интереса до продажи", "критерии остановки", "качество обращений"]) assert.ok(text(choice).includes(phrase), phrase);
    for (const slug of ["web-development", "crm", "contextual-advertising", "seo", "targeted-advertising", "smm"]) assert.ok(choice.includes(`href="/services/${slug}"`), slug);
    const other = await render("/services/crm");
    assert.doesNotMatch(other.html, /id="channel-choice"/);
});

test("footer copyright includes the current UTC year rather than a hard-coded date", async () => {
    const { html } = await render("/");
    const footer = html.match(/<footer\b[\s\S]*?<\/footer>/)?.[0] ?? "";
    const year = String(new Date().getUTCFullYear());
    assert.match(footer, new RegExp(`<time[^>]*dateTime="${year}"[^>]*>${year}<`));
});

test("header service menu has three groups and mobile groups are native disclosures", async () => {
    const { html } = await render("/services/crm");
    const desktop = html.slice(html.indexOf('id="site-route-catalog"'), html.indexOf('id="mobile-navigation"'));
    assert.equal((desktop.match(/class="[^"]*catalogGroup[^"]*"/g) ?? []).length, 3);
    assert.match(desktop, /href="\/services"/);
    const mobile = html.match(/<nav[^>]*id="mobile-navigation"[\s\S]*?<\/nav>/)?.[0] ?? "";
    assert.equal((mobile.match(/<details\b/g) ?? []).length, 3);
    assert.equal((mobile.match(/<summary\b/g) ?? []).length, 3);
    assert.doesNotMatch(mobile, /<details[^>]*\bopen=/);
    assert.match(mobile, /href="\/contacts\?service=crm#contact"/);
    for (const href of ["/cases", "/about", "/contacts", "/blog"]) assert.ok(mobile.includes(`href="${href}"`));
});

test("all internal index and information pages render a current breadcrumb", async () => {
    for (const route of ["/services", "/cases", "/about", "/contacts", "/blog", "/privacy"]) {
        const { html } = await render(route);
        const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
        assert.match(main, /<nav aria-label="Хлебные крошки">/, route);
        const crumbs = main.match(/<nav aria-label="Хлебные крошки">([\s\S]*?)<\/nav>/)?.[1] ?? "";
        assert.match(crumbs, /href="\/"/);
        assert.match(crumbs, /aria-current="page"/);
    }
});

test("contacts preselects only a valid service from a contextual link", async () => {
    const { html } = await render("/contacts?service=crm#contact");
    assert.match(html, /data-contact-method="form"/);
    assert.match(html, /<option value="crm" selected="">/);
    const invalid = await render("/contacts?service=unknown#contact");
    assert.doesNotMatch(invalid.html, /<option value="unknown"/);
    assert.match(invalid.html, /<option value="" selected="">Нужна консультация/);
});

test("contact-data page gives complete visitor guidance without invented legal facts", async () => {
    const { html } = await render("/privacy");
    const main = text(html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "");
    assert.match(main, /Обращения и данные/);
    assert.match(main, /info@sudeo\.ru/);
    assert.match(main, /Основной способ связи — форма/);
    assert.match(main, /@sudeo_bot/);
    assert.match(main, /Не отправляйте пароли/);
    assert.doesNotMatch(main, /не утверждённая политика|Финальный документ|payload|endpoint|онлайн-отправка выключена|Данные не продаются/);
});

test("legacy success and contacts do not invent receipt or response deadlines", async () => {
    for (const route of ["/success", "/contacts"]) {
        const { html } = await render(route);
        const main = text(html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "");
        assert.doesNotMatch(main, /одного рабочего дня|Мы получили запрос|Заявка отправлена/);
    }
});

test("company page presents finished expertise and a contextual enquiry", async () => {
    const { html } = await render("/about");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(main, /id="founders"/);
    assert.match(text(main), /Как соединяем разработку и продвижение/);
    assert.doesNotMatch(text(main), /Профили двух основателей|Временная редакция|состав штата/);
    assert.match(main, /id="contact"/);
    const projects = main.match(/<section\b[^>]*id="projects"[\s\S]*?<\/section>/)?.[0] ?? "";
    assert.match(projects, /href="\/cases\/knowledge-agent-demo"/);
    assert.match(text(projects), /Пример решения/);
    assert.ok(main.indexOf('id="projects"') < main.indexOf('id="contact"'));
});

test("company work stages give mobile text a full-width track", async () => {
    const { html } = await render("/about");
    const stages = html.split("От обращения до сопровождения")[1]?.split('id="projects"')[0] ?? "";
    assert.equal((stages.match(/--app-grid-columns:1;/g) ?? []).length, 4);
    assert.doesNotMatch(stages, /--app-grid-columns:2;/);
});

test("demo case publishes honest materials and a contextual continuation", async () => {
    const { html } = await render("/cases/knowledge-agent-demo");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(main, /href="\/services\/ai-agents"/);
    assert.match(main, /href="\/contacts\?service=ai-agents#contact"/);
    assert.match(main, /id="materials"/);
    assert.match(main, /<strong>ИИ-агент<\/strong>/);
    const figure = main.match(/<figure\b[^>]*id="demo-scenario"[\s\S]*?<\/figure>/)?.[0] ?? "";
    assert.match(figure, /<figure[^>]*><figcaption\b/);
    assert.match(text(figure), /Пример ответа по базе знаний/);
    assert.match(main, /href="\/demo\/knowledge-agent-guide.txt"/);
    const fixture = JSON.parse(readFileSync(new URL("../shared/content/knowledgeDemo.fixture.json", import.meta.url), "utf8"));
    assert.equal(fixture.kind, "synthetic-demo");
    assert.ok(text(figure).includes(fixture.source.text));
    assert.ok(text(figure).includes(fixture.examples[0].question));
});

test("example solution includes an original illustration and readable material", async () => {
    const { html } = await render("/cases/knowledge-agent-demo");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(main, /src="\/illustrations\/engineering-role\.webp"/);
    assert.match(main, /alt="Схема ИИ-агента:/);
    const image = readFileSync(new URL("../../public/illustrations/engineering-role.webp", import.meta.url));
    assert.equal(image.toString("ascii", 0, 4), "RIFF");
    assert.equal(image.toString("ascii", 8, 12), "WEBP");
    assert.ok(image.length > 1000);
});

test("project catalog cards explain service and result before the local enquiry", async () => {
    const { html } = await render("/cases");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(text(main), /Услуга: ИИ-агенты и автоматизация/);
    assert.match(text(main), /Результат:/);
    assert.match(main, /id="contact"/);
    assert.ok(main.indexOf('href="/cases/knowledge-agent-demo"') < main.indexOf('id="contact"'));
});

test("service catalog connects complex tasks and real demonstration evidence", async () => {
    const { html } = await render("/services");
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    assert.match(main, /id="solutions"/);
    assert.match(main, /href="\/cases\/knowledge-agent-demo"/);
});

test("an unknown public URL renders the meaningful not-found page", async () => {
    const { html } = await render("/not-a-public-route");
    assert.equal((html.match(/<main\b/g) ?? []).length, 1);
    assert.match(text(html), /Страница не найдена/);
    const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
    for (const href of ["/", "/services", "/contacts"]) assert.ok(main.includes(`href="${href}"`), `missing recovery ${href}`);
});

test("enquiry form is primary with verified alternatives and fails closed without server delivery", async () => {
    for (const route of ["/", "/contacts", "/services/crm", "/about", "/cases"]) {
        const { html } = await render(route);
        const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] ?? "";
        assert.match(main, /href="mailto:info@sudeo\.ru"/);
        const footer = html.match(/<footer\b[\s\S]*?<\/footer>/)?.[0] ?? "";
        assert.match(footer, /href="mailto:info@sudeo\.ru"/);
        assert.match(main, /data-contact-method="form"/);
        assert.equal((main.match(/<form\b/g) ?? []).length, 1);
        for (const label of ["Как к вам обращаться", "Один удобный контакт", "Что нужно сделать"]) assert.ok(text(main).includes(label), route + " missing " + label);
        assert.match(main, /<button[^>]*type="submit"[^>]*disabled=""/);
        assert.match(text(main), /Отправка через форму временно недоступна/);
        assert.doesNotMatch(main, /data-contact-method="email"/);
        assert.doesNotMatch(text(main), /Публичный контакт.*ещё не утверждены/);
    }
});

test("company expertise and example solutions have finished client-facing copy", async () => {
    const about = (await render("/about")).html;
    for (const phrase of ["Как соединяем разработку и продвижение", "Разработка и автоматизация", "Стратегия и продвижение"]) assert.ok(text(about).includes(phrase), phrase);
    for (const asset of ["engineering-role", "strategy-role"]) {
        assert.ok(about.includes(`src="/illustrations/${asset}.webp"`));
        const image = readFileSync(new URL(`../../public/illustrations/${asset}.webp`, import.meta.url));
        assert.equal(image.toString("ascii", 8, 12), "WEBP");
    }
    const catalog = (await render("/cases")).html;
    assert.match(text(catalog), /Примеры решений/);
    for (const phrase of ["Корпоративный сайт", "CRM для входящих обращений"]) assert.ok(text(catalog).includes(phrase), phrase);
    for (const slug of ["web-development", "crm"]) assert.ok(catalog.includes(`href="/services/${slug}"`));
    const home = (await render("/")).html;
    assert.match(home, /src="\/illustrations\/product-system\.webp"/);
    const manifest = JSON.parse(readFileSync(new URL("../shared/content/illustrationProvenance.json", import.meta.url), "utf8"));
    assert.equal(manifest.assets.length, 4);
    assert.ok(manifest.assets.every((asset: { origin: string; depictsRealPerson: boolean }) => asset.origin === "original-procedural-illustration" && asset.depictsRealPerson === false));
});

test("company expertise is exposed as a real two-item list", async () => {
    const { html } = await render("/about");
    const founders = html.match(/<section\b[^>]*id="founders"[\s\S]*?<\/section>/)?.[0] ?? "";
    const list = founders.match(/<ul\b[\s\S]*?<\/ul>/)?.[0] ?? "";
    assert.ok(list, "temporary role collection must be an unordered list");
    assert.equal((list.match(/<li\b/g) ?? []).length, 2);
    assert.doesNotMatch(list, /<article\b/);
});

test("all public routes contain finished visitor copy rather than internal development notes", async () => {
    assert.equal(publicRoutes.length, 20);
    const rejected = /Временная редакция|Профили двух основателей|не утверждённая политика|в процессе работы, а не утверждение|Кейсы будут опубликованы|Реальные проекты добавим|Пока клиентские|Пока показываем|Отправка включается только|не отправляет данные|Финальный документ зависит|не согласованы для запуска|Серверный endpoint|не live ИИ|не свидетельство подключения модели|не клиентский кейс|будут опубликованы после|требует добавления|здесь будет/i;
    for (const route of publicRoutes) {
        const { html } = await render(route.path);
        assert.doesNotMatch(text(html), rejected, route.path);
        assert.doesNotMatch(route.title + " " + route.description, /Статус правовых документов|ответа обработчика|будут опубликованы|временная редакция/i, route.path + " metadata");
        const alt = [...html.matchAll(/alt="([^"]*)"/g)].map((m) => m[1]).join(" ");
        assert.doesNotMatch(alt, rejected, route.path + " alt");
        assert.match(html, /mailto:info@sudeo\.ru/);
    }
});

test("published example materials exclude raw fixtures and obsolete editorial captures", () => {
    for (const relative of ["../../public/demo/knowledge-agent-fixture.json", "../../public/demo/knowledge-agent-scenario.webp", "../../public/illustrations/provenance.json"]) {
        assert.equal(existsSync(new URL(relative, import.meta.url)), false, relative);
    }
    const guide = readFileSync(new URL("../../public/demo/knowledge-agent-guide.txt", import.meta.url), "utf8");
    assert.match(guide, /Пример решения: ИИ-агент/);
    assert.match(guide, /info@sudeo\.ru/);
});

test("every public route preserves the site when opening an external web link", async () => {
    let externalCount = 0;
    let internalCount = 0;
    for (const route of publicRoutes) {
        const { html } = await render(route.path);
        for (const [tag, href] of html.matchAll(/<a\b[^>]*\bhref="([^"]*)"[^>]*>/g)) {
            if (/^(?:https?:)?\/\//i.test(href)) {
                externalCount += 1;
                assert.match(tag, /\btarget="_blank"/, route.path + " " + href);
                assert.match(tag, /\brel="[^"]*\bnoopener\b[^"]*"/);
                assert.match(tag, /\brel="[^"]*\bnoreferrer\b[^"]*"/);
            } else {
                internalCount += 1;
                assert.doesNotMatch(tag, /\btarget="_blank"/, route.path + " " + href);
            }
        }
    }
    assert.ok(externalCount >= publicRoutes.length, "missing external-link coverage");
    assert.ok(internalCount > 0, "missing internal-link coverage");
});