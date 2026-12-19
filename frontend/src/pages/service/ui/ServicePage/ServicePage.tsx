import { useEffect } from "react";
import { Navigate, useParams } from "react-router-dom";
import { selectServiceBySlug, selectRelatedServices } from "@pages/service/model";
import { MainContent } from "@shared/layouts/MainContent";
import { emitSafeEvent } from "@shared/lib/analytics";
import {
    AppButton,
    AppLink,
    AppGrid,
    AppPadding,
    AppText,
    Arrow,
    Badge,
    Box,
    Breadcrumbs,
    BulletPanel,
    Section,
    SectionHeading,
    VStack,
} from "@shared/ui";
import { DetailHero } from "@widgets/DetailHero";
import { EnquiryForm } from "@widgets/EnquiryForm";
import { Faq } from "@widgets/Faq";
import { MarketingChoices } from "@widgets/MarketingChoices";
import { Page } from "@widgets/Page";
import * as cls from "./ServicePage.module.scss";

const ServicePage = () => {
    const { slug } = useParams();
    const service = selectServiceBySlug(slug);

    useEffect(() => {
        if (service) {
            emitSafeEvent("service_view", { service: service.slug });
        }
    }, [service]);

    if (!service) {
        return <Navigate to="/404" replace />;
    }

    const relatedCaseTitle = service.slug === "ai-agents"
        ? "Как агент отвечает по базе знаний"
        : "Как решения работают на практике";
    const relatedCasePath = service.slug === "ai-agents"
        ? "/cases/knowledge-agent-demo"
        : "/cases";

    return (
        <Page>
            <DetailHero
                accent={service.accent}
                before={<Breadcrumbs items={[["Услуги", "/services"], [service.title]]} />}
                eyebrow={`Направление ${service.number}`}
                title={service.headline ?? service.title}
                description={service.short}
                actions={(
                    <AppButton to={`/contacts?service=${encodeURIComponent(service.slug)}#contact`} addonRight={<Arrow />}>
                        Обсудить задачу
                    </AppButton>
                )}
                visual={(
                    <AppPadding p="28" className={cls.serviceGlyph} aria-hidden="true">
                        <VStack gap="24" align="stretch">
                            <AppText size="l" weight="medium">{service.slug === "crm" ? "Сначала процесс. Затем система." : "От задачи к решению."}</AppText>
                            {(service.slug === "crm" ? ["Как приходят обращения?", "Как ведутся продажи?", "Что нужно связать?"] : ["Контекст и ограничения", "Рабочие сценарии", "Проверяемый результат"]).map((item) => <AppText size="s" key={item}>{item}</AppText>)}
                            <AppText size="s">Состав работ определяем после понимания задачи.</AppText>
                        </VStack>
                    </AppPadding>
                )}
            />

            <Section id="situations">
                <MainContent>
                    <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="90" align="start">
                        <SectionHeading
                            eyebrow="Задача"
                            title="Когда это направление подходит"
                            text={service.problem}
                        />
                        <BulletPanel
                            title="Подходящие сценарии"
                            items={service.scenarios}
                        />
                    </AppGrid>
                </MainContent>
            </Section>

            {service.businessScenarios && <Section id="business-scenarios"><MainContent>
                <SectionHeading eyebrow="Сценарии ИИ" title="Продажи, маркетинг и аналитика" text="Для каждого сценария фиксируем исходную задачу, данные, результат и границы автоматизации." />
                <AppGrid columns={1} tabletColumns={1} desktopColumns={3} gap="28">
                    {service.businessScenarios.map((scenario) => <AppPadding as="article" p="24" className={cls.scenarioCard} key={scenario.title}>
                        <VStack gap="16" align="stretch">
                            <AppText as="h3" size="l" weight="medium">{scenario.title}</AppText>
                            <AppText size="s"><strong>Задача:</strong> {scenario.task}</AppText>
                            <AppText size="s"><strong>Действие агента:</strong> {scenario.action}</AppText>
                            <AppText size="s"><strong>Результат:</strong> {scenario.result}</AppText>
                            <AppText size="s"><strong>Необходимые данные:</strong> {scenario.data}</AppText>
                            <AppText size="s"><strong>Участие человека:</strong> {scenario.human}</AppText>
                        </VStack>
                    </AppPadding>)}
                </AppGrid>
            </MainContent></Section>}

            {service.approaches && <Section id="approaches" className={cls.comparisonSurface}><MainContent>
                <SectionHeading eyebrow="Подход" title="Готовая система или своя разработка?" text="Оба подхода рабочие. Выбор зависит от процессов, ограничений и объёма доработок." />
                <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="24">
                    {service.approaches.map((approach, index) => <AppPadding as="article" p="28" className={cls.comparisonCard} key={approach.title}>
                        <VStack gap="24" align="stretch">
                            <AppText size="xs">ПОДХОД 0{index + 1}</AppText>
                            <AppText as="h3" size="xl" weight="medium">{approach.title}</AppText>
                            <AppText tone="muted">{approach.when}</AppText>
                            <VStack as="ul" gap="12" align="stretch">{approach.items.map((item) => <AppText as="li" key={item}>↗ {item}</AppText>)}</VStack>
                            <AppText size="s" tone="muted">Результат: {approach.result}</AppText>
                        </VStack>
                    </AppPadding>)}
                </AppGrid>
                <AppPadding pt="28"><AppLink to={`/contacts?service=${service.slug}#contact`} variant="action">Помогите выбрать подход ↗</AppLink></AppPadding>
            </MainContent></Section>}

            {service.slug === "digital-marketing" && <MarketingChoices />}

            <Section id="stages" tone="dark">
                <MainContent>
                    <SectionHeading eyebrow="Состав" title="Что входит в работу" />
                    <AppGrid
                        as="ol"
                        columns={1}
                        tabletColumns={1}
                        desktopColumns={3}
                        gap="0"
                        className={cls.stepsGrid}
                        style={{ margin: 0, padding: 0 }}
                    >
                        {service.scope.map((item, index) => (
                            <Box as="li" className={cls.stepItem} key={item}>
                                <span>0{index + 1}</span>
                                <AppText as="h3" size="l" weight="semibold">{item}</AppText>
                            </Box>
                        ))}
                    </AppGrid>
                </MainContent>
            </Section>

            <Section>
                <MainContent>
                    <SectionHeading
                        eyebrow="Результат"
                        title="Что передаём и что потребуется для старта"
                    />
                    <AppPadding pt="40">
                        <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="90" align="start">
                            <BulletPanel title="Что передаём" items={service.deliverables} />
                            <BulletPanel
                                title="Что потребуется от клиента"
                                items={service.inputs}
                            />
                        </AppGrid>
                    </AppPadding>
                </MainContent>
            </Section>

            {service.aiControls && (
                <Section tone="accent">
                    <MainContent>
                        <SectionHeading
                            eyebrow="Контроль ИИ"
                            title="Автоматизация с ограничениями по умолчанию"
                        />
                        <AppGrid
                            as="ol"
                            columns={1}
                            tabletColumns={2}
                            desktopColumns={4}
                            gap="20"
                            className={cls.controlsGrid}
                            style={{ margin: 0, padding: 0 }}
                        >
                            {service.aiControls.map((item, index) => (
                                <Box as="li" className={cls.controlItem} key={item}>
                                    <span>{index + 1}</span>
                                    <AppText>{item}</AppText>
                                </Box>
                            ))}
                        </AppGrid>
                    </MainContent>
                </Section>
            )}

            <Section id="estimate">
                <MainContent>
                    <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="90" align="start">
                        <SectionHeading
                            eyebrow="Оценка"
                            title="Что влияет на сроки и стоимость"
                            text="Конкретные значения появляются только после согласования объёма и рисков."
                        />
                        <BulletPanel title="Факторы оценки" items={service.factors} />
                    </AppGrid>
                </MainContent>
            </Section>

            <Section tone="feature">
                <MainContent>
                    <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="40" align="end">
                        <VStack gap="24" align="start">
                            <Badge tone="accent">Связанный материал</Badge>
                            <AppText className={cls.relatedCaseTitle} as="h2" size="xl" weight="medium">
                                {relatedCaseTitle}
                            </AppText>
                        </VStack>
                        <Box className={cls.relatedCaseAction}>
                            <AppButton
                                variant="secondary"
                                to={relatedCasePath}
                                addonRight={<Arrow />}
                            >
                                Подробнее
                            </AppButton>
                        </Box>
                    </AppGrid>
                </MainContent>
            </Section>

            <Section id={service.slug === "digital-marketing" ? "channels" : "related-services"}><MainContent>
                <SectionHeading eyebrow="Связанные услуги" title={service.slug === "digital-marketing" ? "Четыре канала под задачи привлечения" : "Можно дополнить решение"} text="Подбираем сочетание по задаче клиента. Каждая услуга доступна отдельно; сайт, CRM и аналитика связывают обращения с дальнейшей работой." />
                <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="28">
                    {selectRelatedServices(service.slug).map((related) => <AppPadding as="article" py="24" className={cls.scenarioCard} key={related.slug}>
                        <VStack gap="16" align="start"><AppText as="h3" size="l" weight="medium">{related.title}</AppText><AppText size="s" tone="muted">{related.short}</AppText><AppLink variant="action" to={`/services/${related.slug}`}>Подробнее об услуге ↗</AppLink></VStack>
                    </AppPadding>)}
                </AppGrid>
            </MainContent></Section>

            <Section id="faq">
                <MainContent width="narrow">
                    <SectionHeading
                        eyebrow="FAQ"
                        title={`Частые вопросы: ${service.title.toLowerCase()}`}
                    />
                    <Faq items={service.faq} />
                </MainContent>
            </Section>

            <Section tone="form">
                <MainContent>
                    <EnquiryForm initialService={service.slug} />
                </MainContent>
            </Section>
        </Page>
    );
};

export default ServicePage;
