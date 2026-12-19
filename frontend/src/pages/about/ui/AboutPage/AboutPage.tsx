import { selectAboutPageModel } from "@pages/about/model";
import { demoCase, workStages } from "@shared/content/siteContent";
import { MainContent } from "@shared/layouts/MainContent";
import {
    AppGrid,
    AppLink,
    Badge,
    AppPadding,
    AppText,
    Card,
    Section,
    SectionHeading,
    VStack,
} from "@shared/ui";
import { Page } from "@widgets/Page";
import { EditorialPreview } from "@widgets/EditorialPreview";
import { EnquiryForm } from "@widgets/EnquiryForm";
import { PageHero } from "@widgets/PageHero";
import { WorkStages, type WorkStage } from "@widgets/WorkStages";
import * as cls from "./AboutPage.module.scss";

const stages = workStages.map(
    ([number, title, description]): WorkStage => [number, title, description],
);

const AboutPage = () => {
    const model = selectAboutPageModel();

    return (
        <Page>
            <PageHero
                eyebrow="О компании"
                title="Разработка и маркетинг в одном контуре"
                text="Объединяем разработку цифровых продуктов и продвижение. Помогаем выстроить путь от первого интереса клиента до обращения, продажи и дальнейшей работы."
            />
            <Section>
                <MainContent>
                    <AppGrid
                        columns={1}
                        tabletColumns={1}
                        desktopColumns={2}
                        gap="18"
                    >
                        {model.values.map(({ number, title, text }) => (
                            <Card
                                as="article"
                                className={cls.valueCard}
                                key={number}
                            >
                                <AppText as="span" size="xs" tone="muted" weight="bold">
                                    {number}
                                </AppText>
                                <AppText
                                    as="h2"
                                    className={cls.valueTitle}
                                    size="xl"
                                    weight="medium"
                                >
                                    {title}
                                </AppText>
                                <AppText tone="muted">{text}</AppText>
                            </Card>
                        ))}
                    </AppGrid>
                </MainContent>
            </Section>
            <Section id="founders"><MainContent>
                <SectionHeading eyebrow="Экспертиза" title="Как соединяем разработку и продвижение" text="Техническое решение и привлечение клиентов должны работать вместе. Поэтому связываем задачи продукта, процессы продаж и маркетинг в одном проекте." />
                <EditorialPreview kind="roles" />
            </MainContent></Section>
            <Section tone="dark">
                <MainContent>
                    <SectionHeading
                        eyebrow="Работа над проектом"
                        title="От задачи бизнеса до рабочего решения"
                        text="Разбираем задачу, проектируем пользовательский путь, реализуем продукт и связываем его с продвижением. На каждом этапе определяем ответственного и понятный результат."
                    />
                    <AppGrid
                        as="ul"
                        columns={1}
                        tabletColumns={2}
                        desktopColumns={2}
                        className={cls.roleGrid}
                        style={{ margin: 0, padding: 0 }}
                    >
                        {model.roles.map((role) => (
                            <AppPadding as="li" className={cls.role} p="28" key={role}>
                                <AppText tone="inverse">{role}</AppText>
                            </AppPadding>
                        ))}
                    </AppGrid>
                </MainContent>
            </Section>
            <Section>
                <MainContent>
                    <SectionHeading
                        eyebrow="Процесс"
                        title="От обращения до сопровождения"
                    />
                    <WorkStages stages={stages} />
                </MainContent>
            </Section>
            <Section id="projects" tone="dark"><MainContent>
                <SectionHeading eyebrow="Проекты" title="Как мы разбираем задачи" text="Разбираем решение на конкретном сценарии: какие данные нужны, как проходит работа и что получает пользователь." />
                <VStack gap="24" align="start">
                    <Badge tone="accent">Пример решения</Badge>
                    <AppText as="h3" size="xl" weight="medium">{demoCase.title}</AppText>
                    <AppText tone="muted">{demoCase.task}</AppText>
                    <AppLink variant="action" to="/cases/knowledge-agent-demo">Посмотреть сценарий ↗</AppLink>
                    <AppLink to="/cases" variant="action">Все проекты ↗</AppLink>
                </VStack>
            </MainContent></Section>
            <Section tone="form"><MainContent><EnquiryForm /></MainContent></Section>
        </Page>
    );
};

export default AboutPage;
