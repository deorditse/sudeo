import { MainContent } from "@shared/layouts/MainContent";
import { AppGrid, AppLink, AppPadding, AppText, Section, SectionHeading, VStack } from "@shared/ui";

type ChannelChoice = { title: string; task: string; plan: string; limits: string; links: readonly (readonly [string, string])[] };

const choices: readonly ChannelChoice[] = [
    {
        title: "Сформированный спрос",
        task: "Клиент уже ищет решение. Проверяем, совпадают ли запрос, предложение и посадочная страница.",
        plan: "Контекстная реклама помогает проверять обращения по выбранному спросу. До запуска нужны рабочая форма, учёт обращений, бюджет и критерии остановки теста.",
        limits: "Объём спроса, конкуренция и качество страницы ограничивают результат. Клики не равны продажам.",
        links: [["Контекстная реклама", "contextual-advertising"], ["Сайт и посадочная страница", "web-development"]],
    },
    {
        title: "Новый продукт",
        task: "Аудитории нужно объяснить продукт, а не только показать объявление. Проверяем сегменты, сообщения и материалы.",
        plan: "Таргетированная реклама проверяет предложение на выбранной аудитории, SMM поддерживает объяснение и доверие. Сначала согласуем контент и права на него.",
        limits: "Не обещаем спрос до теста. Рекламный бюджет и производство контента оцениваются отдельно; регулярность публикаций сама по себе не доказывает результат.",
        links: [["Таргетированная реклама", "targeted-advertising"], ["SMM и контент", "smm"]],
    },
    {
        title: "Долгосрочный поиск",
        task: "Нужно развивать присутствие по устойчивым запросам и отвечать на вопросы аудитории собственным сайтом.",
        plan: "SEO объединяет техническую основу, структуру и полезные страницы. При необходимости контекстный тест помогает проверить спрос, на этапе развития органического направления.",
        limits: "Важны доступы, ресурсы на контент и готовность исправлять сайт. Не гарантируем позиции или фиксированный срок получения трафика.",
        links: [["SEO-продвижение", "seo"], ["Развитие сайта", "web-development"]],
    },
    {
        title: "От интереса до продажи",
        task: "Обращения приходят, но неясно, какие из них подходят бизнесу и что происходит после формы.",
        plan: "Связываем источник, сайт, CRM и согласованную аналитику. Оцениваем качество обращений и дальнейшие этапы, а не только стоимость клика.",
        limits: "Нужны ответственный за обработку, правила учёта и допустимая схема данных. Провайдера аналитики и цели согласуем отдельно; наличие блока не означает подключённую систему.",
        links: [["Разработка и внедрение CRM", "crm"], ["Путь пользователя на сайте", "web-development"]],
    },
] as const;

export const MarketingChoices = () => (
    <Section id="channel-choice"><MainContent>
        <SectionHeading eyebrow="Выбор решения" title="Как выбрать канал и сочетание работ" text="Начинаем с задачи, спроса, готовности сайта и данных. Услуги можно заказывать отдельно; сочетание ниже — пример логики, а не обязательный пакет." />
        <AppGrid columns={1} tabletColumns={1} desktopColumns={2} gap="40">
            {choices.map((choice) => <AppPadding as="article" py="24" key={choice.title}>
                <VStack gap="24" align="stretch">
                    <AppText as="h3" size="l" weight="medium">{choice.title}</AppText>
                    <AppText>{choice.task}</AppText>
                    <AppText size="s">{choice.plan}</AppText>
                    <AppText size="s" tone="muted"><strong>Условия и ограничения:</strong> {choice.limits}</AppText>
                    <VStack gap="12" align="start">{choice.links.map(([label, slug]) => <AppLink variant="action" to={`/services/${slug}`} key={slug}>{label} ↗</AppLink>)}</VStack>
                </VStack>
            </AppPadding>)}
        </AppGrid>
    </MainContent></Section>
);