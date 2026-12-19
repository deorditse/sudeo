import { selectHomePageModel } from "@pages/home/model";
import { MainContent } from "@shared/layouts/MainContent";
import { AppButton, AppGrid, AppImage, AppLink, AppPadding, AppText, Arrow, Badge, Box, Eyebrow, HStack, Section, SectionHeading, VStack } from "@shared/ui";
import { ClientTasks } from "@widgets/ClientTasks";
import { EnquiryForm } from "@widgets/EnquiryForm";
import { Faq } from "@widgets/Faq";
import { Page } from "@widgets/Page";
import { ServiceCatalog } from "@widgets/ServiceCatalog";
import * as cls from "./HomePage.module.scss";

const HomePage = () => {
    const model = selectHomePageModel();
    return (
        <Page>
            <AppPadding as="section" className={cls.hero} pt="140" pb="64" tabletPt="145" desktopPt="145">
                <MainContent>
                    <AppGrid columns={1} tabletColumns={1} desktopColumns={2} template="serviceHero" gap="64" align="start">
                        <VStack gap="24" align="stretch">
                            <Eyebrow tone="inverse">ИИ · Разработка · Маркетинг</Eyebrow>
                            <h1>Разрабатываем сайты, приложения и ИИ-агентов.<br /><span>Помогаем привлекать клиентов.</span></h1>
                            <AppText className={cls.heroText}>Создаём и внедряем CRM, автоматизируем продажи, маркетинг и аналитику. Продвигаем компании через рекламу, SEO и соцсети. Подбираем решение под задачи вашего бизнеса.</AppText>
                            <HStack gap="16" wrap>
                                <AppButton to="/#contact" addonRight={<Arrow />}>Обсудить задачу</AppButton>
                                <AppLink to="/#projects" variant="action">Смотреть проекты ↓</AppLink>
                            </HStack>
                            <AppText size="s" className={cls.heroCaption}>Можно начать с одной услуги или объединить несколько направлений.</AppText>
                        </VStack>
                        <AppPadding as="aside" p="28" className={cls.heroVisual} aria-label="Как направления связаны с задачами бизнеса">
                            <VStack gap="24" align="stretch">
                                <AppImage src="/illustrations/product-system.webp" width={1200} height={800} loading="eager" fetchPriority="high" alt="Сайт, приложение и связанные бизнес-процессы" />
                                <AppText as="h2" size="l" weight="medium">Одна задача.<br />Нужный состав работ.</AppText>
                                <HStack justify="between" gap="12" className={cls.heroMapLine}><span>Продукт</span><small>САЙТЫ / APP / CRM</small></HStack>
                                <HStack justify="between" gap="12" className={cls.heroMapLine}><span>Процессы</span><small>ИИ / АВТОМАТИЗАЦИЯ</small></HStack>
                                <HStack justify="between" gap="12" className={cls.heroMapLine}><span>Продвижение</span><small>РЕКЛАМА / SEO / SMM</small></HStack>
                                <AppText size="s" className={cls.heroCaption}>Сначала разбираемся в задаче. Затем определяем подходящий объём решения.</AppText>
                            </VStack>
                        </AppPadding>
                    </AppGrid>
                </MainContent>
            </AppPadding>
            <Section id="tasks"><MainContent>
                <SectionHeading eyebrow="Задачи" title="Что вы хотите изменить в бизнесе?" text="Выберите задачу — покажем, чем можем помочь." />
                <ClientTasks />
                <AppPadding pt="28"><AppLink to="/#contact" variant="action">Не знаете, с чего начать? Обсудим вашу задачу ↗</AppLink></AppPadding>
            </MainContent></Section>
            <Section id="catalog" className={cls.catalogSurface}><MainContent>
                <SectionHeading eyebrow="Услуги" title="Три направления для задач вашего бизнеса" text="Можно начать с отдельной услуги или объединить несколько направлений." />
                <ServiceCatalog services={model.services} />
            </MainContent></Section>
            <Section id="projects" tone="dark"><MainContent>
                <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="64" align="center">
                    <VStack gap="24" align="start">
                        <Badge tone="accent">Пример решения</Badge>
                        <AppText as="h2" size="xl" weight="medium">ИИ-агент по базе знаний</AppText>
                        <AppText tone="muted">Показываем, как работает решение: поиск ответа в разрешённых источниках, цитирование и передача вопроса человеку.</AppText>
                        <AppButton variant="secondary" to="/cases/knowledge-agent-demo" addonRight={<Arrow />}>Посмотреть сценарий</AppButton>
                        <AppLink to="/cases" variant="action">Все проекты ↗</AppLink>
                        <AppText size="s" tone="muted">Такой сценарий помогает работать с регламентами, отвечать на повторяющиеся вопросы и направлять сложные запросы специалисту.</AppText>
                    </VStack>
                    <AppPadding p="28" className={cls.demoVisual}>
                        <VStack gap="24" align="stretch">
                            <AppText size="xs" tone="muted">ПРИМЕР ПОЛЬЗОВАТЕЛЬСКОГО ПУТИ</AppText>
                            <AppText as="h3" size="l" weight="medium">Вопрос → источник → проверяемый ответ</AppText>
                            <AppText>01 / Пользователь задаёт вопрос</AppText>
                            <AppText>02 / Агент находит разрешённый источник</AppText>
                            <AppText>03 / Отвечает с цитатой или передаёт человеку</AppText>
                            <AppText size="xs" tone="muted">Источники и участие человека — часть сценария ответа.</AppText>
                        </VStack>
                    </AppPadding>
                </AppGrid>
            </MainContent></Section>
            <Section id="process"><MainContent>
                <SectionHeading eyebrow="Процесс" title="От вашей задачи до запуска" text="До начала работ определяем объём, этапы и критерии результата." />
                <AppGrid as="ol" columns={1} tabletColumns={2} desktopColumns={4} gap="28" style={{ margin: 0, padding: 0 }}>
                    {model.stages.map(([number, title, description]) => <AppPadding as="li" py="24" key={number}>
                        <VStack gap="24" align="stretch"><AppText size="xs" tone="muted">{number}</AppText><AppText as="h3" size="l" weight="medium">{title}</AppText><AppText size="s" tone="muted">{description}</AppText></VStack>
                    </AppPadding>)}
                </AppGrid>
                <AppPadding pt="28"><AppLink to="/#contact" variant="action">Обсудить вашу задачу ↗</AppLink></AppPadding>
            </MainContent></Section>
            <Section id="faq"><MainContent width="narrow"><SectionHeading eyebrow="FAQ" title="Что важно знать перед началом" /><Faq items={model.faq} /></MainContent></Section>
            <Section tone="form"><MainContent><EnquiryForm /></MainContent></Section>
        </Page>
    );
};
export default HomePage;
