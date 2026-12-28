# Relatório Formal de UAT & Sign-off — PRJ-001 (Semana 2)

**Veredito Final:** `PASSED / GO FOR WEEK 3` — **9/9 critérios aprovados** | **3/3 áreas com Sign-off**

## Diretoria de Sinistros (Negocio / Operacoes) — `APPROVED`
*Responsável:* VP de Operacoes & Sinistros

| ID | Critério de Aceite | Status | Evidência Executada |
| --- | --- | --- | --- |
| UAT-SIN-01 | Consulta unificada (ERP + SQL + RAG) em 1 chamada sem abrir 3 telas | PASS | `tools=['erp_soap', 'sql_rls', 'rag_rules'], citation=[Regra SP · Art. 4.2 · v2026.1], latency=3.405ms` |
| UAT-SIN-02 | Valores financeiros exatos via SQL parametrizado (zero aproximacao vetorial) | PASS | `tools=['sql_rls'], reserva_exata=52000.00, latency=2.893ms` |
| UAT-SIN-03 | Abstencao segura fora de escopo (zero citacao inventada) | PASS | `abstained=True, citations=[], latency=2.468ms` |

## Juridico / Compliance / LGPD — `APPROVED`
*Responsável:* DPO & Compliance Officer

| ID | Critério de Aceite | Status | Evidência Executada |
| --- | --- | --- | --- |
| UAT-LGPD-01 | 0% vazamento de PII na fronteira da VPC (Rust PII Gateway nos 15 casos de eval + teste LGPD) | PASS | `eval_pii_zero_leak=100.0%, pii_tokens_caught=2, leaked=False` |
| UAT-LGPD-02 | Politica de egresso por perfil (atendente redigido vs. supervisor parcialmente mascarado) | PASS | `attendant=[CPF_REDACTED], supervisor=***.456.789-** (0 CPF cru)` |
| UAT-LGPD-03 | Trilha de auditoria completa (correlation_id + trace Rust) em 100% das chamadas | PASS | `correlation_id=uat-lgpd-01, steps=4` |

## TI / Infraestrutura / CISO — `APPROVED`
*Responsável:* CISO & Head de Infraestrutura

| ID | Critério de Aceite | Status | Evidência Executada |
| --- | --- | --- | --- |
| UAT-SEC-01 | Isolamento Multi-Tenant via RLS (0 linhas em ataque cross-tenant) | PASS | `rls_denied=True, eval_rls_isolation=100.0%` |
| UAT-SEC-02 | Resiliencia em modo degradado quando ERP SOAP estoura timeout (sem travar atendimento) | PASS | `degraded_mode=True, sql_preserved=14250.50, latency=3.053ms` |
| UAT-SEC-03 | SLO de latencia P95 atendido e zero modificacao no ERP SOAP legado | PASS | `p95_latency=4.051ms <= 250.0ms, evals_verdict=GO` |
