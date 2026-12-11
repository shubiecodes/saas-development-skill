# Performance, Security, and Deployment Standard

Read this reference when designing rendering/data flow, implementing loading states, optimizing pages, reviewing dependencies, handling untrusted data, adding uploads/webhooks, auditing security, or preparing Vercel deployment.

## Performance strategy

Prevent unnecessary work before optimizing details:

- Use Server Components by default.
- Keep Client Components and their dependency graphs small.
- Avoid client fetches for data available during server rendering.
- Start independent server work concurrently where safe.
- Avoid request waterfalls and duplicate data requests.
- Paginate unbounded collections.
- Stream independent slow areas when it improves perceived progress.
- Cache only after defining freshness, privacy, invalidation, and tenant boundaries.
- Keep private user data out of shared caches and static pages.
- Dynamically import genuinely heavy, below-the-fold interactive features.
- Do not add a global state library for local state.

Measure with a production build. Development mode distorts bundle, rendering, and timing behavior.

## Core Web Vitals targets

At the 75th percentile on mobile, target:

- Largest Contentful Paint at or below 2.5 seconds
- Interaction to Next Paint at or below 200 milliseconds
- Cumulative Layout Shift at or below 0.1

Also review server response time, long tasks, total blocking time in lab data, image bytes, font bytes, unused JavaScript, route payload, and third-party requests.

Treat targets as field-performance goals rather than guarantees from one local run.

## Images and media

- Use `next/image` for suitable raster images.
- Set accurate dimensions or aspect ratios.
- Provide responsive `sizes`.
- Use AVIF/WebP when the pipeline supports them.
- Prioritize only the true above-the-fold LCP image.
- Lazy-load below-the-fold media.
- Use sanitized SVGs from trusted sources for vectors/icons.
- Reject or sanitize user-supplied SVG because it can contain active content.
- Avoid large autoplay media.
- Provide poster images, controls, captions, and transcripts as appropriate.
- Do not download desktop-sized images to small mobile slots.

## Fonts

- Use `next/font` to host and preload approved fonts.
- Limit families, subsets, styles, and weights.
- Preload only what the first viewport needs.
- Use a sensible fallback stack and size adjustment to reduce layout shift.
- Do not fetch an unlicensed commercial font.
- Avoid third-party font hosts when self-hosting through the framework is practical.

## Skeleton and async states

Use skeletons for content whose delay is long enough to be perceived and whose final geometry is predictable: dashboards, lists, tables, cards, account summaries, search results, and streamed route regions.

Skeleton rules:

- Match the final structure and approximate dimensions.
- Reserve layout space and prevent CLS.
- Keep decorative shapes hidden from assistive technologies.
- Label the loading region or expose restrained status text when users need context.
- Honor reduced-motion preferences.
- Avoid a flashing skeleton for instant interactions.
- Replace prolonged loading with useful explanation, retry, or recovery.
- Distinguish loading from empty, error, unauthorized, and offline states.

Use route `loading.tsx` when route transitions benefit. Use component skeletons for independently streamed areas. Do not replace a form submission button with a full-page skeleton.

## Security review model

A security review reduces known risk; it cannot prove that no unknown vulnerability exists. Before calling a release production-ready:

1. Map trust boundaries and sensitive assets.
2. Review authentication and authorization paths.
3. Review every untrusted input and output sink.
4. Review database access and tenant scoping.
5. Review webhooks, uploads, redirects, external requests, and caching.
6. Review secrets, logs, errors, and browser-delivered data.
7. Review dependencies and build/install behavior.
8. Run available automated checks.
9. Fix every known critical/high issue or block release.
10. Document accepted lower-severity risk, owner, mitigation, and review date.

## Authentication and access control

- Use Clerk's verified server session.
- Enforce authorization inside every protected data operation.
- Verify tenant membership and role from trusted server data.
- Check record ownership; do not rely on route obscurity.
- Prevent IDOR by scoping queries to authorized tenant/user and record.
- Do not return different sensitive details that reveal whether another account or record exists.
- Recheck authorization after any state change that can alter ownership or role.
- Keep admin capabilities separate and explicit.

## Input, output, and injection safety

- Validate type, shape, length, range, count, and format at server boundaries.
- Reject unknown fields in sensitive writes.
- Use parameterized SQL.
- Allowlist any dynamic identifier, sort expression, redirect host, or file type.
- Rely on React escaping; avoid `dangerouslySetInnerHTML`.
- If rich HTML is a real requirement, sanitize it with a maintained allowlist-based sanitizer and document the boundary.
- Never pass untrusted text into `eval`, `new Function`, shell interpolation, or executable templates.
- Escape untrusted values when invoking subprocesses, and prefer argument arrays over shell strings.
- Return generic user-safe errors and log redacted internal context.

## CSRF, CORS, and request origin

- Protect cookie-authenticated state-changing requests using the framework/provider's recommended CSRF model.
- Keep mutations on non-GET methods.
- Validate request origin where applicable.
- Do not use permissive CORS by default.
- Allow only required origins, methods, and headers.
- Avoid credentialed cross-origin access unless the product architecture requires it.

## Rate limits and abuse

Apply reasonable limits to:

- Sign-in-adjacent flows not already covered by Clerk
- Passwordless or verification triggers
- Invitations
- Search and expensive reports
- AI or metered operations
- Uploads and exports
- Public forms
- Webhook endpoints after signature validation when useful for resource protection

Rate limiting complements authorization and validation; it does not replace them. Return useful retry behavior without exposing internal capacity.

## Upload safety

If uploads are required:

- Require authentication where appropriate.
- Limit file count and size before processing.
- Validate extension, declared type, and actual content signature.
- Generate server-controlled storage keys.
- Prevent path traversal and overwrite.
- Keep untrusted files outside executable/public application paths.
- Strip or handle metadata according to privacy needs.
- Scan risky content with an approved service only when the threat model justifies that dependency.
- Serve downloads with safe content type and disposition.
- Expire abandoned uploads.
- Treat SVG, HTML, archives, documents with macros, and executable formats as high risk.

## SSRF and outbound requests

When the server fetches a user-supplied URL:

- Prefer not to support arbitrary URLs.
- Allowlist schemes and destinations where possible.
- Resolve and block loopback, link-local, private-network, metadata-service, and internal addresses.
- Revalidate redirects and DNS resolution.
- Limit response size, content type, redirects, and timeout.
- Do not attach internal credentials to user-controlled destinations.

## Webhooks

- Verify provider signatures over the correct raw bytes.
- Enforce timestamp tolerance where supported.
- Deduplicate event IDs.
- Make effects idempotent.
- Handle retries and out-of-order delivery.
- Return safe status responses.
- Do not trust a webhook merely because its route is obscure.

## Secrets and logs

- Keep secrets in environment settings, never source control.
- Expose only genuine browser-safe values with `NEXT_PUBLIC_`.
- Redact auth headers, cookies, tokens, connection strings, webhook payload secrets, and personal data.
- Avoid logging complete request/response bodies.
- Use structured minimal logs already supported by the platform; do not add Sentry or another service without approval.
- Rotate exposed secrets immediately and assess historical access.

## Headers and browser policy

Configure and verify policies appropriate to the application:

- Content Security Policy compatible with Next.js, Clerk, and required assets
- `X-Content-Type-Options: nosniff`
- Frame restrictions through CSP `frame-ancestors` or an appropriate legacy header
- Referrer policy
- Permissions policy for unused browser capabilities
- HSTS only when HTTPS is consistently enforced and rollout implications are understood

Start CSP in report-only mode if necessary to discover required sources, then enforce a least-permissive policy. Do not add `unsafe-eval` or broad wildcards merely to silence errors.

## Redirects and URLs

- Use relative redirects for internal navigation where possible.
- Allowlist external redirect destinations.
- Reject protocol-relative and dangerous schemes.
- Build canonical and callback URLs from trusted configuration.
- Keep sensitive values out of URLs because they leak through history, logs, referrers, and screenshots.

## Supply-chain review

Before release:

- Run the package manager's audit command.
- Review critical/high findings; do not apply blind major upgrades.
- Remove unused or abandoned dependencies.
- Commit the lockfile.
- Review new install scripts and surprising transitive packages.
- Run available secret scanning.
- Keep supported Next.js, Clerk, database client, and runtime versions current for security fixes.
- Do not disable checks or use `--ignore-scripts`/audit suppression as a permanent substitute for review.

Do not claim release readiness while any known critical/high vulnerability lacks a verified mitigation.

## Vercel deployment

- Use standard package scripts for development, lint, type checking, build, and start where applicable.
- Avoid a custom server.
- Choose Node.js versus Edge runtime intentionally; verify the database client supports the selected runtime.
- Configure development, preview, and production environment variables separately.
- Use pooled connections for serverless runtime traffic when the provider requires them.
- Use a direct connection for controlled migrations when recommended.
- Prevent previews and staging domains from being indexed.
- Set the canonical production origin explicitly.
- Run migrations as an explicit release step with backup and rollback planning.
- Never run development seeds automatically during deploy.
- Verify auth callback, webhook, and allowed-origin configuration on the final domain.

## Production verification

Before release, verify:

- Clean install from the lockfile
- Type check, lint, and production build
- Required environment validation
- Migration execution against a safe representative database
- Seed execution only in its intended environment
- Signed-out and signed-in flows
- Tenant isolation and unauthorized requests
- Clerk webhook signature rejection and valid event idempotency
- Public metadata and private-route indexing controls
- Core Web Vitals on important routes
- Dependency audit and secret scan
- Security headers and CSP behavior
- Logs contain no secret or personal data
- Vercel preview and production configuration differ where expected

Record commands and actual results. A successful build alone is insufficient evidence.
