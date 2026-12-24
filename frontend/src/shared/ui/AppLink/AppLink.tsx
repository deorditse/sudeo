import type { AnchorHTMLAttributes, ReactNode } from "react";
import { Link } from "react-router-dom";
import { classNames } from "@shared/lib/classNames";
import { getExternalLinkProps } from "@shared/lib/linkNavigation";
import styles from "./AppLink.module.scss";

export interface AppLinkProps extends Omit<AnchorHTMLAttributes<HTMLAnchorElement>, "href"> {
    to: string;
    children: ReactNode;
    variant?: "default" | "muted" | "accent" | "action";
}

export const AppLink = ({ to, children, className, variant = "default", ...props }: AppLinkProps) => {
    const classes = classNames(styles.link, styles[variant], className);
    const external = getExternalLinkProps(to, props.rel);
    if (external.target) return <a {...props} className={classes} href={to} {...external}>{children}</a>;
    return <Link {...props} className={classes} to={to}>{children}</Link>;
};
