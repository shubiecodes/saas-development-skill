---
name: saas-development
description: Build, improve, audit, and prepare production-grade SaaS applications using Next.js, TypeScript, Clerk authentication, PostgreSQL, and Vercel. Use for SaaS websites, landing pages, dashboards, authentication, database schemas, SQL migrations and seeds, SEO/AEO/GEO, accessibility, performance, skeleton loading states, security reviews, or Vercel deployment. Applies a polished Loom-inspired visual standard without copying proprietary assets or adding unnecessary services.
compatibility: Designed for Claude Code and clients implementing the Agent Skills specification. Project auditing requires Python 3.9+; application work may require Node.js, npm, and PostgreSQL tooling.
metadata:
  author: product-owner
  version: "1.0.0"
  category: saas-engineering
---

# SaaS Development

Build focused, fast, secure SaaS products with a clear product story and a small, maintainable stack. Treat this skill as the default development contract unless the user explicitly overrides a requirement.

## Non-negotiable defaults

Apply these defaults to every relevant task:

- Use Next.js App Router and strict TypeScript.
- Use React Server Components by default and Client Components only when browser behavior requires them.
- Use Clerk for authentication. Do not create a parallel custom auth system.
- Use PostgreSQL for persistent data.
- Put schema migrations and seed data in separate, directly executable SQL files.
- Keep one self-contained Next.js application folder that deploys cleanly to Vercel.
- Add no service, package, framework, abstraction, or integration without a concrete requirement.
- Give the primary header/navbar and hero exceptional design attention.
- Make the main heading explain the product and audience in one clear line.
- Use Loom's public website as a visual-quality reference, not as material to copy.
- Use Loom's current font only after checking its current computed font and license. If it cannot legally be used, use Inter through `next/font`.
- Make substantial public pages SEO-, AEO-, and GEO-ready.
- Give each substantial public marketing/content page at least 10 useful subsections with original, accurate copy.
- Exempt sign-in, callback, legal, error, not-found, and focused application screens from the 10-section rule when padding would harm usability.
- Include `.env.example`; never commit secrets or a populated `.env` file.
- Use layout-matching skeleton loaders for meaningful delays.
- Prioritize Core Web Vitals, accessibility, privacy, and server-side security from the start.
- Do not call work production-ready while a known critical/high vulnerability or broken access control remains.

## Start by understanding the request

1. Inspect the repository before proposing code changes. Identify its package manager, framework version, conventions, current routes, authentication, data access, styling, and validation commands.
2. Determine whether the task is a new product, a new page/feature, or an audit/fix of existing work.
3. Extract the product name, audience, problem, outcome, main action, differentiator, required routes, user states, and available trust evidence.
4. Ask only about missing information that materially blocks correct work. Never invent customers, testimonials, metrics, awards, pricing, security claims, or product capabilities.
5. State important assumptions and keep the implementation inside the requested scope.

For a new product, copy and complete [the project brief template](assets/project-brief-template.md) before large implementation decisions. If the user already supplied an equivalent brief, do not ask them to repeat it.

## Load references progressively

Read only the references needed for the current phase:

| Work | Required reference |
|---|---|
| Brand, design system, navbar, hero, page copy, responsive UI | [Design and content](references/design-and-content.md) |
| Next.js structure, Clerk, PostgreSQL, SQL files, environment variables | [Architecture and data](references/architecture-and-data.md) |
| SEO, AEO, GEO, metadata, structured data, semantics, WCAG | [Discoverability and accessibility](references/discoverability-and-accessibility.md) |
| Performance, loading states, security, dependencies, Vercel | [Performance, security, and deployment](references/performance-security-deployment.md) |
| Final verification and release decision | [Definition of done](references/definition-of-done.md) |

For an end-to-end build, read each reference when reaching that phase. Do not load every reference for a small, isolated edit.

## Plan the smallest complete solution

Before implementation:

1. Preserve existing conventions that do not conflict with this skill.
2. Prefer framework and platform capabilities over dependencies.
3. Identify trust boundaries, protected routes, data ownership, and public/private caching behavior.
4. Define the page intent, one-line `h1`, primary CTA, and section outline before writing UI.
5. Define the data model and authorization rules before writing mutations.
6. Identify loading, empty, error, unauthorized, and success states.
7. Decide how the result will be verified. Use existing project checks; do not add testing infrastructure unless the user asks or the repository already requires it.

If a non-trivial choice has competing options, compare correctness, simplicity, reversibility, bundle/runtime cost, and consistency. Choose deliberately and briefly record the reason.

## Build pages in this order

1. Establish design tokens: colors, typography, spacing, radii, containers, shadows, motion, breakpoints, and focus styles.
2. Build semantic page structure and server-rendered content.
3. Build the responsive header and navigation, including authenticated states and an accessible mobile menu.
4. Build the hero around a product-clear one-line `h1`, supporting explanation, one primary CTA, at most one secondary CTA, and a truthful product visual.
5. Add at least 10 substantive sections to each substantial public page. Each section must answer a distinct user question; never split filler to reach the count.
6. Add complete content. Use no lorem ipsum, placeholder cards, fake social proof, unsupported claims, or dead links.
7. Add responsive behavior, keyboard behavior, focus handling, reduced-motion behavior, and appropriate alternative text.
8. Add route and component skeletons only where users will perceive a meaningful wait.
9. Add unique metadata, canonical handling, internal links, relevant truthful JSON-LD, sitemap behavior, and robots behavior.
10. Optimize media, fonts, and client JavaScript after the complete page flow exists.

## Build authenticated features safely

1. Use Clerk's official Next.js integration and recommended middleware for the installed version.
2. Authenticate and authorize on the server for every protected read and write.
3. Derive user and tenant identity from the verified server session, never from browser-submitted IDs.
4. Enforce record ownership or role checks at the data operation, not only at the route or UI.
5. Validate and normalize all untrusted input at the server boundary.
6. Use parameterized SQL for every dynamic value.
7. Verify webhook signatures and make handlers idempotent.
8. Return minimal data and avoid leaking secret, internal, or cross-tenant fields to Client Components.
9. Design explicit behavior for expired sessions, deleted users, unauthorized access, retries, and partial failures.

## Build the database safely

- Store ordered migrations under `db/migrations/` and seed files under `db/seeds/`.
- Keep every file valid plain PostgreSQL SQL that works through `psql` or a provider SQL console.
- Never rewrite an applied migration. Add the next numbered migration.
- Explicitly define keys, foreign keys, nullability, uniqueness, checks, defaults, timestamps, and query-driven indexes.
- Use `timestamptz` for real-world timestamps.
- Keep seeds deterministic, clearly non-production where applicable, and safe to rerun with conflict handling.
- Put no secrets, credentials, real personal data, fake testimonials, or customer brands in seeds.
- Document direct commands using `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f <file>`.
- Use [the migration template](assets/migration-template.sql) and [seed template](assets/seed-template.sql) as starting points, then adapt them to the actual domain.

## Keep the implementation lean

Do not add Slack, Sentry, a CMS, analytics, an ORM, a queue, global state, a UI framework, Docker, a monorepo, microservices, or a separate backend unless the current product requirement justifies it and the user approves it.

Before adding any dependency, confirm that:

1. Next.js, React, CSS, Node.js, Clerk, PostgreSQL, or Vercel cannot reasonably handle the requirement.
2. The package is maintained, compatible, acceptably licensed, and worth its bundle and security cost.
3. The project does not already contain an equivalent solution.

Remove unused packages, generated leftovers, debug logs, commented-out code, dead assets, and obsolete environment variables.

## Verify before completion

Use the repository's existing commands. For a complete implementation, verify all applicable items:

1. Type checking and linting pass.
2. The production build passes.
3. Important pages render correctly at narrow mobile, tablet, laptop, and wide desktop sizes.
4. Keyboard navigation, focus visibility, dialogs/menus, labels, errors, contrast, and reduced motion meet WCAG 2.2 AA.
5. Signed-out, signed-in, expired-session, unauthorized, empty, loading, error, and success states behave correctly where applicable.
6. Migration and seed files execute independently in the documented order against an appropriate non-production database when database access is available.
7. Metadata, canonical URLs, indexing rules, sitemap entries, semantic headings, internal links, and visible-content-matching structured data are correct.
8. Core pages are checked with a production build for LCP, INP, CLS, excessive JavaScript, image size, font loading, and third-party requests.
9. Dependency and code security checks show no unresolved known critical/high issue.
10. The result satisfies [the definition of done](references/definition-of-done.md).

Run the bundled deterministic audit when the project is sufficiently complete:

```bash
python3 <skill-directory>/scripts/audit_saas_project.py <project-root>
```

Use `--json` for machine-readable output and `--strict` to return a nonzero exit status for warnings as well as failures. The audit is a baseline check, not proof of security, accessibility, performance, or content quality.

## Report work precisely

At completion, report:

- Files and behavior changed
- Important architecture or content decisions
- Commands and manual checks performed, with actual results
- Any criterion that could not be verified
- Remaining risks or user decisions
- Deployment or migration steps the user must run

Never claim perfect security, guaranteed rankings, complete accessibility, or production readiness based only on a successful build.

## Explicit prohibitions

Do not:

- Copy Loom's proprietary assets, source code, wording, screenshots, or complete layouts
- Bundle an unlicensed commercial font
- Hide an unclear product behind abstract marketing language
- Fabricate evidence or business facts
- Pad pages with repetitive sections or generate thin doorway pages
- Protect data only in the client UI
- Build SQL by concatenating untrusted input
- Trust browser-submitted user, tenant, role, ownership, or price values
- Commit secrets or production personal data
- Run development seeds automatically in production deployment
- use unsafe HTML injection without a documented sanitization boundary
- weaken security, skip validation, or disable checks to make a build pass
- add speculative architecture or perform unrelated refactors
- mark an unverified requirement complete
