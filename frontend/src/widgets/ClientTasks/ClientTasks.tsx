import { clientTasks } from "@shared/content/siteContent";
import { AppGrid, AppLink, AppPadding, AppText, Arrow, Box, HStack, VStack } from "@shared/ui";
import styles from "./ClientTasks.module.scss";

export const ClientTasks = () => (
    <Box as="ul" className={styles.list}>
        {clientTasks.map((task, index) => (
            <AppPadding as="li" py="24" className={styles.item} key={task.path}>
                <HStack as={AppLink} to={task.path} gap="16" align="start" className={styles.row}>
                    <AppText size="xs" tone="muted" className={styles.number}>0{index + 1}</AppText>
                    <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="12" className={styles.copy}>
                        <AppText as="h3" size="l" weight="medium">{task.title}</AppText>
                        <AppText size="s" tone="muted">{task.text}</AppText>
                    </AppGrid>
                    <Arrow />
                </HStack>
            </AppPadding>
        ))}
    </Box>
);
