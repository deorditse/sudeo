# Repository Guidelines

Read `rules.md`, `openspec/config.yaml`, the relevant active change, and accepted decisions in `docs/adr/` before changing the repository.

## Required Workflow

- Every material source, dependency, configuration, documentation, architecture, and deployment change must follow an approved OpenSpec change.
- Planning, apply, and archive are separate approval gates; never infer approval for a later gate.
- Inspect the repository and record the working-tree baseline before apply. Preserve unrelated files and never expose secrets.
- Keep edits scoped to the approved change and attach real verification evidence before marking its tasks complete.
- Add or supersede an ADR for material architecture, security, integration, rendering, or deployment decisions.
- State external blockers plainly; never simulate CRM delivery, CMS capability, analytics consent, DNS, CI success, or production availability.
- The launch contract is archived at `openspec/changes/archive/2026-11-12-launch-sudeo-company-site/`. The current redesign is `openspec/changes/redesign-sudeo-site/`; read its `execution.md` for current approval and delivery state. The original r2 planning snapshot stays immutable in the owning Issue attachment; visual prototype acceptance is a separate gate.

## Project Structure & Module Organization

The single Git root remains `develop/`. This file and all unqualified application/documentation paths (`src/`, `public/`, `scripts/`, `design/`, `docs/adr/`, `rules.md`, `openspec/`) are relative to `frontend/`. Run frontend npm and OpenSpec commands from `frontend/`. Backend and external applications own their own OpenSpec stores; the user-selected bot root is `backend/external/tg_bot/`, not frontend. Do not recreate the removed root `external/tg_admin/`. Hidden Git metadata, `.github/`, `.agents/` and the concise repository README remain at the Git root. `backend/` contains the FastAPI app/domain/infrastructure/common runtime, typed enquiry API, persistence and SMTP outbox. The bot now implements greeting-only `/start` with synthetic local polling verification. Separate Dockerfiles and hosted test CI source do not prove actual image execution, persistent deployment or real Telegram/SMTP delivery. The build preserves `docs/adr/` while regenerating the rest of `docs/`.

This is a React 19 and TypeScript application built with Vite. Application bootstrap and global styles live in `src/app/`; route-level slices use `src/pages/<page>/{model,ui}`; reusable product sections live in `src/widgets/`; and generic UI/layout/configuration belongs in `src/shared/`. Preserve `app → pages → widgets → shared`, compose every route through `widgets/Page`, `shared/layouts/MainContent`/`Container`, and shared `AppPadding`, `AppGrid`, stack, `Box`, and `Section` primitives instead of raw page layout containers or page-owned structural spacing. Keep route exports lazy through `.async.tsx`, and keep each `routeManifest.clientEntry` synchronized with the corresponding lazy page source so prerender can inject its complete manifest-derived CSS graph. Use the `@app`, `@pages`, `@widgets`, and `@shared` aliases; `@/` remains a compatibility alias. Static files copied without bundling go in `public/`. Production output is generated in `docs/` for static hosting.

Keep feature files close together. A component should normally have its `.tsx` file beside its `.module.scss`, with public exports exposed through a nearby `index.ts` where that pattern already exists.

## Build, Test, and Development Commands

- `npm install` installs the locked dependencies from `package-lock.json`.
- `npm run dev` starts the Vite development server with hot reload.
- `npm test` runs discovered native Node TypeScript contract tests, including actual Vite SSR rendering and hermetic preview HTTP checks.
- `npm run check:dependencies` blocks on high/critical findings in the full locked install, including build tools, or an audit failure.
- `npm run build` type-checks, builds client and SSR entries, pre-renders public routes into `docs/`, and runs artifact checks.
- `npm run check:architecture` verifies FSD imports, page boundaries, lazy exports, route shells, shared structural layout/spacing ownership, and visitor navigation coverage.
- `npm run check:site` verifies generated routes, semantics, manifest-derived route CSS, loader/Suspense exclusions, metadata, crawl controls, domain, and copied-brand exclusions.
- `npm run preview` serves the production bundle locally for verification.
- `npm run lint` runs ESLint across the repository.

Run dependency audit, tests, architecture checks, lint, and build before opening a pull request. Browser evidence and owner/integration gaps are recorded separately from green local checks.

## Coding Style & Naming Conventions

Follow the existing TypeScript style: four-space indentation, double quotes, semicolons, and trailing commas in multiline structures. Use PascalCase for React components and component directories (`MainLayout.tsx`), camelCase for hooks and helpers (`useScreenWidth.ts`), and `*.module.scss` for component-scoped styles. Prefer named exports for reusable modules; retain default exports where established by lazy-loaded pages or application entry points. ESLint is configured in `eslint.config.js` with TypeScript, React Hooks, and React Refresh rules.

## Testing Guidelines

The native Node test runner is configured through `npm test`; keep tests colocated as `*.test.ts`. Actual React route contracts build the Vite SSR entry into `node_modules/.tmp`, not a simulated component tree. HTTP fixtures are hermetic and labelled; browser transport fixtures do not prove real enquiry delivery. There is no coverage threshold. Add new behavior with observed RED→GREEN tests and keep browser geometry/interaction evidence for visual and lifecycle changes.

## Commit & Pull Request Guidelines

Recent history uses short, imperative summaries such as `deploy` and `Create CNAME`; use a more descriptive equivalent, for example `Fix mobile navigation drawer`. Keep each commit focused. Pull requests should explain the change, list validation commands, link the relevant issue, and include before/after screenshots for visual or responsive UI changes. Note configuration, hosting, or asset changes explicitly.
