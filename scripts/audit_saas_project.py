#!/usr/bin/env python3
"""Run deterministic baseline checks for a Next.js SaaS project.

This script intentionally uses only Python's standard library. It checks files and
configuration signals; it does not prove security, accessibility, performance, or
content quality.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence


IGNORED_DIRECTORIES = {
    ".git",
    ".next",
    ".turbo",
    ".vercel",
    "coverage",
    "dist",
    "node_modules",
    "out",
}

CODE_SUFFIXES = {".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".sql"}
POSTGRES_PACKAGES = {"pg", "postgres", "@neondatabase/serverless"}
REQUIRED_ENV_KEYS = {
    "NEXT_PUBLIC_APP_URL",
    "NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY",
    "CLERK_SECRET_KEY",
    "DATABASE_URL",
}


@dataclass(frozen=True)
class Finding:
    level: str
    code: str
    message: str
    path: str | None = None


class Audit:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.findings: list[Finding] = []

    def add(
        self, level: str, code: str, message: str, path: Path | str | None = None
    ) -> None:
        relative_path: str | None = None
        if path is not None:
            candidate = Path(path)
            try:
                relative_path = str(candidate.resolve().relative_to(self.root.resolve()))
            except (OSError, ValueError):
                relative_path = str(path)
        self.findings.append(Finding(level, code, message, relative_path))

    def pass_(self, code: str, message: str, path: Path | str | None = None) -> None:
        self.add("PASS", code, message, path)

    def warn(self, code: str, message: str, path: Path | str | None = None) -> None:
        self.add("WARN", code, message, path)

    def fail(self, code: str, message: str, path: Path | str | None = None) -> None:
        self.add("FAIL", code, message, path)

    def info(self, code: str, message: str, path: Path | str | None = None) -> None:
        self.add("INFO", code, message, path)


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit a Next.js SaaS project against deterministic skill checks."
    )
    parser.add_argument(
        "project_root",
        nargs="?",
        default=".",
        help="Project root to audit (default: current directory)",
    )
    parser.add_argument(
        "--json", action="store_true", dest="as_json", help="Emit JSON output"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return a nonzero status when warnings are present",
    )
    return parser.parse_args(argv)


def read_text(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def load_json(path: Path) -> dict | None:
    text = read_text(path)
    if text is None:
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, dict) else None


def existing_app_dir(root: Path) -> Path | None:
    for candidate in (root / "app", root / "src" / "app"):
        if candidate.is_dir():
            return candidate
    return None


def walk_code_files(root: Path) -> Iterable[Path]:
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in CODE_SUFFIXES:
            continue
        if any(part in IGNORED_DIRECTORIES for part in path.parts):
            continue
        yield path


def parse_env_keys(path: Path) -> set[str]:
    text = read_text(path) or ""
    keys: set[str] = set()
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key = stripped.split("=", 1)[0].strip()
        if re.fullmatch(r"[A-Z][A-Z0-9_]*", key):
            keys.add(key)
    return keys


def check_package(audit: Audit) -> None:
    package_path = audit.root / "package.json"
    if not package_path.is_file():
        audit.fail("package.missing", "package.json is missing from the project root.")
        return

    package = load_json(package_path)
    if package is None:
        audit.fail("package.invalid", "package.json is not valid JSON.", package_path)
        return

    audit.pass_("package.present", "Found a valid package.json.", package_path)
    dependencies: dict[str, str] = {}
    for key in ("dependencies", "devDependencies"):
        value = package.get(key, {})
        if isinstance(value, dict):
            dependencies.update({str(name): str(version) for name, version in value.items()})

    for dependency in ("next", "react", "react-dom"):
        if dependency in dependencies:
            audit.pass_(
                f"dependency.{dependency}", f"Found required dependency: {dependency}."
            )
        else:
            audit.fail(
                f"dependency.{dependency}.missing",
                f"Required Next.js dependency is missing: {dependency}.",
                package_path,
            )

    if "@clerk/nextjs" in dependencies:
        audit.pass_("dependency.clerk", "Found Clerk's Next.js integration.")
    else:
        audit.fail(
            "dependency.clerk.missing",
            "@clerk/nextjs is missing; this skill requires Clerk authentication.",
            package_path,
        )

    postgres_clients = sorted(POSTGRES_PACKAGES.intersection(dependencies))
    if postgres_clients:
        audit.pass_(
            "dependency.postgres",
            "Found PostgreSQL client: " + ", ".join(postgres_clients) + ".",
        )
    else:
        audit.warn(
            "dependency.postgres.missing",
            "No minimal PostgreSQL client was detected (pg, postgres, or @neondatabase/serverless). Confirm how the app connects to PostgreSQL.",
            package_path,
        )

    scripts = package.get("scripts", {})
    scripts = scripts if isinstance(scripts, dict) else {}
    for script_name in ("build", "lint"):
        if script_name in scripts:
            audit.pass_(
                f"script.{script_name}", f"Found package script: {script_name}."
            )
        else:
            audit.warn(
                f"script.{script_name}.missing",
                f"No '{script_name}' package script was found.",
                package_path,
            )

    if any(name in scripts for name in ("typecheck", "type-check", "check-types")):
        audit.pass_("script.types", "Found a dedicated type-check package script.")
    else:
        audit.warn(
            "script.types.missing",
            "No dedicated type-check script was detected. Add one or document how types are checked.",
            package_path,
        )

    if "workspaces" in package:
        audit.warn(
            "architecture.workspaces",
            "package.json declares workspaces; verify that a monorepo is necessary and approved.",
            package_path,
        )


def check_typescript(audit: Audit) -> None:
    path = audit.root / "tsconfig.json"
    if not path.is_file():
        audit.fail("typescript.missing", "tsconfig.json is missing.")
        return
    config = load_json(path)
    if config is None:
        audit.fail("typescript.invalid", "tsconfig.json is not valid JSON.", path)
        return
    compiler_options = config.get("compilerOptions", {})
    strict = compiler_options.get("strict") if isinstance(compiler_options, dict) else None
    if strict is True:
        audit.pass_("typescript.strict", "TypeScript strict mode is enabled.", path)
    else:
        audit.fail(
            "typescript.strict.disabled",
            "Set compilerOptions.strict to true.",
            path,
        )


def check_structure(audit: Audit) -> Path | None:
    app_dir = existing_app_dir(audit.root)
    if app_dir is None:
        audit.fail(
            "next.app-router.missing",
            "No app/ or src/app/ directory was found for the Next.js App Router.",
        )
    else:
        audit.pass_("next.app-router", "Found a Next.js App Router directory.", app_dir)

    readme = audit.root / "README.md"
    if readme.is_file():
        audit.pass_("docs.readme", "Found project setup documentation.", readme)
    else:
        audit.warn("docs.readme.missing", "README.md is missing.")

    return app_dir


def check_database_files(audit: Audit) -> None:
    migrations_dir = audit.root / "db" / "migrations"
    seeds_dir = audit.root / "db" / "seeds"

    migration_files = sorted(migrations_dir.glob("*.sql")) if migrations_dir.is_dir() else []
    seed_files = sorted(seeds_dir.glob("*.sql")) if seeds_dir.is_dir() else []

    if migration_files:
        audit.pass_(
            "database.migrations",
            f"Found {len(migration_files)} PostgreSQL migration file(s).",
            migrations_dir,
        )
    else:
        audit.fail(
            "database.migrations.missing",
            "Add ordered plain SQL files under db/migrations/.",
            migrations_dir,
        )

    if seed_files:
        audit.pass_(
            "database.seeds",
            f"Found {len(seed_files)} separate PostgreSQL seed file(s).",
            seeds_dir,
        )
    else:
        audit.fail(
            "database.seeds.missing",
            "Add separate plain SQL seed files under db/seeds/.",
            seeds_dir,
        )

    for path in migration_files + seed_files:
        text = read_text(path)
        if text is None:
            audit.warn("database.sql.unreadable", "Could not read SQL file.", path)
            continue
        if not text.strip():
            audit.fail("database.sql.empty", "SQL file is empty.", path)
        if re.search(r"\b(DROP\s+DATABASE|DROP\s+SCHEMA\s+public)\b", text, re.I):
            audit.fail(
                "database.sql.destructive",
                "SQL contains a broad destructive operation; review and isolate it.",
                path,
            )


def check_environment(audit: Audit) -> None:
    path = audit.root / ".env.example"
    if not path.is_file():
        audit.fail("env.example.missing", ".env.example is missing.")
        return

    keys = parse_env_keys(path)
    missing = sorted(REQUIRED_ENV_KEYS - keys)
    if missing:
        audit.fail(
            "env.example.keys",
            "Missing required environment variable names: " + ", ".join(missing) + ".",
            path,
        )
    else:
        audit.pass_(
            "env.example.keys",
            "Environment template includes canonical URL, Clerk, and PostgreSQL keys.",
            path,
        )

    text = read_text(path) or ""
    suspicious_value = re.compile(
        r"(?im)^[A-Z][A-Z0-9_]*\s*=\s*(?:sk_(?:test|live)_[A-Za-z0-9_-]{12,}|postgres(?:ql)?://[^\s]+:[^\s]+@)"
    )
    if suspicious_value.search(text):
        audit.fail(
            "env.example.secret",
            "The environment template appears to contain a real secret or credentialed database URL.",
            path,
        )

    gitignore = audit.root / ".gitignore"
    if not gitignore.is_file():
        audit.fail("gitignore.missing", ".gitignore is missing.")
        return

    ignored = read_text(gitignore) or ""
    env_ignore_pattern = re.compile(
        r"(?m)^\s*(?:\.env\*|\.env\.\*|\.env|\.env\.local)\s*$"
    )
    if env_ignore_pattern.search(ignored):
        audit.pass_("gitignore.env", "Git ignore rules cover environment files.", gitignore)
    else:
        audit.warn(
            "gitignore.env.missing",
            "Confirm .gitignore excludes populated .env variants without excluding .env.example.",
            gitignore,
        )


def check_discoverability(audit: Audit, app_dir: Path | None) -> None:
    if app_dir is None:
        return

    def any_file(stems: Sequence[str]) -> bool:
        return any(
            (app_dir / f"{stem}{suffix}").is_file()
            for stem in stems
            for suffix in (".ts", ".tsx", ".js", ".jsx", ".xml", ".txt")
        )

    if any_file(("robots",)):
        audit.pass_("seo.robots", "Found a robots metadata route.")
    else:
        audit.warn("seo.robots.missing", "No app-level robots metadata route was found.")

    if any_file(("sitemap",)):
        audit.pass_("seo.sitemap", "Found a sitemap metadata route.")
    else:
        audit.warn("seo.sitemap.missing", "No app-level sitemap metadata route was found.")

    layouts = [path for path in app_dir.rglob("layout.*") if path.suffix in CODE_SUFFIXES]
    metadata_signal = False
    for path in layouts:
        text = read_text(path) or ""
        if re.search(r"\b(metadata|generateMetadata)\b", text):
            metadata_signal = True
            break
    if metadata_signal:
        audit.pass_("seo.metadata", "Found a metadata export or generator in a layout.")
    else:
        audit.warn(
            "seo.metadata.missing",
            "No metadata export/generator was detected in App Router layouts.",
        )


def check_loading_states(audit: Audit, app_dir: Path | None) -> None:
    if app_dir is None:
        return
    loading_files = [
        path
        for path in app_dir.rglob("loading.*")
        if path.suffix in {".js", ".jsx", ".ts", ".tsx"}
    ]
    code_text = "\n".join(read_text(path) or "" for path in walk_code_files(audit.root))
    skeleton_signal = bool(re.search(r"\bSkeleton\b|animate-pulse|aria-busy", code_text))
    if loading_files or skeleton_signal:
        audit.pass_(
            "loading.states",
            "Found route loading UI or a skeleton/loading-state signal.",
        )
    else:
        audit.warn(
            "loading.states.missing",
            "No route loading file or skeleton signal was detected. Confirm delayed content has appropriate loading states.",
        )


def check_code_risks(audit: Audit) -> None:
    patterns = [
        (
            "security.eval",
            "FAIL",
            re.compile(r"\beval\s*\(|\bnew\s+Function\s*\("),
            "Dynamic code execution was detected; remove it unless it is strictly required and independently reviewed.",
        ),
        (
            "security.unsafe-html",
            "WARN",
            re.compile(r"dangerouslySetInnerHTML"),
            "Unsafe HTML rendering was detected; verify an allowlist-based sanitization boundary.",
        ),
        (
            "security.sql-interpolation",
            "FAIL",
            re.compile(r"(?:query|execute)\s*\(\s*`[\s\S]{0,2000}\$\{"),
            "A database query appears to interpolate a value into SQL; use parameter placeholders.",
        ),
        (
            "security.public-secret",
            "FAIL",
            re.compile(r"NEXT_PUBLIC_[A-Z0-9_]*(?:SECRET|TOKEN|DATABASE|PRIVATE_KEY)"),
            "A potentially sensitive value is named with NEXT_PUBLIC_ and may enter the browser bundle.",
        ),
        (
            "security.hardcoded-secret",
            "FAIL",
            re.compile(r"\bsk_(?:test|live)_[A-Za-z0-9_-]{12,}"),
            "A hardcoded secret-like token was detected.",
        ),
        (
            "quality.console-log",
            "WARN",
            re.compile(r"\bconsole\.log\s*\("),
            "console.log was detected; verify it does not leak data or remain as debugging output.",
        ),
    ]

    seen: set[tuple[str, str]] = set()
    for path in walk_code_files(audit.root):
        text = read_text(path)
        if text is None:
            continue
        for code, level, pattern, message in patterns:
            if pattern.search(text) and (code, str(path)) not in seen:
                audit.add(level, code, message, path)
                seen.add((code, str(path)))

    audit.info(
        "security.manual-review",
        "Manual review is still required for authorization/IDOR, CSRF, SQL parameterization, SSRF, uploads, webhooks, caching, headers/CSP, logs, and dependency findings.",
    )
    audit.info(
        "content.manual-review",
        "Manually verify the one-line product heading, 10 substantive sections on public pages, truthful copy, Loom-inspired originality, and absence of fabricated proof.",
    )
    audit.info(
        "quality.manual-review",
        "Run the production build and perform responsive, keyboard, accessibility, Core Web Vitals, Clerk-state, database-execution, and Vercel configuration checks.",
    )


def summarize(findings: Sequence[Finding]) -> dict[str, int]:
    levels = ("PASS", "WARN", "FAIL", "INFO")
    return {level.lower(): sum(item.level == level for item in findings) for level in levels}


def print_human(root: Path, findings: Sequence[Finding], summary: dict[str, int]) -> None:
    print(f"SaaS project audit: {root}")
    print("=" * 72)
    for item in findings:
        location = f" [{item.path}]" if item.path else ""
        print(f"{item.level:4} {item.code}: {item.message}{location}")
    print("-" * 72)
    print(
        "Summary: "
        f"{summary['pass']} passed, {summary['warn']} warnings, "
        f"{summary['fail']} failures, {summary['info']} informational notes"
    )


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    root = Path(args.project_root).expanduser().resolve()

    if not root.is_dir():
        message = f"Project root is not a directory: {root}"
        if args.as_json:
            print(json.dumps({"error": message}, indent=2))
        else:
            print(message, file=sys.stderr)
        return 2

    audit = Audit(root)
    check_package(audit)
    check_typescript(audit)
    app_dir = check_structure(audit)
    check_database_files(audit)
    check_environment(audit)
    check_discoverability(audit, app_dir)
    check_loading_states(audit, app_dir)
    check_code_risks(audit)

    summary = summarize(audit.findings)
    if args.as_json:
        payload = {
            "project_root": str(root),
            "summary": summary,
            "findings": [asdict(item) for item in audit.findings],
            "disclaimer": (
                "Deterministic baseline only; manual security, accessibility, "
                "performance, content, database, and deployment review remains required."
            ),
        }
        print(json.dumps(payload, indent=2))
    else:
        print_human(root, audit.findings, summary)

    if summary["fail"]:
        return 1
    if args.strict and summary["warn"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
