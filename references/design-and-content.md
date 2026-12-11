# Design and Content Standard

Read this reference when creating or changing brand direction, navigation, hero sections, marketing pages, responsive layouts, component styling, or public copy.

## Design objective

Create an original SaaS interface with the clarity, confidence, whitespace, friendliness, and product-led polish associated with [Loom's public website](https://www.loom.com/). Treat Loom as a quality benchmark rather than a template.

Do not copy Loom's source, assets, logo, illustrations, screenshots, wording, animations, or complete page arrangements. The finished product must have its own brand identity and information architecture.

## Typography and font licensing

The product owner prefers the font currently used on Loom.com. Because live sites and font stacks change:

1. Inspect the live site's computed `font-family` when implementation begins.
2. Determine whether the exact files and required web usage are legally licensed for this product.
3. Use `next/font/local` only when licensed font files are available.
4. Otherwise use Inter through `next/font/google` or a self-hosted approved copy.
5. Preserve the visual intent with proportions, weight, line height, measure, and hierarchy rather than using an unlicensed font.

A historical third-party reference associated Circular with an older Loom design, but it is neither proof of the current font nor a usage license: https://typ.io/s/1r08

Typography rules:

- Use one primary sans-serif family unless the brand brief requires more.
- Keep body text at least 16px in ordinary contexts with comfortable line height.
- Use responsive sizes with `clamp()` where it improves continuity.
- Keep body lines roughly 45–75 characters where practical.
- Use one `h1` and a logical heading hierarchy.
- Avoid tiny labels, low-contrast gray, excessive tracking, and all-caps paragraphs.
- Load only necessary font weights and subsets.

## Design tokens

Define a small shared system before styling many components:

- Brand, accent, neutral, success, warning, and danger colors
- Text, muted text, surface, raised surface, border, and background colors
- Type families, weights, sizes, line heights, and letter spacing
- Spacing scale
- Content and wide-container widths
- Border radii
- Border treatments
- Shadow levels
- Motion durations and easing
- Breakpoints
- Focus-ring style
- Layering or z-index levels where needed

Use CSS custom properties or the project's established token mechanism. Avoid arbitrary one-off values when a token fits.

Add dark mode only when requested or already supported. A rushed dark mode doubles visual and accessibility states without necessarily helping the product.

## Header and primary navigation

Treat the header as a flagship component.

Required behavior:

- Use semantic `<header>` and `<nav aria-label="Primary">`.
- Link the product logo/name to the home page.
- Use descriptive labels that match destination content.
- Present one dominant primary CTA.
- Show sign-in or account state through Clerk without visible layout jumping.
- Keep top-level options focused. Group secondary destinations only when needed.
- Make sticky behavior deliberate, with a designed scrolled state.
- Keep focus indicators visible.
- Make dropdowns keyboard operable.
- Give the mobile menu an accessible name, correct expanded state, focus management, Escape handling, and background scroll control.
- Avoid hover-only interactions.
- Verify the header at narrow mobile, tablet, laptop, and wide desktop widths.

Do not crowd the navbar with every route. Do not use clever labels that obscure meaning.

## Hero

The hero must answer “What is this, who is it for, and what can I do next?” before introducing decoration.

Include:

1. An optional eyebrow that gives real category context
2. One product-clear `h1`
3. Two or three supporting sentences covering audience, outcome, and differentiator
4. One explicit primary CTA
5. At most one secondary CTA
6. A truthful product visual, demo, or original illustration
7. Real trust evidence only when available
8. A visual transition into the next section

Use this conceptual heading structure:

> [Product/category] that helps [specific audience] achieve [specific outcome].

The heading should normally fit one desktop line and may wrap naturally on smaller screens. Avoid vague phrases such as “Transform your workflow,” “Unlock your potential,” or “The future of work.”

Hero constraints:

- Keep the primary message and CTA above the fold on common laptop displays.
- Do not place essential text inside an image.
- Reserve intrinsic space for the hero visual.
- Optimize the actual LCP candidate.
- Avoid autoplay video; if video is justified, provide a poster, controls, captions, and reduced-data consideration.
- Use motion to clarify state or hierarchy and honor `prefers-reduced-motion`.
- Do not add generic gradients and decorative blobs merely to fill space.

## Public page structure

Every substantial public marketing or content page needs at least 10 meaningful subsections besides the site header and footer. A subsection must answer a distinct question or move the user toward the page's primary outcome. Do not split one shallow idea into multiple blocks to reach the number.

A home page may cover:

1. Hero and value proposition
2. User problem and consequences
3. Product overview
4. Primary outcome or benefit
5. How it works
6. Main feature group
7. Supporting feature group
8. Audience/use cases
9. Security, privacy, or reliability
10. Workflow fit or real integrations
11. Product evidence, demonstration, or genuine proof
12. Frequently asked questions
13. Final CTA

Choose sections that fit the real product. When social proof is unavailable, use a walkthrough, supported comparison, methodology, scenario, or product evidence. Never invent proof.

Exempt focused utility and application pages when extra content would damage the task: sign-in, sign-up, auth callback, legal, error, not-found, checkout, settings forms, and focused dashboards. These still need complete states and polished presentation.

## Content standard

Write complete production copy, not wireframe labels.

- Write for the target customer and their goal.
- State the mechanism behind each claimed outcome.
- Use plain language and define necessary technical terms.
- Make section headings useful when scanned alone.
- Use product-specific examples grounded in actual features.
- Address objections, setup effort, privacy, security, limitations, and pricing when relevant.
- Keep every page original; avoid near-duplicate location or keyword pages.
- Use direct CTA labels such as “Create your workspace” rather than “Get started” when the action is known.
- Proofread spelling, punctuation, product names, routes, button labels, and metadata.

Never publish:

- Lorem ipsum or placeholder copy
- Empty feature cards
- Unsupported superlatives
- Fake testimonials, ratings, logos, awards, metrics, or activity
- Invented customer stories
- Broken or `#` links presented as complete
- Repetitive AI-style filler
- “Coming soon” blocks unless the user requested a roadmap and the state is truthful

When a required fact is missing, ask the owner or record a clear content question. Do not silently fabricate it.

## Component quality

Create components around repeated product semantics, not arbitrary fragments. Prefer a small set of well-designed primitives and compositions:

- Container
- Section
- Button and link variants
- Header and mobile navigation
- Typography styles
- Feature or use-case cards
- Product visual frame
- FAQ disclosure
- CTA section
- Footer
- Skeletons and state panels

Avoid a giant universal component controlled by many booleans. Avoid one-off wrappers whose only purpose is to move a few classes.

## Responsive behavior

Design content priorities, not just breakpoints.

- Start with a narrow layout and enhance space progressively.
- Keep touch targets comfortably usable.
- Prevent horizontal overflow.
- Stack content in a reading order that still makes sense semantically.
- Do not reorder DOM content to achieve a visual alternation.
- Preserve CTA visibility without covering content.
- Use responsive image `sizes` and intentional art direction where needed.
- Test long headings, realistic paragraphs, error messages, and signed-in account labels.

## Motion and interaction

- Use short, subtle transitions for state changes.
- Avoid continuous decorative animation.
- Do not make content depend on scroll-triggered reveals.
- Honor reduced-motion preferences.
- Keep hover effects paired with keyboard focus behavior.
- Give controls immediate pressed, loading, success, and error feedback.
- Preserve layout during transitions.

## Design review questions

Before completing a page, answer:

- Can a new visitor explain the product after reading only the hero?
- Is the primary action unmistakable?
- Do header and hero look custom rather than template-derived?
- Does every section add a distinct piece of value?
- Is every claim truthful and supported?
- Does the page remain coherent without animation?
- Is the mobile composition intentionally designed?
- Are typography, spacing, radii, colors, and motion consistent?
- Does the result evoke Loom's clarity without looking copied?
