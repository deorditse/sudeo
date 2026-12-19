import { selectCasesPageModel } from "@pages/cases/model";
import { MainContent } from "@shared/layouts/MainContent";
import { AppGrid, AppText, Box, LinkCard, Section, SectionHeading } from "@shared/ui";
import { Page } from "@widgets/Page";
import { EditorialPreview } from "@widgets/EditorialPreview";
import { EnquiryForm } from "@widgets/EnquiryForm";
import { PageHero } from "@widgets/PageHero";
import styles from "../components/CasesCatalog.module.scss";

const CasesPage = () => {
    const { cases } = selectCasesPageModel();

    return (
        <Page>
            <PageHero
                eyebrow="Проекты"
                title="Решения для задач бизнеса"
                text="Сайт помогает объяснить предложение, CRM — вести обращения, а ИИ-агент — находить ответы в документах. Посмотрите, как могут быть устроены эти решения."
            />
            <Section>
                <MainContent>
                    {cases.map((item) => (
                        <LinkCard
                            className={styles.card}
                            key={item.title}
                            to="/cases/knowledge-agent-demo"
                            padding="spacious"
                        >
                            <AppGrid columns={1} tabletColumns={2} desktopColumns={2} align="end">
                                <Box>
                                    <AppText size="xs" weight="bold" uppercase>
                                        Пример решения
                                    </AppText>
                                    <AppText className={styles.title} as="h2" size="xl" weight="medium">
                                        {item.title}
                                    </AppText>
                                    <AppText className={styles.description} tone="muted">
                                        {item.task}
                                    </AppText>
                                    <AppText size="s">Услуга: {item.serviceTitle}</AppText>
                                    <AppText size="s" tone="muted">Результат: {item.result}</AppText>
                                </Box>
                                <span className={styles.arrow} aria-hidden="true">↗</span>
                            </AppGrid>
                        </LinkCard>
                    ))}
                </MainContent>
            </Section>
            <Section><MainContent>
                <SectionHeading eyebrow="Идеи для обсуждения" title="Примеры решений" text="Разбираем задачи, состав работ и пользовательские сценарии. Каждый пример можно адаптировать к процессам и ограничениям вашей компании." />
                <EditorialPreview kind="concepts" />
            </MainContent></Section>
            <Section tone="form"><MainContent><EnquiryForm /></MainContent></Section>
        </Page>
    );
};

export default CasesPage;
