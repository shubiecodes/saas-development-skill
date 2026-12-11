# Architecture and Data Standard

Read this reference when scaffolding a project, changing application structure, adding Clerk, designing PostgreSQL tables, writing data access, adding migrations/seeds, or configuring environment variables.

## Required stack

Use:

- Next.js App Router
- TypeScript with `strict: true`
- React Server Components by default
- Clerk's official Next.js integration
- PostgreSQL
- Vercel-compatible runtime and build behavior
- The repository's existing minimal styling approach, or CSS Modules/global CSS when starting fresh

Choose current stable, mutually compatible versions when creating a new application. Follow the installed version's official API when changing an existing project. Do not upgrade unrelated major versions unless the task requires it.

## One-folder application

Keep one self-contained deployable project:

```text
project-root/
├── app/                    # or src/app if the project already uses src
├── components/
├── lib/
├── public/
├── db/
│   ├── migrations/
│   │   └── 001_initial.sql
│   └── seeds/
│       └── 001_seed.sql
├── .env.example
├── .gitignore
├── next.config.ts
├── package.json
├── tsconfig.json
└── README.md
```

Do not introduce a monorepo, package workspace, separate API service, microservices, Docker, infrastructure repository, or worker service without a verified need and user approval.

## Server and client boundaries

Use Server Components for content, data reads, and layouts unless interactivity requires a Client Component.

- Keep `"use client"` at the smallest practical boundary.
- Never import server secrets or database clients into Client Components.
- Pass only fields the browser needs.
- Avoid serializing full database rows.
- Use Server Actions or route handlers according to the project's established pattern and the operation's caching/security needs.
- Revalidate or invalidate cached data deliberately after writes.
- Prevent private data from entering shared caches or static output.
- Do not use global state for state that belongs to one component or route.

## Clerk authentication

Use Clerk as the single identity provider.

Implementation rules:

- Use the official `@clerk/nextjs` package.
- Use the middleware/proxy mechanism recommended by the installed Clerk and Next.js versions.
- Keep publishable and secret keys in environment variables.
- Render the root provider at the appropriate application boundary.
- Protect private routes on the server.
- Authenticate again inside sensitive data operations; route protection alone is insufficient.
- Derive the Clerk user ID from a verified server session.
- Map a Clerk user to an application row only when application data requires it.
- Define how user deletion affects application data.
- Handle expired and missing sessions without leaking account state.
- Avoid sensitive details in redirects, query strings, and logs.

Authentication answers who the caller is. Authorization determines what that identity can do.

## Authorization and multitenancy

For every protected operation, define:

1. Who may call it
2. Which tenant/workspace it belongs to
3. How tenant membership is proven
4. Which role or ownership rule applies
5. Which fields may be read or changed
6. What happens when the record does not exist or is unauthorized

Never trust `userId`, `organizationId`, `workspaceId`, `role`, `ownerId`, price, plan, or permissions supplied by the browser. Resolve and verify them server-side. Use non-enumerable public identifiers where appropriate, but do not treat opaque IDs as authorization.

## Webhooks

For Clerk or any approved provider webhook:

- Read the raw request body as required by the signature scheme.
- Verify the signature before parsing trusted event data.
- Reject missing, stale, or invalid signatures.
- Store or otherwise enforce event idempotency.
- Make processing safe to retry.
- Handle events arriving out of order when the provider allows it.
- Return the provider's expected status without exposing internal failures.
- Do not log full payloads containing unnecessary personal data.

## PostgreSQL schema design

Model actual domain rules in the database where practical.

- Choose stable primary keys.
- Define foreign keys and deletion behavior deliberately.
- Mark required values `NOT NULL`.
- Add unique constraints for true business uniqueness.
- Add `CHECK` constraints for bounded values and invariants.
- Use explicit defaults.
- Use `timestamptz` for real-world timestamps.
- Store `created_at` and `updated_at` when the product uses them.
- Add indexes for real filters, joins, ordering, uniqueness, and foreign-key access patterns.
- Avoid speculative indexes; writes and storage also have a cost.
- Keep sensitive data collection to the minimum product need.
- Do not store raw provider secrets or payment details.

Use database transactions for multi-step changes that must succeed or fail together.

## Migrations

Store migrations as ordered plain SQL:

```text
db/migrations/001_initial.sql
db/migrations/002_add_projects.sql
db/migrations/003_add_project_status.sql
```

Rules:

- Make each file directly executable by `psql` or a managed provider console.
- Begin with a comment explaining purpose, assumptions, and rollback risk.
- Use `BEGIN`/`COMMIT` when all statements support transactional execution.
- Stop on errors in documented CLI commands with `-v ON_ERROR_STOP=1`.
- Never rewrite a migration after it may have been applied. Add a new migration.
- Use `IF EXISTS`/`IF NOT EXISTS` only when idempotency is intentional and cannot conceal drift.
- Separate destructive backfills and table rewrites when that lowers deployment risk.
- Add columns in backward-compatible phases when old and new application versions may overlap.
- Document backup and rollback expectations for risky changes.
- Do not embed real user data or secrets.

Document commands:

```bash
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f db/migrations/001_initial.sql
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f db/seeds/001_seed.sql
```

For providers that require pooled runtime connections, use `DATABASE_URL` at runtime and `DIRECT_DATABASE_URL` for controlled migrations.

## Seed data

Keep seeds separate from migrations.

- Make required reference seeds deterministic.
- Use conflict handling when reruns should be safe.
- Separate optional local/demo data from production reference data when both exist.
- Label local-only records clearly.
- Do not create real-looking customers, testimonials, credentials, or production personal data.
- Never run development seeds automatically on every deploy.
- Do not make application startup depend on optional seed data.

## Query safety

- Use parameter placeholders through the selected PostgreSQL client.
- Never concatenate untrusted values into SQL.
- Allowlist identifiers if dynamic table/column/order selection is genuinely required; parameters do not represent identifiers.
- Keep database access server-only.
- Use a deployed database role with only required privileges.
- Set reasonable query timeouts where supported.
- Paginate unbounded collections.
- Avoid N+1 query patterns.
- Select only needed columns.
- Treat database errors as internal details and map them to safe application messages.

An ORM is not part of the default stack. Add one only with user approval and a concrete productivity or correctness reason. Even when an ORM is approved, keep the required plain SQL migration and seed files directly executable.

## Input validation

Validate at every server trust boundary:

- Request bodies
- URL and query parameters
- Form values
- Headers used by application logic
- Webhook events after signature verification
- File metadata and content
- Data returned by untrusted external APIs

Normalize before validation when appropriate. Reject unknown fields for sensitive mutations. Validate lengths and counts before expensive work. Return field-level errors without exposing internals.

## Environment variables

Commit `.env.example`, never a populated secret file. Base it on [the included template](../assets/env.example).

Required practices:

- Add `.env`, `.env.local`, `.env.production`, and equivalent secret variants to `.gitignore`.
- Prefix a variable `NEXT_PUBLIC_` only when the browser must read it.
- Validate required server variables early with clear messages.
- Never print full connection strings, tokens, provider payloads, or secrets.
- Document source, purpose, and required environments for each variable.
- Configure preview and production secrets separately in Vercel.
- Rotate any value accidentally committed and remove it from history according to the repository's incident procedure.

## Dependency policy

Before adding a package:

- Search the existing project for an equivalent.
- Check whether the platform already solves the problem.
- Confirm maintenance, compatibility, licensing, and bundle/runtime impact.
- Consider transitive dependencies and install scripts.
- Add the package with the repository's package manager and keep the lockfile updated.
- Remove it if the feature no longer uses it.

Avoid default additions such as global state libraries, utility suites, icon packs, component frameworks, analytics, error trackers, queues, CMSs, and background workers. Add only what the current feature needs.

## README setup contract

Document:

- Supported Node.js and package-manager versions
- Install command
- Environment variables
- Local development command
- Type-check, lint, and build commands
- Migration order and direct commands
- Seed command and environment warning
- Clerk setup and webhook route when used
- Vercel deployment steps
- Runtime versus direct database URLs
- Known setup limitations

Never require the reader to infer a command from package internals.
