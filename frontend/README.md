# Sudeo

Маркетинговый сайт компании по разработке ИИ-агентов, сайтов, мобильных приложений и digital-маркетингу. Проект работает на React 19, TypeScript и Vite, предварительно генерирует HTML публичных маршрутов и разворачивается через GitHub Pages.

## Правила работы

Перед изменениями прочитайте:

- `rules.md`
- `AGENTS.md`
- активный change в `openspec/changes/`
- решения в `docs/adr/`

Материальные изменения проходят отдельные OpenSpec-гейты planning, apply и archive.

## Локальный запуск

Этот README описывает `frontend/`; соседний `../backend/` пока содержит только `.gitkeep`, без серверной реализации. Единственный Git root — родительский `develop/`; `.github/` находится там же. Правила, OpenSpec и подробная документация находятся внутри `frontend/`. Все пути `src/`, `public/`, `scripts/`, `design/`, `openspec/` и `docs/` ниже указаны относительно этого каталога; архитектурные решения находятся в `docs/adr/` и сохраняются при пересборке.

```bash
# Если терминал открыт в develop/, сначала: cd frontend
npm ci
npm run dev
```

Vite выводит адрес локального сервера. Публичный endpoint формы по умолчанию не настроен, поэтому сайт честно показывает, что онлайн-доставка обращения недоступна.

## Проверка и сборка

Команды выполняются из `frontend/`:

```bash
npm run check:dependencies
npm test
npm run lint
npm run check:architecture
npm run check:motion
npm run build
npm run report:delivery
npm run check:site
npm run preview
```

`npm run build` выполняет:

1. очистку предыдущих генерируемых файлов в `docs/` с сохранением исходных решений `docs/adr/`;
2. TypeScript-проверку;
3. проверку FSD-границ, page slices, lazy exports, UI-примитивов и route catalog;
4. проверку compositor-safe motion и reduced-motion ownership;
5. клиентскую Vite-сборку;
6. SSR-сборку;
7. предварительный рендер всех маршрутов в `docs/<route>/index.html`;
8. генерацию `sitemap.xml` и `robots.txt`;
9. проверку маршрутов, H1, canonical, CNAME, delivery/Lighthouse budgets и cleanup-guaranteed negative fixtures.

Сборка дополнительно проверяет delivery-бюджеты: суммарный gzip-размер application entry и всех его рекурсивных eager imports не более 95 KiB и не более восьми pre-paint stylesheet requests на маршрут. `npm run report:delivery` печатает manifest-backed ownership report с raw/gzip/Brotli-размерами application entry, eager graph, route chunks и stylesheet graph. Отрицательные fixtures в `npm run check:delivery:negative` обязаны отклонять oversized entry, лишние stylesheet requests и неполный либо переставленный style graph.

### Lighthouse

Для воспроизводимого mobile-аудита используйте headless CLI, чтобы результат не зависел от того, находится ли окно DevTools на переднем плане:

```bash
npx --yes lighthouse@13.5.0 https://sudeo.ru/ \
  --output=json \
  --output-path=./lighthouse-home.json \
  --chrome-flags="--headless=new --no-sandbox --disable-extensions --disable-component-extensions-with-background-pages" \
  --quiet
```

Отчёт с run-level ошибкой `runtimeError.code: "NO_FCP"` не является набором реальных красных аудитов сайта: Lighthouse переносит ошибку измерения во все карточки и не вычисляет категории. Такой запуск нужно повторить через CLI либо с окном Chrome на переднем плане.

Проверить delivery-бюджеты одного или нескольких валидных JSON-отчётов можно так:

```bash
npm run check:lighthouse-budgets -- ./lighthouse-home-1.json ./lighthouse-home-2.json
```

Проверка сопоставляет Lighthouse network records с eager graph текущего `docs/.vite/manifest.json`, поэтому JSON должен относиться к той же exact-SHA сборке. Она требует initial eager application transfer не более 95 KiB, Lighthouse-estimated unused application JavaScript не более 32 KiB и не более восьми application-owned render-blocking CSS requests. Ресурсы `chrome-extension://` относятся к загрязнению harness и не считаются дефектами приложения. Cache lifetime GitHub Pages управляется hosting platform: репозиторий не заявляет изменение этих заголовков без отдельной смены delivery platform.

`npm run check:motion` проверяет, что автоматические эффекты bootstrap loader и home hero не анимируют `visibility`, border properties или `border-radius`, а reduced-motion правила остаются на месте. `npm run check:motion:negative` создаёт временные нарушения и подтверждает, что каждое из них отклоняется. Один полный pre-paint stylesheet остаётся намеренно render-blocking: его удаление или позднее подключение ухудшило бы FOUC и стабильность геометрии.

## Контент

Первая версия использует типизированный контент в `src/shared/content/siteContent.ts`. Маршруты и SEO-метаданные находятся в `src/shared/config/routes.ts`.

Это не CMS: черновики, роли редакторов, предпросмотр, публикация и редиректы требуют отдельного выбора и интеграции CMS через новый OpenSpec change.

## Архитектура приложения

- `src/app/routes/` — типизированная конфигурация React Router и `AppRouter` на `useRoutes`.
- `src/app/providers/` — провайдеры store и управление route metadata.
- `src/app/store/` — Redux Toolkit store, типизированная схема состояния и reducer manager.
- `src/pages/<page>/model/` — реальные типы, content/view-model selectors и page-specific contracts без пустых API/reducer placeholders.
- `src/pages/<page>/ui/` — route-level UI, приватные `components/` и `<Page>.async.tsx`; внешний импорт идёт только через slice `index.ts`.
- `src/widgets/` — самостоятельные продуктовые композиции: `PageHero`, `DetailHero`, `ServiceCatalog`, `WorkStages`, `Faq`, route `Page` и форма обращения. Форма хранит UI-состояние в динамически подключаемом reducer; остальные статические widgets не получают фиктивные reducers.
- `src/shared/layouts/Container` задаёт каноническую ширину и адаптивные горизонтальные gutters; `MainContent` делегирует ему размеры route content, а `src/widgets/Page` остаётся единственным `main` landmark.
- `src/shared/ui/` — независимые `AppPadding`, `AppGrid`, `Flex`, `HStack`, `VStack`, `AppText`, `AppButton`, `AppImage`, `AppLink`, `Box`, `Section`, `Eyebrow`, `Badge`, `Card`/`LinkCard` и `Prose` с собственными SCSS modules. `shared` не знает service slugs или route composition. `Section` задаёт общий вертикальный ритм через `AppPadding`; route pages не дублируют page gutters, section rhythm, grid columns, generic card surfaces, badges, eyebrows, prose или structural gaps в локальном CSS.
- Responsive-стили строятся mobile-first: правила без media query рассчитаны на телефоны до 450px, tablet-изменения применяются только через `@media (min-width: 451px)`, desktop-изменения — только через `@media (min-width: 960px)`. Базовые props `AppPadding` и `AppGrid.columns` относятся к телефону; расширения задаются через `tablet*`/`desktop*`, `tabletColumns`/`desktopColumns`. Architecture checker запрещает width-based `max-width` и другие width breakpoints.
- `src/shared/lib/` — инфраструктурные компоненты, включая app-independent `DynamicModuleLoader`.

Направление зависимостей: `app → pages → widgets → shared`. `shared` не импортирует верхние слои, `widgets` не импортирует `pages/app`, а page slice не импортирует соседнюю page slice. Все route pages используют `Page`, `MainContent` или утверждённый shared shell и polymorphic shared primitives вместо raw layout containers. Правила автоматически проверяет `scripts/check-architecture.mjs`, включая structural spacing ownership.

Маршруты и группы visitor navigation определены в `src/shared/config/routes.ts`. Header показывает текущий route, содержит доступный dropdown всех visitor-facing страниц и эквивалентное мобильное меню; footer выводит полный сгруппированный sitemap. `/success` и `/404` не являются discovery destinations.

Hover/focus/pressed и entrance effects принадлежат соответствующим primitives/widgets/pages. Основной контент не скрывается до JavaScript, а `prefers-reduced-motion: reduce` отключает необязательное движение. Решение описано в `docs/adr/0006-reusable-ui-and-route-aware-interaction.md`.

Семантика является частью UI API: breadcrumbs используют `nav > ol > li`, нумерованные процессы — `ol > li`, роли и компетенции — `ul > li`, а reusable card/widget принимает корректный heading level от страницы. Generated route должен содержать ровно один `main`, один `h1` и логичную иерархию последующих заголовков.

Начальная загрузка сохраняет геометрию prerendered content: bootstrap loader находится поверх страницы вне потока, исчезает только через opacity, сразу перестаёт перехватывать pointer input и удаляется после exit interval. Route sections не получают load-time translate/scale/stagger, а `AppImage` требует intrinsic width/height или явный aspect ratio. Стабильность проверяется при выключенном кеше через `PerformanceObserver` и сравнением координат header, H1, primary action и первой секции до/после hydration.

Клиент загружает страницы отдельными lazy chunks. React и React DOM закреплены на 19.1.0, чтобы совместимый range update не менял начальный runtime без явного решения и повторной проверки budgets. Production JavaScript сжимается Terser в три прохода. При медленной клиентской навигации общий `Suspense` показывает брендированный loader из логотипа и названия Sudeo; loader публикует status для assistive technologies и отключает движение при `prefers-reduced-motion: reduce`.

Build-time renderer сначала использует React 19 `prerenderToNodeStream` для разрешения lazy-модулей, затем формирует итоговый HTML через `renderToString`. Клиентская сборка также создаёт Vite manifest; `routeManifest.clientEntry` указывает lazy entry каждой страницы. Vite объединяет полный application CSS в один stylesheet примерно 10.5 kB gzip, а prerender сохраняет его в `<head>` до JavaScript; static checker сверяет точный document/route style graph. Поэтому generated documents содержат основной route content уже в финальной геометрии — без ожидания JavaScript, loader, скрытых replacement-сегментов и inline Suspense swap-script. Исходная lazy/static архитектура описана в `docs/adr/0005-application-composition-and-lazy-modules.md`, superseding delivery-решение — в `docs/adr/0007-delivery-budgets-and-consolidated-css.md`, а compositor-safe motion — в `docs/adr/0008-compositor-safe-decorative-motion.md`.

## Форма обращения

Текущий контакт для заявок — `info@sudeo.ru`: почтовая ссылка открывает письмо в приложении посетителя, отправку подтверждает сам посетитель. Доставляемость ящика не проверена. HTTP-форма остаётся выключенной без согласованного обработчика и правовой схемы.

Только после отдельного согласования фактического HTTPS endpoint и обработки данных сборка может получить **все три** публичных параметра:

```bash
VITE_LEAD_ENDPOINT=https://example.invalid/leads VITE_LEAD_ENABLED=true VITE_PRIVACY_APPROVED=true npm run build
```

Адрес `example.invalid` — не рабочая интеграция, а непригодный для production пример. Не включайте flags на production с этим адресом. Сам по себе HTTP200 не означает приём: требуется JSON `{ "status": "accepted", "durable": true, "id": "non-empty-server-id" }` от реального сервера. Это контракт клиента, не доказательство существования backend/CRM. Сервер обязан реализовать validation/rate limits/spam protection/idempotency и согласованный маршрут/хранение до реального теста. Актуальное решение — `docs/adr/0009-enquiry-receipts-and-preview-validation.md`; прежний ADR0003 сохраняется как история, но не разрешает успех по одному2xx.

Нельзя помещать CRM-токены или другие секреты в `VITE_*`: такие значения попадают в браузерный bundle.

## CI/CD и GitHub Pages

Workflow: `../.github/workflows/deploy.yml` (относительно Git root — `.github/workflows/deploy.yml`).

Для pull request и push в `main` workflow запускает `npm ci`, блокирующий `npm run check:dependencies`, тесты, lint и полную сборку из `frontend/`. Audit проверяет полный install, включая build tools, и завершает job ошибкой при high/critical findings либо сбое самой проверки. Node cache использует `frontend/package-lock.json`. Успешный push в `main` явно конфигурирует Pages, загружает каталог `frontend/docs/` и запускает deployment через environment `github-pages`. Проверка PR сама production не раскатывает. Sudeo сохраняет дополнительные architecture и static-artifact проверки.

Владелец репозитория должен отдельно:

1. открыть **Settings → Pages**;
2. выбрать **GitHub Actions** как источник публикации;
3. указать custom domain `sudeo.ru` и включить HTTPS после выпуска сертификата;
4. настроить у DNS-провайдера apex-домен на официальные IP GitHub Pages либо записи, рекомендованные GitHub на дату настройки;
5. при необходимости настроить `www` как CNAME на Pages-hostname репозитория;
6. проверить DNS, HTTPS, главную и прямой вложенный маршрут.

Историческая запись предыдущего этапа (не fresh readback нового редизайна): GitHub Pages для репозитория включён, custom domain `sudeo.ru` зарегистрирован, а авторитетная зона REG.RU (`ns1.reg.ru`, `ns2.reg.ru`) публикует четыре A-записи GitHub Pages: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`. Сертификат содержит `sudeo.ru` и `www.sudeo.ru`; HTTPS нужно сохранять включённым в Pages и отдельно проверять HTTP→HTTPS redirect.

Пример проверки после настройки:

```bash
dig +short sudeo.ru A
dig +short sudeo.ru AAAA
curl -I https://sudeo.ru/
curl -I https://sudeo.ru/services/ai-agents/
```

## Откат

Откат выполняется revert-коммитом или повторным запуском workflow для последнего проверенного commit. После отката проверяются conclusion GitHub Actions, публичная главная страница и один вложенный маршрут.

## Неподтверждённые данные перед production launch

До коммерческого запуска требуется утвердить и добавить:

- публичный контакт и ответственного;
- юридическое лицо/оператора данных и финальную правовую страницу;
- production lead endpoint и CRM-маршрут;
- согласованные кейсы, команду и права на публикацию;
- аналитику и consent-модель;
- CMS, если нужен no-code редактор.