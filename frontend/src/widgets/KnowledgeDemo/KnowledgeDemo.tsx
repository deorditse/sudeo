import { knowledgeDemo } from "@shared/content/knowledgeDemo";
import { AppGrid, AppPadding, AppText, VStack } from "@shared/ui";
import styles from "./KnowledgeDemo.module.scss";

export const KnowledgeDemo = () => (
    <AppPadding as="figure" id="demo-scenario" className={styles.sample} p="24">
        <AppText as="figcaption" size="s" weight="semibold">Пример ответа по базе знаний</AppText>
        <VStack gap="24" align="stretch">
            <AppGrid columns={1} tabletColumns={1} desktopColumns={3} gap="28">
                <VStack gap="16" align="stretch"><AppText size="xs" weight="bold" uppercase>01 / Вопрос</AppText><AppText as="h3" size="l" weight="medium">{knowledgeDemo.examples[0].question}</AppText></VStack>
                <VStack gap="16" align="stretch"><AppText size="xs" weight="bold" uppercase>02 / Разрешённый источник</AppText><AppText size="s">{knowledgeDemo.source.title}</AppText><AppText as="blockquote" size="s">{knowledgeDemo.source.text}</AppText></VStack>
                <VStack gap="16" align="stretch"><AppText size="xs" weight="bold" uppercase>03 / Ожидаемый ответ</AppText><AppText size="s">{knowledgeDemo.examples[0].answer}</AppText><AppText size="xs" tone="muted">Источник: {knowledgeDemo.source.title}.</AppText></VStack>
            </AppGrid>
            <AppText size="s"><strong>Когда нужен специалист:</strong> {knowledgeDemo.examples[1].question} — {knowledgeDemo.examples[1].answer}</AppText>
        </VStack>
    </AppPadding>
);