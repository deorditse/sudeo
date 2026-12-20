import { useEffect, type HTMLAttributes, type ReactNode } from "react";
import { useLocation } from "react-router-dom";
import { classNames } from "@shared/lib/classNames";
import styles from "./Page.module.scss";

export interface PageProps extends HTMLAttributes<HTMLElement> {
    children: ReactNode;
    padded?: boolean;
}

export const Page = ({ children, className, padded = false, ...props }: PageProps) => {
    const location = useLocation();
    useEffect(() => {
        const frame = requestAnimationFrame(() => {
            if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView({ block: "start" });
            else window.scrollTo(0, 0);
        });
        return () => cancelAnimationFrame(frame);
    }, [location.pathname, location.hash, location.key]);
    return (
        <main id="main-content" className={classNames(styles.page, padded && styles.padded, className)} {...props}>
            {children}
        </main>
    );
};
