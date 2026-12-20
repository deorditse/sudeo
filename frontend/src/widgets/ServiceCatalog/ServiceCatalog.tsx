import type { ElementType } from "react";
import { serviceGroups, type ServiceContent } from "@shared/content/siteContent";
import { AppGrid, AppLink, AppPadding, AppText, VStack } from "@shared/ui";
import styles from "./ServiceCatalog.module.scss";

export interface ServiceCardProps {
    service: ServiceContent;
    headingLevel?: Extract<ElementType, "h2" | "h3" | "h4">;
}

export const ServiceCard = ({ service, headingLevel = "h3" }: ServiceCardProps) => (
    <li><VStack gap="16"><AppText as={headingLevel}>{service.title}</AppText><AppText>{service.short}</AppText><AppLink to={`/services/${service.slug}`}>Подробнее: {service.title} ↗</AppLink></VStack></li>
);

export interface ServiceCatalogProps {
    services: readonly ServiceContent[];
    className?: string;
    headingLevel?: ServiceCardProps["headingLevel"];
}

export const ServiceCatalog = ({ services, className, headingLevel = "h3" }: ServiceCatalogProps) => (
    <AppGrid as="ul" className={[styles.catalog, className].filter(Boolean).join(" ")} columns={1} tabletColumns={2} desktopColumns={3} gap="32">
        {serviceGroups.map((group) => {
            const members = group.slugs.flatMap((slug) => services.filter((service) => service.slug === slug));
            if (!members.length) return null;
            return (
                <li className={styles.item} key={group.id}>
                    <AppPadding as="article" py="30" className={styles.group}>
                        <VStack gap="24" align="stretch">
                            <AppText size="xs" tone="muted">{group.number} / {group.title.toUpperCase()}</AppText>
                            <AppText as={headingLevel} size="xl" weight="medium">{group.title}</AppText>
                            <AppText className={styles.description}>{group.description}</AppText>
                            <VStack align="stretch">
                                {members.map((service) => <AppLink className={styles.link} key={service.slug} to={`/services/${service.slug}`}><span>{service.title}</span><span aria-hidden="true">↗</span></AppLink>)}
                            </VStack>
                        </VStack>
                    </AppPadding>
                </li>
            );
        })}
    </AppGrid>
);
