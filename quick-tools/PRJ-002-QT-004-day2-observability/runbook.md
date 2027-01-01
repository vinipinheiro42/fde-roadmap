# Runbook — legado de contestacoes indisponivel

## Sintoma

- Aumento de `degraded_rate`
- Adapter devolve HTTP 503 com `fallback: true`
- Atendente ve aviso de indisponibilidade, sem status inventado

## Checagens

1. `GET /health` do simulador SOAP
2. `GET /admin/config` para ver `fail`, `unavailable` e `delay_ms`
3. Estado do circuit breaker no adapter
4. Logs redigidos: confirmar que nao ha CPF, cartao, e-mail ou telefone em claro

## Acao

1. Manter o atendimento em modo degradado
2. Restaurar o legado (`fail=false`, `unavailable=false`)
3. Esperar o circuit breaker voltar a CLOSED
4. Repetir uma consulta conhecida (`DSP-2026-001`) e conferir o status

## Escalacao

Se o legado continuar fora depois da restauracao local, abrir incidente e nao reprocessar contestacoes no adapter.
