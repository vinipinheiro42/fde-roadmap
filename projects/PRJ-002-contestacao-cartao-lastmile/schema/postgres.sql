-- Referencia para Postgres. Os testes deste projeto usam SQLite.
-- RLS real exigiria SET LOCAL app.portfolio_scope e CREATE POLICY.

CREATE TABLE attendants (
    user_id TEXT PRIMARY KEY,
    role TEXT NOT NULL,
    portfolio_scope TEXT NOT NULL
);

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    cpf TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    portfolio_id TEXT NOT NULL
);

CREATE TABLE transactions (
    txn_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    card_id TEXT NOT NULL,
    merchant TEXT NOT NULL,
    amount_brl NUMERIC(12,2) NOT NULL,
    posted_at DATE NOT NULL,
    portfolio_id TEXT NOT NULL
);

CREATE TABLE disputes (
    dispute_id TEXT PRIMARY KEY,
    txn_id TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    status TEXT NOT NULL,
    reason_code TEXT NOT NULL,
    kind TEXT NOT NULL,
    opened_at DATE NOT NULL,
    due_at DATE NOT NULL,
    portfolio_id TEXT NOT NULL
);

CREATE INDEX idx_txn_customer_portfolio ON transactions (customer_id, portfolio_id);
CREATE INDEX idx_dispute_portfolio ON disputes (portfolio_id);
