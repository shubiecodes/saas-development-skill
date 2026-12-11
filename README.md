# SaaS Development Agent Skill

A portable Agent Skill for building, improving, and auditing production-oriented SaaS applications with:

- Next.js App Router and strict TypeScript
- Clerk authentication
- PostgreSQL with directly executable migrations and seeds
- Vercel deployment
- Loom-inspired visual quality with independent branding
- Substantive product content
- SEO, AEO, and GEO readiness
- WCAG 2.2 AA accessibility
- Core Web Vitals and skeleton loading states
- Server-side security and dependency review
- Minimal tooling and dependencies

The skill follows the open [Agent Skills specification](https://agentskills.io/specification) and is compatible with Claude Code's skill system.

## Package contents

```text
saas-development/
├── SKILL.md
├── README.md
├── references/
│   ├── design-and-content.md
│   ├── architecture-and-data.md
│   ├── discoverability-and-accessibility.md
│   ├── performance-security-deployment.md
│   └── definition-of-done.md
├── assets/
│   ├── project-brief-template.md
│   ├── env.example
│   ├── migration-template.sql
│   └── seed-template.sql
├── scripts/
│   └── audit_saas_project.py
└── evals/
    └── evals.json
```

## Install in Claude Code

### Personal installation

Make the skill available across local projects:

```bash
mkdir -p ~/.claude/skills
cp -R saas-development ~/.claude/skills/saas-development
```

Restart Claude Code if it is already running. Invoke the skill directly with:

```text
/saas-development
```

Claude can also activate it automatically for matching SaaS development tasks.

### Project installation

Commit the skill for everyone working in one repository:

```bash
mkdir -p .claude/skills
cp -R saas-development .claude/skills/saas-development
```

The final path must be:

```text
.claude/skills/saas-development/SKILL.md
```

### Claude.ai or another Agent Skills client

Upload the complete `saas-development` directory or its ZIP archive. Keep `SKILL.md` at the root of the skill directory. Client installation details vary, but the package uses standard frontmatter and relative references.

## Example prompts

```text
Build a polished SaaS landing page for an AI meeting-notes product. Use the SaaS development skill and explain the product clearly in one line.
```

```text
Add Clerk authentication, a protected dashboard, PostgreSQL migrations, and a separate seed file to this Next.js app. Keep the architecture minimal.
```

```text
Audit this SaaS before Vercel deployment for content quality, SEO/AEO/GEO, accessibility, performance, database safety, and security. Fix verified issues without unrelated refactoring.
```

## Run the project audit

The audit script uses only the Python standard library:

```bash
python3 scripts/audit_saas_project.py /path/to/project
```

Options:

```text
--json     Emit machine-readable JSON
--strict   Treat warnings as a failing exit status
```

The script checks structure and common configuration signals. It does not replace browser testing, database execution, dependency auditing, authorization review, accessibility testing, performance measurement, or professional security review.

## Validate the skill package

Install or run the official `skills-ref` package, whose CLI executable is `agentskills`:

```bash
uvx --from skills-ref agentskills validate ./saas-development
```

If installed persistently, run `agentskills validate ./saas-development`.

The validator checks skill frontmatter and naming conventions. Evaluation prompts live in `evals/evals.json` and follow the official Agent Skills evaluation format.

## Source material

This skill was derived from `AI_DEVELOPMENT_GUIDE.md` and reorganized for progressive disclosure. The main file contains workflow instructions; detailed standards load from focused reference files only when needed.

External format references:

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [Anthropic skill authoring practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Agent Skills evaluation guidance](https://agentskills.io/skill-creation/evaluating-skills)

Content from these sources was rephrased for compliance with licensing restrictions.
