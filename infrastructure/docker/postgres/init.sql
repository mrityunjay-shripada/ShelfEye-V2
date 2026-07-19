-- ShelfEye V2 – PostgreSQL initialization
-- Enables required extensions and prepares for Row-Level Security

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE EXTENSION IF NOT EXISTS "vector";  -- if using pgvector later; optional

-- Create application role that will be used by the API
DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'shelfeye_app') THEN
    CREATE ROLE shelfeye_app LOGIN PASSWORD 'shelfeye_app_password';
  END IF;
END
$$;

GRANT CONNECT ON DATABASE shelfeye TO shelfeye_app;
GRANT USAGE ON SCHEMA public TO shelfeye_app;
GRANT CREATE ON SCHEMA public TO shelfeye_app;

-- Helper function used by RLS policies
CREATE OR REPLACE FUNCTION current_tenant_id() RETURNS uuid AS $$
  SELECT NULLIF(current_setting('app.current_tenant', true), '')::uuid;
$$ LANGUAGE sql STABLE;

CREATE OR REPLACE FUNCTION current_user_id() RETURNS uuid AS $$
  SELECT NULLIF(current_setting('app.current_user', true), '')::uuid;
$$ LANGUAGE sql STABLE;

COMMENT ON FUNCTION current_tenant_id() IS 'Returns the tenant_id set by the application for RLS';
COMMENT ON FUNCTION current_user_id() IS 'Returns the user_id set by the application for RLS';
