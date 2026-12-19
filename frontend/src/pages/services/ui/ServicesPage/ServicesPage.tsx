import { selectServicesPageModel } from "@pages/services/model";
import { MainContent } from "@shared/layouts/MainContent";
import { AppGrid, AppLink, AppPadding, AppText, Badge, Section, SectionHeading, VStack } from "@shared/ui";
import { EnquiryForm } from "@widgets/EnquiryForm";
import { Page } from "@widgets/Page";
import { PageHero } from "@widgets/PageHero";
import { ServiceCatalog } from "@widgets/ServiceCatalog";

const ServicesPage = () => {
    const model = selectServicesPageModel();

    return (
        <Page>
            <PageHero
                eyebrow="Услуги"
                title="От первого исследования до работающего продукта"
                text="Подключаем нужные компетенции, фиксируем результат каждого этапа и не прячем внешние расходы внутри общей оценки."
            />
            <Section>
                <MainContent>
                    <SectionHeading
                        eyebrow="Каталог"
                        title="Направления работы"
                    />
                    <ServiceCatalog services={model.services} headingLevel="h3" />
                </MainContent>
            </Section>
            <Section id="solutions"><MainContent>
                <SectionHeading eyebrow="Комплексные задачи" title="Когда направления работают вместе" text="Подключаем только то, что нужно вашей задаче. Каждая услуга доступна и отдельно." />
                <AppGrid columns={1} tabletColumns={1} desktopColumns={3} gap="28">
                    {[
                        { title: "Сайт и привлечение клиентов", text: "Сначала понятное предложение и путь к обращению, затем подходящие маркетинговые каналы.", path: "/services/web-development" },
                        { title: "Продажи и автоматизация", text: "Связать обращения, этапы CRM и согласованные действия ИИ-агента с участием человека.", path: "/services/crm" },
                        { title: "Мобильный продукт и процессы", text: "Приложение для клиентов или сотрудников, связанное с согласованными данными и системами.", path: "/services/mobile-apps" },
                    ].map((item) => <AppPadding as="article" py="24" key={item.path}><VStack gap="16" align="start"><AppText as="h3" size="l" weight="medium">{item.title}</AppText><AppText size="s" tone="muted">{item.text}</AppText><AppLink variant="action" to={item.path}>Начать с услуги ↗</AppLink></VStack></AppPadding>)}
                </AppGrid>
            </MainContent></Section>
            <Section tone="dark"><MainContent><VStack gap="24" align="start"><Badge tone="accent">Пример решения</Badge><AppText as="h2" size="xl" weight="medium">ИИ-агент по базе знаний</AppText><AppText tone="muted">Агент находит сведения в документах, указывает источник и передаёт нестандартный вопрос специалисту. Разберите сценарий от вопроса до ответа.</AppText><AppLink variant="action" to="/cases/knowledge-agent-demo">Посмотреть сценарий ↗</AppLink></VStack></MainContent></Section>
            <Section tone="form">
                <MainContent>
                    <EnquiryForm />
                </MainContent>
            </Section>
        </Page>
    );
};

export default ServicesPage;
