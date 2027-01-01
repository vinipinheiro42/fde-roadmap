-- Contestacoes com prazo vencido em relacao a 2026-12-01.
SELECT dispute_id, opened_at, due_at, status
FROM disputes
WHERE date(due_at) < date('2026-12-01')
ORDER BY due_at ASC;
