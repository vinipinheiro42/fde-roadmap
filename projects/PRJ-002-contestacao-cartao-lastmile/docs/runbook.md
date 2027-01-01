# Runbook — PRJ-002

Ver tambem [`quick-tools/PRJ-002-QT-004-day2-observability/runbook.md`](../../../quick-tools/PRJ-002-QT-004-day2-observability/runbook.md).

## Consulta de saude

```bash
curl -s http://127.0.0.1:8090/health
curl -s http://127.0.0.1:8080/health
curl -s http://127.0.0.1:8080/metrics
```

## Incidente: legado fora

1. Confirmar `degraded_rate` em `/metrics`
2. `POST /admin/config` no simulador com `{"unavailable": true}` reproduz o incidente
3. A API deve responder sem o status `UNDER_REVIEW`
4. Restaurar com `{"unavailable": false, "fail": false}`
5. Repetir `DSP-2026-001` e conferir `UNDER_REVIEW`
