import { temporaryConcepts, temporaryRoles } from "@shared/content/temporaryContent";
import { AppGrid, AppImage, AppLink, AppText, Badge, Card, VStack } from "@shared/ui";

export const EditorialPreview = ({ kind }: { kind: "roles" | "concepts" }) => (
    <AppGrid as="ul" style={{ margin: 0, padding: 0, listStyle: "none" }} columns={1} tabletColumns={1} desktopColumns={2} gap="28">
        {kind === "roles" ? temporaryRoles.map((item) => (
            <Card as="li" key={item.id}>
                <VStack gap="24" align="stretch">
                    <AppImage src={`/illustrations/${item.id}.webp`} width={1200} height={800} loading="lazy" alt={item.alt} />
                    <Badge>Направление работы</Badge>
                    <AppText as="h3" size="l" weight="medium">{item.title}</AppText>
                    <AppText tone="muted">{item.description}</AppText>
                    <AppText size="s">{item.focus}</AppText>
                </VStack>
            </Card>
        )) : temporaryConcepts.map((item) => (
            <Card as="li" key={item.id}>
                <VStack gap="24" align="stretch">
                    <AppImage src={`/illustrations/${item.id}.webp`} width={1200} height={800} loading="lazy" alt={item.alt} />
                    <Badge>Пример решения</Badge>
                    <AppText as="h3" size="l" weight="medium">{item.title}</AppText>
                    <AppText tone="muted">{item.description}</AppText>
                    <AppText size="s">{item.plan}</AppText>
                    <AppText size="s" tone="muted">{item.result}</AppText>
                    <AppLink variant="action" to={`/services/${item.service}`}>Об услуге ↗</AppLink>
                </VStack>
            </Card>
        ))}
    </AppGrid>
);
