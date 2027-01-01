DROP TABLE IF EXISTS audit_log;
DROP TABLE IF EXISTS idempotency_keys;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS app_users;

CREATE TABLE app_users (
    user_id TEXT PRIMARY KEY,
    role TEXT NOT NULL,
    portfolio_id TEXT NOT NULL,
    manager_id TEXT
);

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    portfolio_id TEXT NOT NULL,
    owner_id TEXT NOT NULL,
    partner_visible BOOLEAN NOT NULL DEFAULT FALSE,
    cpf TEXT NOT NULL,
    email TEXT NOT NULL,
    balance_brl NUMERIC(12,2) NOT NULL,
    overdue BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE idempotency_keys (
    idem_key TEXT PRIMARY KEY,
    response_json TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE audit_log (
    id BIGSERIAL PRIMARY KEY,
    actor_id TEXT NOT NULL,
    action TEXT NOT NULL,
    customer_id TEXT,
    detail TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

INSERT INTO app_users VALUES
    ('mgr_ana', 'portfolio_manager', 'PORT-A', 'sup_lia'),
    ('mgr_bruno', 'portfolio_manager', 'PORT-B', 'sup_lia'),
    ('ptr_caio', 'partner_agent', 'PARTNER', 'sup_lia'),
    ('col_dora', 'collections', 'ALL', 'sup_lia'),
    ('sup_lia', 'supervisor', 'ALL', NULL),
    ('svc_agent', 'service_agent', 'NONE', NULL);

INSERT INTO customers VALUES
    ('AUR-C001', 'Marina Lopes', 'PORT-A', 'mgr_ana', TRUE, '390.533.447-05', 'marina.lopes@exemplo.test', 1200.50, FALSE),
    ('AUR-C002', 'Caio Ribeiro', 'PORT-B', 'mgr_bruno', FALSE, '153.509.460-56', 'caio.ribeiro@exemplo.test', 80.00, TRUE),
    ('AUR-C003', 'Helena Dias', 'PORT-A', 'mgr_ana', FALSE, '111.444.777-35', 'helena.dias@exemplo.test', 15.00, TRUE);

ALTER TABLE customers ENABLE ROW LEVEL SECURITY;
ALTER TABLE customers FORCE ROW LEVEL SECURITY;

CREATE POLICY customers_sharing ON customers
    USING (
        current_setting('app.role', true) = 'supervisor'
        OR (current_setting('app.role', true) = 'portfolio_manager' AND portfolio_id = current_setting('app.portfolio', true))
        OR (current_setting('app.role', true) IN ('partner_agent', 'service_agent') AND partner_visible = TRUE)
        OR (current_setting('app.role', true) = 'collections' AND overdue = TRUE)
    );
