# PRJ-001-QT-005 — Orquestrador & Tool Router (Python + Rust PII Boundary)

Orquestrador da **Semana 2** que conecta os 4 quick-tools da Semana 1 dentro da VPC do cliente, mantendo toda fronteira externa protegida pelo **Gateway Rust de PII** (`PRJ-001-QT-004`).

## Fluxo executado em toda requisição

1. **Ingress PII (`PRJ-001-QT-004`):** tokeniza CPF, e-mail, telefone e cartão e valida no binário Rust que **0 PII cru** atravessa a fronteira da VPC.
2. **Roteamento determinístico (`PRJ-001-QT-005`):** decide quais ferramentas acionar:
   - `erp_soap` (`PRJ-001-QT-001`) — status vivo da apólice com Circuit Breaker e modo degradado;
   - `sql_rls` (`PRJ-001-QT-002`) — valores exatos e isolamento por usuário/estado;
   - `rag_rules` (`PRJ-001-QT-003`) — cláusulas estaduais com citação obrigatória e abstenção.
3. **Egress PII + Política por Perfil:** aplica re-hidratação parcial apenas para `supervisor_national` e mantém `[CPF_REDACTED]` para `attendant`.
4. **Audit Trace:** registra `correlation_id`, passos, latência em ms, ferramentas chamadas, contagem de tokens PII e flag de modo degradado.

## Como testar

```bash
pytest -v
```
