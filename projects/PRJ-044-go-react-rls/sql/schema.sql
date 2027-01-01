CREATE TABLE IF NOT EXISTS tenant_cases (
  case_id text PRIMARY KEY,
  tenant text NOT NULL,
  status text NOT NULL
);

ALTER TABLE tenant_cases ENABLE ROW LEVEL SECURITY;
ALTER TABLE tenant_cases FORCE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS tenant_isolation ON tenant_cases;
CREATE POLICY tenant_isolation ON tenant_cases
  USING (tenant = current_setting('app.tenant', true));

INSERT INTO tenant_cases(case_id, tenant, status) VALUES
  ('DSP-B1', 'banco-lab', 'aberta'),
  ('DSP-S1', 'seguradora-lab', 'em_analise')
ON CONFLICT (case_id) DO NOTHING;

DO $$ BEGIN
  CREATE ROLE case_app LOGIN PASSWORD 'case_app';
EXCEPTION WHEN duplicate_object THEN NULL;
END $$;

GRANT CONNECT ON DATABASE sharing TO case_app;
GRANT USAGE ON SCHEMA public TO case_app;
GRANT SELECT ON tenant_cases TO case_app;
