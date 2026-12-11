-- 001_seed.sql
-- Purpose: Deterministic LOCAL/DEVELOPMENT seed data for migration-template.sql.
-- Do not run this file automatically in production.
-- Replace or remove demo data when adapting the template to the real product.

BEGIN;

INSERT INTO app_users (clerk_user_id, email, display_name)
VALUES ('seed_user_local', 'local-seed@example.invalid', 'Local Seed User')
ON CONFLICT (clerk_user_id) DO UPDATE
SET
    email = EXCLUDED.email,
    display_name = EXCLUDED.display_name,
    updated_at = now();

INSERT INTO workspaces (name, slug, created_by_clerk_user_id)
VALUES ('Local Demo Workspace', 'local-demo-workspace', 'seed_user_local')
ON CONFLICT (slug) DO UPDATE
SET
    name = EXCLUDED.name,
    updated_at = now();

INSERT INTO workspace_memberships (workspace_id, clerk_user_id, role)
SELECT id, 'seed_user_local', 'owner'
FROM workspaces
WHERE slug = 'local-demo-workspace'
ON CONFLICT (workspace_id, clerk_user_id) DO UPDATE
SET role = EXCLUDED.role;

COMMIT;
