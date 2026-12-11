# Definition of Done

Read this reference before declaring a page, feature, release, or audit complete. Apply only relevant criteria, but never silently skip a criterion that the user explicitly requested.

## Product clarity

- [ ] The product name, audience, problem, outcome, and primary action are understood.
- [ ] The main heading explains the product clearly in one line at ordinary desktop width.
- [ ] Supporting hero copy explains audience, outcome, and differentiation.
- [ ] The primary CTA names a real action and reaches a working destination.
- [ ] No product capability, customer, metric, review, certification, price, or result was fabricated.

## Content completeness

- [ ] Every substantial public marketing/content page contains at least 10 meaningful subsections.
- [ ] Each subsection answers a distinct user question or advances the page's purpose.
- [ ] Utility, auth, legal, error, and focused app pages were exempted only when additional sections would harm usability.
- [ ] Copy is original, accurate, specific, proofread, and free of placeholders.
- [ ] No lorem ipsum, empty card, fake social proof, repetitive padding, unsupported superlative, or dead placeholder link remains.
- [ ] Missing business facts are recorded as questions rather than invented.

## Visual design

- [ ] The result reaches Loom-level clarity and polish without copying Loom's proprietary material or complete composition.
- [ ] The current Loom font was checked only when relevant, and any selected font is licensed.
- [ ] Inter through `next/font` is used as the fallback when the exact font is unavailable or unlicensed.
- [ ] Header/navbar and hero receive priority design attention.
- [ ] Design tokens cover typography, color, spacing, radius, borders, shadows, motion, containers, and focus.
- [ ] Mobile, tablet, laptop, and wide desktop layouts are deliberate.
- [ ] Motion is purposeful and reduced-motion behavior works.
- [ ] Signed-in/out header states do not cause avoidable layout shift.

## Architecture

- [ ] The application uses Next.js App Router and strict TypeScript.
- [ ] Server Components are the default and Client Component boundaries are small.
- [ ] The project remains one self-contained Vercel-deployable folder.
- [ ] Clerk is the authentication system; no parallel auth implementation exists.
- [ ] PostgreSQL is used for persistent application data.
- [ ] No unrequested monorepo, microservice, separate backend, Docker setup, or infrastructure project was added.
- [ ] Every dependency and external service has a current, documented need.
- [ ] Dead code, unused dependencies, debug logs, and generated leftovers are removed.

## Authentication and authorization

- [ ] Protected routes and operations authenticate on the server.
- [ ] Every protected read/write enforces ownership, tenant membership, or role as appropriate.
- [ ] Browser-supplied user, tenant, role, owner, plan, and price values are not trusted.
- [ ] Expired-session, signed-out, unauthorized, and deleted-user behavior is intentional.
- [ ] Clerk webhook signatures are verified and handlers are idempotent when webhooks exist.
- [ ] No sensitive account state leaks through URLs, page source, errors, or logs.

## Database

- [ ] Ordered SQL migrations exist under `db/migrations/`.
- [ ] Separate SQL seeds exist under `db/seeds/`.
- [ ] Both are plain PostgreSQL SQL directly executable through `psql` or a provider console.
- [ ] Keys, foreign keys, nullability, uniqueness, checks, defaults, timestamps, and deletion behavior are explicit.
- [ ] Indexes match actual query patterns.
- [ ] Dynamic query values are parameterized.
- [ ] Seeds are deterministic, labeled, safe for their intended environment, and contain no secrets or real personal data.
- [ ] Applied migrations were not rewritten.
- [ ] Risky changes have backup, compatibility, and rollback notes.
- [ ] Migration and seed commands are documented and were run against a suitable non-production database when access was available.

## Environment and documentation

- [ ] `.env.example` lists required variable names without secrets.
- [ ] Secret environment files are ignored by Git.
- [ ] Only browser-safe values use `NEXT_PUBLIC_`.
- [ ] Required server variables are validated with useful errors.
- [ ] README documents install, environment, Clerk, database, migration, seed, build, and Vercel steps.
- [ ] Runtime pooled and direct migration database URLs are distinguished when needed.

## SEO, AEO, and GEO

- [ ] Each indexable page has a unique title and meta description.
- [ ] Canonical URLs use the correct production origin.
- [ ] Open Graph data is accurate.
- [ ] Robots directives match page privacy and intent.
- [ ] Sitemap entries include intended public canonical pages.
- [ ] Sign-in, callback, account, dashboard, preview, and staging pages are not accidentally indexed.
- [ ] Heading hierarchy and semantic HTML are logical.
- [ ] Core content is server-rendered and available without unnecessary interaction.
- [ ] Internal links use descriptive text and no intended link is broken.
- [ ] Structured data matches visible truthful content and validates.
- [ ] Main questions receive direct answers without keyword stuffing.
- [ ] Facts, authorship, dates, and claims are consistent and attributable.

## Accessibility

- [ ] Applicable WCAG 2.2 AA requirements are met.
- [ ] Landmarks and headings make the page understandable.
- [ ] A skip link exists for repeated navigation.
- [ ] All actions work with keyboard alone.
- [ ] Focus is visible and managed in mobile menus/dialogs.
- [ ] Fields have labels, instructions, autocomplete, and accessible errors.
- [ ] Text, controls, focus, and meaningful graphics meet contrast requirements.
- [ ] Information does not depend on color, hover, motion, or pointer precision.
- [ ] Images and icon controls have correct accessible names/alternative text.
- [ ] Meaningful video has controls, captions, and appropriate transcript support.
- [ ] Zoom, narrow layout, text resizing, and reduced motion work without content loss.
- [ ] Dynamic loading and result announcements are useful without being noisy.

## Loading and resilience

- [ ] Meaningfully delayed content has a layout-matching skeleton or another appropriate progress state.
- [ ] Skeletons reserve space, avoid CLS, respect reduced motion, and do not create screen-reader noise.
- [ ] Loading, empty, error, unauthorized, offline, success, and retry behavior exist where relevant.
- [ ] Long waits do not leave an endless unexplained skeleton.
- [ ] User input is preserved after recoverable errors when appropriate.

## Performance

- [ ] Production-build behavior was measured on important pages.
- [ ] Mobile 75th-percentile targets are LCP ≤ 2.5s, INP ≤ 200ms, and CLS ≤ 0.1, or deviations are documented with evidence.
- [ ] The LCP resource is optimized and only necessary resources are prioritized.
- [ ] Images have dimensions, responsive sizes, modern formats, and sensible lazy loading.
- [ ] Fonts use approved files, limited weights/subsets, and stable fallbacks.
- [ ] Client JavaScript and Client Component boundaries are minimized.
- [ ] No avoidable request waterfalls, duplicate fetches, huge route payloads, or unnecessary third-party scripts remain.
- [ ] Cache behavior preserves freshness, invalidation, privacy, and tenant isolation.

## Security

- [ ] Every server trust boundary validates and normalizes input.
- [ ] SQL injection, XSS, IDOR, CSRF, open redirect, path traversal, unsafe upload, SSRF, mass assignment, and data exposure risks were reviewed where applicable.
- [ ] Rich HTML is avoided or sanitized with a documented allowlist boundary.
- [ ] Webhook signatures and replay/idempotency controls are implemented.
- [ ] Sensitive and expensive actions have appropriate abuse controls.
- [ ] Secrets and personal data are absent from source, client bundles, metadata, shared caches, URLs, and logs.
- [ ] Security headers and CSP are configured and verified for actual application requirements.
- [ ] Dependency audit and secret scanning were run when tools are available.
- [ ] No known critical/high vulnerability, broken access control, exposed secret, injection path, or private-data leak remains unresolved.
- [ ] Accepted lower-severity risks identify mitigation and ownership.

## Vercel release

- [ ] Standard package scripts support install, checking, build, and start behavior as applicable.
- [ ] The selected runtime is compatible with the PostgreSQL client.
- [ ] Development, preview, and production environment values are separated.
- [ ] Preview deployments cannot be indexed.
- [ ] Production canonical URL, Clerk origins/callbacks, and webhook URLs are correct.
- [ ] Migrations run as a controlled release step with backup/rollback planning.
- [ ] Development seeds do not run automatically in production.
- [ ] A clean production build succeeds.

## Evidence and reporting

Before claiming completion, report:

1. The files and user-visible behavior changed
2. Commands run and their actual results
3. Manual states and viewport sizes checked
4. Database files executed, or why execution was unavailable
5. Performance, accessibility, SEO, and security checks performed
6. Every criterion that could not be verified
7. Remaining risks and deployment steps

A command exiting successfully does not prove the product requirement works. Verify the actual requested result. If evidence is unavailable, say “not verified” rather than marking the item complete.
