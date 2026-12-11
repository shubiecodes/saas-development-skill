-- 001_initial.sql
-- Purpose: Baseline PostgreSQL schema for a Clerk-authenticated SaaS.
-- Adapt table names and domain columns before first application.
-- Rollback: Drop membership indexes, workspace_memberships, workspaces, then
-- app_users. Take a backup before applying destructive changes in production.

BEGIN;

CREATE TABLE IF NOT EXISTS app_users (
    clerk_user_id text PRIMARY KEY,
    email text,
    display_name text,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT app_users_email_not_blank
        CHECK (email IS NULL OR length(btrim(email)) > 0),
    CONSTRAINT app_users_display_name_not_blank
        CHECK (display_name IS NULL OR length(btrim(display_name)) > 0)
);

CREATE UNIQUE INDEX IF NOT EXISTS app_users_email_unique_ci
    ON app_users (lower(email))
    WHERE email IS NOT NULL;

CREATE TABLE IF NOT EXISTS workspaces (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    slug text NOT NULL,
    created_by_clerk_user_id text NOT NULL
        REFERENCES app_users (clerk_user_id) ON DELETE RESTRICT,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT workspaces_name_not_blank CHECK (length(btrim(name)) > 0),
    CONSTRAINT workspaces_slug_format
        CHECK (slug ~ '^[a-z0-9]+(?:-[a-z0-9]+)*$')
);

CREATE UNIQUE INDEX IF NOT EXISTS workspaces_slug_unique
    ON workspaces (slug);

CREATE TABLE IF NOT EXISTS workspace_memberships (
    workspace_id bigint NOT NULL
        REFERENCES workspaces (id) ON DELETE CASCADE,
    clerk_user_id text NOT NULL
        REFERENCES app_users (clerk_user_id) ON DELETE CASCADE,
    role text NOT NULL DEFAULT 'member',
    created_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (workspace_id, clerk_user_id),
    CONSTRAINT workspace_memberships_role
        CHECK (role IN ('owner', 'admin', 'member'))
);

CREATE INDEX IF NOT EXISTS workspace_memberships_user_lookup
    ON workspace_memberships (clerk_user_id, workspace_id);

COMMIT;
