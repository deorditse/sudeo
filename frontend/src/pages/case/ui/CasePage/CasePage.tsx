import { selectCasePageModel } from "@pages/case/model";
import { MainContent } from "@shared/layouts/MainContent";
import {
    AppGrid,
    AppImage,
    AppButton,
    AppLink,
    AppPadding,
    AppText,
    Badge,
    Breadcrumbs,
    Card,
    Eyebrow,
    Prose,
    Section,
    SectionHeading,
    VStack,
} from "@shared/ui";
import { DetailHero } from "@widgets/DetailHero";
import { KnowledgeDemo } from "@widgets/KnowledgeDemo";
import { Page } from "@widgets/Page";
import * as cls from "./CasePage.module.scss";

const CasePage = () => {
    const model = selectCasePageModel();

    return (
        <Page>
            <DetailHero
                before={<Breadcrumbs items={[["Проекты", "/cases"], [model.title]]} />}
                eyebrow={<Badge tone="accent">{model.type}</Badge>}
                title={model.title}
                description={model.task}
            />
            <Section>
                <MainContent>
                    <AppPadding pb="70" tabletPb="100" desktopPb="100">
                        <AppGrid columns={1} tabletColumns={1} desktopColumns={3} className={cls.facts}>
                            <Card className={cls.fact} padding="compact">
                                <VStack gap="12">
                                    <AppText size="xs" tone="muted" weight="bold" uppercase>Тип</AppText>
                                    <strong>ИИ-агент</strong>
                                </VStack>
                            </Card>
                            <Card className={cls.fact} padding="compact">
                                <VStack gap="12">
                                    <AppText size="xs" tone="muted" weight="bold" uppercase>Роль</AppText>
                                    <strong>Сценарий и логика решения</strong>
                                </VStack>
                            </Card>
                            <Card className={cls.fact} padding="compact">
                                <VStack gap="12">
                                    <AppText size="xs" tone="muted" weight="bold" uppercase>Результат</AppText>
                                    <strong>Ответ с указанием источника</strong>
                                </VStack>
                            </Card>
                        </AppGrid>
                    </AppPadding>
                    <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="64">
                        <Prose as="section">
                            <h2>Исходные ограничения</h2>
                            <ul>{model.constraints.map((item) => <li key={item}>{item}</li>)}</ul>
                        </Prose>
                        <Prose as="section" className={cls.role}>
                            <h2>Наша роль</h2>
                            <p>{model.role}</p>
                            <h2>Состав решения</h2>
                            <ul>{model.works.map((item) => <li key={item}>{item}</li>)}</ul>
                        </Prose>
                    </AppGrid>
                    <AppPadding pt="70" tabletPt="100" desktopPt="100">
                        <Card as="section" className={cls.result} tone="dark" padding="spacious">
                            <Eyebrow tone="inverse">Результат сценария</Eyebrow>
                            <AppText as="h2" size="xl" weight="medium">{model.result}</AppText>
                            <AppText>{model.period}</AppText>
                        </Card>
                    </AppPadding>
                </MainContent>
            </Section>
            <Section id="materials"><MainContent>
                <SectionHeading eyebrow="Материалы" title="Как проверяем ответ по источнику" text="На примере короткого регламента показываем связь между вопросом, документом и ответом. Агент опирается на источник и не дополняет его догадками." />
                <KnowledgeDemo />
                <AppPadding pt="28"><VStack gap="16" align="stretch">
                    <AppText size="s" tone="muted">Документы, правила доступа и проверка ответа соединяются в одном сценарии работы.</AppText>
                    <AppLink to="/illustrations/engineering-role.webp" download>Скачать схему решения (WebP) ↗</AppLink>
                    <AppImage className={cls.materialImage} src="/illustrations/engineering-role.webp" alt="Схема ИИ-агента: данные, интеграции, проверка и подготовка ответа" width={1200} height={800} loading="lazy" decoding="async" />
                </VStack></AppPadding>
                <AppPadding pt="28"><AppLink to="/demo/knowledge-agent-guide.txt" download>Скачать описание сценария ↗</AppLink></AppPadding>
            </MainContent></Section>
            <Section tone="dark"><MainContent>
                <VStack gap="24" align="start">
                    <AppText as="h2" size="xl" weight="medium">Есть похожая задача?</AppText>
                    <AppText tone="muted">Обсудим разрешённые источники, границы автоматизации и критерии пилота для вашего процесса.</AppText>
                    <AppLink variant="action" to={`/services/${model.serviceSlug}`}>{model.serviceTitle} ↗</AppLink>
                    <AppButton to={`/contacts?service=${model.serviceSlug}#contact`}>Обсудить похожую задачу ↗</AppButton>
                </VStack>
            </MainContent></Section>
        </Page>
    );
};

export default CasePage;
