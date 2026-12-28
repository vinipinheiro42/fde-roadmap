# PRJ-001-QT-006 — Harness Automatizado de Evals + Golden Dataset (Python)

Executa **15 casos realistas** do `golden_dataset.json` contra o Orquestrador (`PRJ-001-QT-005`) e valida 6 gates objetivos de Go/No-Go (incluindo 2 **Hard Gates**: 100% Zero Vazamento de PII e 100% Isolamento RLS).

## Como rodar

```bash
python3 evals_runner.py
pytest -v
```

Gera automaticamente `eval_report.json` e `EVAL_REPORT.md`.
