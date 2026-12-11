# Discoverability and Accessibility Standard

Read this reference when implementing public routes, content, metadata, structured data, sitemaps, robots behavior, semantic markup, forms, navigation, dialogs, media, or accessibility review.

## Definitions

- **SEO:** Make pages technically crawlable, relevant, trustworthy, and useful to search users.
- **AEO:** Structure direct answers so answer engines can understand and extract them accurately.
- **GEO:** Make product facts and explanations clear, attributable, consistent, and useful to generative systems.

These practices improve information quality. They do not guarantee rankings, citations, or traffic.

## Page intent

Give every public page:

- One primary user/search intent
- One primary conversion action
- A unique title
- A unique meta description
- A clear opening answer
- One logical `h1`
- A coherent sequence of sections
- Contextual internal links
- A useful next step

Avoid creating multiple pages that answer the same intent with slightly changed keywords.

## Next.js metadata

Use the App Router Metadata API and metadata routes where possible.

Every indexable page needs:

- Accurate title
- Specific meta description
- Canonical URL
- Appropriate robots directive
- Open Graph title, description, URL, type, and image
- Social image dimensions and meaningful alternative text when supported
- Stable public URL based on the configured canonical origin

Use metadata templates for brand consistency while keeping each page's main title and description unique. Do not put unsupported claims in metadata.

At site level provide:

- `app/robots.ts` or equivalent
- `app/sitemap.ts` or equivalent
- Branded metadata defaults
- Useful not-found behavior
- Redirects for intentionally moved URLs
- Correct host/protocol canonicalization

Keep sign-in, sign-up, auth callbacks, account areas, private dashboards, preview deployments, and staging pages out of search indexes.

## Crawlability and rendering

- Server-render core page content.
- Do not require interaction to reveal the only copy that explains a page.
- Use real anchor links for navigation.
- Return correct HTTP statuses.
- Avoid accidental soft 404 pages.
- Keep canonical URLs self-referential unless intentional consolidation applies.
- Do not block assets needed to understand rendered pages.
- Prevent infinite crawl spaces from filters and query parameters.
- Keep public content available without authentication when it is meant to rank.

## AEO and GEO writing

- Answer the page's main question near the beginning.
- Use descriptive headings that state the topic or question.
- Include concise definitions, steps, criteria, comparisons, examples, limitations, and FAQs where they help.
- Keep product facts consistent across copy, metadata, schema, documentation, and pricing.
- Identify the organization, product, author, publication date, and update date accurately where relevant.
- Cite authoritative external sources for factual claims that require support.
- Show first-hand product knowledge through accurate screenshots, workflows, and examples.
- Use semantic HTML so a section remains understandable when extracted.
- Write for people first. Avoid repetitive keyword variations.
- Update or remove stale content.

Do not use hidden text, doorway pages, programmatic thin pages, mass-generated near-duplicates, or content written only to manipulate answer systems.

## Structured data

Add JSON-LD only when the schema type matches visible page content. Potential types include:

- `Organization`
- `WebSite`
- `SoftwareApplication`
- `Product`
- `Article`
- `BreadcrumbList`
- `FAQPage`

Rules:

- Match names, descriptions, prices, ratings, authors, dates, and FAQs to visible truthful content.
- Never invent ratings or reviews for schema.
- Do not mark hidden or nonexistent FAQs.
- Use stable canonical URLs and identifiers.
- Validate syntax and eligible fields.
- Keep server-rendered JSON safe from script termination and injection.
- Treat structured data as a machine-readable representation, not a separate marketing channel.

## Internal links

- Use descriptive link text that makes sense out of context.
- Link related pages where the relationship helps users.
- Ensure important public pages have an internal path from navigation or relevant content.
- Avoid excessive repeated links.
- Do not use “click here” as the only label.
- Keep breadcrumbs consistent with site hierarchy where they are useful.
- Check for dead links and placeholder `#` URLs.

## Content credibility

- Make authorship and organizational identity clear.
- Publish real contact and policy information when appropriate.
- Explain data handling and security without overstating certifications.
- Include dates only when meaningful and keep them accurate.
- Distinguish product capability from roadmap intent.
- Use genuine examples and evidence.
- Never fabricate customer logos, usage numbers, awards, reviews, or benchmark results.

## WCAG 2.2 AA baseline

Meet WCAG 2.2 AA across public and authenticated experiences.

### Structure and landmarks

- Use semantic HTML before ARIA.
- Include meaningful `header`, `nav`, `main`, `aside`, and `footer` landmarks as appropriate.
- Give repeated navigation landmarks unique labels.
- Provide a skip-to-main-content link.
- Keep one logical heading hierarchy.
- Preserve a sensible DOM reading order.

### Keyboard and focus

- Make every action reachable and operable by keyboard.
- Use native buttons for actions and anchors for navigation.
- Keep focus indicators visible with sufficient contrast.
- Do not trap focus except inside an intentionally modal surface.
- Move and restore focus when dialogs and mobile menus open/close.
- Support Escape where users expect dismissal.
- Avoid positive `tabindex` values.
- Make sticky content and overlays avoid obscuring focused controls.

### Forms

- Give every field a programmatically associated visible label.
- Connect help text and errors using appropriate descriptions.
- Mark required fields clearly without relying on color.
- Preserve entered values after recoverable validation errors.
- Place an error summary or focus strategy where a long form needs it.
- Use suitable `autocomplete`, input type, and input mode.
- Explain constraints before submission.
- Do not disable paste into credential or verification fields without a security reason.

### Color and typography

- Meet AA contrast for text, controls, focus indicators, and meaningful graphics.
- Do not communicate state by color alone.
- Support browser zoom and text resizing without clipping or loss.
- Keep line height and spacing readable.
- Avoid justified body text and overly long measures.
- Check disabled states for understandable affordance without presenting inaccessible critical information.

### Images and icons

- Give informative images concise, meaningful alt text.
- Use `alt=""` for decorative images.
- Do not repeat nearby captions in alt text.
- Label icon-only controls with accessible names.
- Avoid putting important prose in images.
- Treat screenshots as complex images and provide nearby explanation when necessary.

### Media and motion

- Caption meaningful prerecorded video.
- Provide transcripts where the content benefits from them.
- Give users controls for playback and sound.
- Avoid autoplay with audio.
- Honor `prefers-reduced-motion`.
- Avoid flashing content.
- Do not make access to information depend on animation or fine pointer movement.

### Dynamic state

- Announce important async results with restrained live regions.
- Set `aria-busy` or a status message where loading context needs it.
- Keep decorative skeleton shapes hidden from assistive technology.
- Preserve focus after async updates unless a deliberate transition requires movement.
- Provide distinct loading, empty, error, unauthorized, and offline states where relevant.

### Touch and responsive use

- Provide comfortably sized targets and adequate spacing.
- Avoid interactions that require hover.
- Support portrait/landscape unless the product intrinsically needs one orientation.
- Prevent two-dimensional scrolling for ordinary page content.
- Test at narrow widths and high zoom.

## FAQ quality

Use FAQs only for real questions not already answered clearly elsewhere. Each answer should be complete enough to stand alone. Avoid dozens of keyword-shaped questions. If using `FAQPage` structured data, ensure every question and answer is visible and identical in meaning.

## Review procedure

For every important page:

1. Inspect rendered headings, landmarks, link names, labels, and alternative text.
2. Navigate the full page with a keyboard.
3. Test mobile menu, disclosures, dialogs, errors, and route transitions.
4. Check contrast and reduced-motion behavior.
5. Confirm metadata, canonical URL, robots behavior, and sitemap status.
6. Validate relevant JSON-LD against visible content.
7. Review copy for direct answers, factual support, duplication, and unsupported claims.
8. Confirm private/utility routes are not indexed.

Automated accessibility and SEO tools find only part of the problem. Pair them with keyboard, screen-reader-informed, content, and rendered-page review.
