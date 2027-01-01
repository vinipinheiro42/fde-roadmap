# PRJ-039 — Caso FDE integrado

Laboratorio que junta pecas ja existentes:

- o simulador SOAP do PRJ-002 responde o status da contestacao
- o pipeline do PRJ-017 grava o evento no DuckDB
- uma tool FastMCP chama esse fluxo
- os evals conferem o status esperado
- OpenTelemetry grava os spans `legacy.soap` e `case.lookup` em memoria

O deploy local usa kind. O processo no cluster respondeu `{"status":"ok","case":"prj-039"}`. O registro esta em `docs/kind.md`. Nao ha VPC de cliente.

## Como rodar

```bash
cd projects/PRJ-039-caso-fde-integrado
python3 -m pytest -q
```
