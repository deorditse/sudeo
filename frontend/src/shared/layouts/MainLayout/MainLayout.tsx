import { useEffect, useRef, useState, type ReactNode } from "react";
import { useLocation } from "react-router-dom";
import { getEnquiryHref, getNavigationItem, isNavigationPathActive, navigationGroups, normalizePathname } from "@shared/config/routes";
import { contactStatus } from "@shared/content/contactStatus";
import { MainContent } from "@shared/layouts/MainContent";
import { trackContactClick } from "@shared/lib/analytics";
import { AppLink, AppText, Arrow, Logo } from "@shared/ui";
import styles from "./MainLayout.module.scss";

const primaryNavigation = [
    { path: "/cases", label: "Проекты" },
    { path: "/about", label: "О компании" },
    { path: "/contacts", label: "Контакты" },
];

const serviceNavigationGroups = navigationGroups.filter((group) => group.items.every((item) => item.path.startsWith("/services/")));

const NavigationCatalog = ({ onNavigate, mobile = false }: { onNavigate?: () => void; mobile?: boolean }) => {
    const location = useLocation();
    const currentPath = normalizePathname(location.pathname);
    return (
        <div className={styles.catalogGrid}>
            {serviceNavigationGroups.map((group) => {
                const links = <div className={styles.catalogLinks}>{group.items.map((item) => {
                    const current = currentPath === item.path;
                    return <AppLink className={current ? styles.currentCatalogLink : undefined} key={item.path} to={item.path} aria-current={current ? "page" : undefined} onClick={onNavigate}>{item.label}{current && <span aria-hidden="true">●</span>}</AppLink>;
                })}</div>;
                return mobile ? (
                    <details className={styles.catalogGroup} data-service-group={group.label} key={group.label}>
                        <summary className={styles.groupSummary}>{group.label}</summary>{links}
                    </details>
                ) : (
                    <div className={styles.catalogGroup} data-service-group={group.label} key={group.label}>
                        <AppText className={styles.catalogLabel} size="xs" weight="bold" uppercase>{group.label}</AppText>{links}
                    </div>
                );
            })}
        </div>
    );
};

const Header = () => {
    const [mobileOpen, setMobileOpen] = useState(false);
    const [catalogOpen, setCatalogOpen] = useState(false);
    const location = useLocation();
    const catalogRef = useRef<HTMLDivElement>(null);
    const mobileRef = useRef<HTMLElement>(null);
    const catalogButtonRef = useRef<HTMLButtonElement>(null);
    const menuButtonRef = useRef<HTMLButtonElement>(null);
    const currentItem = getNavigationItem(location.pathname);
    useEffect(() => { setMobileOpen(false); setCatalogOpen(false); }, [location.pathname, location.key]);
    useEffect(() => {
        if (!catalogOpen && !mobileOpen) return;
        const keydown = (event: KeyboardEvent) => {
            if (event.key !== "Escape") return;
            if (catalogOpen) { setCatalogOpen(false); catalogButtonRef.current?.focus(); }
            if (mobileOpen) { setMobileOpen(false); menuButtonRef.current?.focus(); }
        };
        const pointerdown = (event: PointerEvent) => {
            const target = event.target as Node;
            if (catalogOpen && !catalogRef.current?.contains(target)) setCatalogOpen(false);
            if (mobileOpen && !mobileRef.current?.contains(target) && !menuButtonRef.current?.contains(target)) setMobileOpen(false);
        };
        document.addEventListener("keydown", keydown); document.addEventListener("pointerdown", pointerdown);
        return () => { document.removeEventListener("keydown", keydown); document.removeEventListener("pointerdown", pointerdown); };
    }, [catalogOpen, mobileOpen]);
    return (
        <header className={styles.header}>
            <MainContent className={styles.headerInner}>
                <Logo />
                <nav className={styles.desktopNav} aria-label="Основная навигация">
                    <div className={styles.catalog} ref={catalogRef}>
                        <button ref={catalogButtonRef} className={styles.catalogButton} type="button" aria-expanded={catalogOpen} aria-controls="site-route-catalog" onClick={() => setCatalogOpen((value) => !value)}>Услуги <span aria-hidden="true">{catalogOpen ? "−" : "+"}</span></button>
                        <div id="site-route-catalog" className={styles.catalogPanel} hidden={!catalogOpen}><NavigationCatalog onNavigate={() => setCatalogOpen(false)} /><AppLink className={styles.allServices} to="/services" onClick={() => setCatalogOpen(false)}>Все услуги ↗</AppLink></div>
                    </div>
                    {primaryNavigation.map((item) => <AppLink key={item.path} className={isNavigationPathActive(location.pathname, item.path) ? styles.activeNavLink : undefined} to={item.path} aria-current={normalizePathname(location.pathname) === item.path ? "page" : undefined}>{item.label}</AppLink>)}
                </nav>
                <AppLink className={styles.headerAction} to={getEnquiryHref(location.pathname)}>Обсудить задачу <Arrow /></AppLink>
                <button ref={menuButtonRef} className={styles.menuButton} type="button" aria-expanded={mobileOpen} aria-controls="mobile-navigation" aria-label={mobileOpen ? "Закрыть меню" : "Открыть меню"} onClick={() => setMobileOpen((value) => !value)}><span /><span /></button>
            </MainContent>
            <nav ref={mobileRef} id="mobile-navigation" hidden={!mobileOpen} className={`${styles.mobileNav} ${mobileOpen ? styles.mobileNavOpen : ""}`} aria-label="Мобильная навигация">
                <AppText className={styles.mobileCurrent} size="s">Открыта: <strong>{currentItem?.label ?? "Страница"}</strong></AppText>
                <div className={styles.mobilePrimary}>
                    <AppLink to="/services">Все услуги</AppLink>
                    {primaryNavigation.map((item) => <AppLink key={item.path} to={item.path}>{item.label}</AppLink>)}
                    <AppLink to="/blog">Блог</AppLink>
                </div>
                <NavigationCatalog mobile onNavigate={() => setMobileOpen(false)} />
                <AppLink className={styles.allServices} to={getEnquiryHref(location.pathname)} onClick={() => setMobileOpen(false)}>Обсудить задачу ↗</AppLink>
            </nav>
        </header>
    );
};

const Footer = () => {
    const location = useLocation();
    const currentPath = normalizePathname(location.pathname);
    const [year, setYear] = useState(() => {
        const prerendered = typeof document === "undefined" ? null : document.getElementById("copyright-year")?.getAttribute("dateTime");
        return prerendered && /^\d{4}$/.test(prerendered) ? Number(prerendered) : new Date().getUTCFullYear();
    });
    useEffect(() => {
        const updateYear = () => setYear(new Date().getUTCFullYear());
        updateYear();
        window.addEventListener("focus", updateYear);
        return () => window.removeEventListener("focus", updateYear);
    }, []);
    return (
        <footer className={styles.footer}>
            <MainContent className={styles.footerIntro}><Logo /><AppText size="s" tone="muted">ИИ, разработка и маркетинг для бизнеса.</AppText><AppLink className={styles.footerEmail} to={contactStatus.emailHref}>{contactStatus.email}</AppLink><AppLink to={contactStatus.telegramHref}>Telegram: {contactStatus.telegram} ↗</AppLink><AppLink to={getEnquiryHref(location.pathname)}>Обсудить задачу ↗</AppLink></MainContent>
            <MainContent className={styles.footerSitemap}>
                {navigationGroups.map((group) => <div key={group.label}><AppText className={styles.footerGroupTitle} size="xs" weight="bold" uppercase>{group.label}</AppText><div className={styles.footerGroupLinks}>{group.items.map((item) => <AppLink key={item.path} to={item.path} aria-current={currentPath === item.path ? "page" : undefined}>{item.label}</AppLink>)}</div></div>)}
            </MainContent>
            <MainContent className={styles.footerBottom}><AppText size="xs" tone="muted">© <time id="copyright-year" dateTime={String(year)}>{year}</time> SUDEO</AppText><AppLink to="/privacy">Обработка данных</AppLink></MainContent>
        </footer>
    );
};

export const MainLayout = ({ children }: { children: ReactNode }) => {
    const location = useLocation();
    return (
        <div className={styles.app} onClickCapture={(event) => {
            if (event.button !== 0 || !(event.target instanceof Element)) return;
            const link = event.target.closest("a[href]");
            if (!link || link.getAttribute("aria-disabled") === "true") return;
            trackContactClick(link.getAttribute("href")!, location.pathname);
        }}><a className={styles.skipLink} href="#main-content">Перейти к содержанию</a><Header />{children}<Footer /></div>
    );
};
