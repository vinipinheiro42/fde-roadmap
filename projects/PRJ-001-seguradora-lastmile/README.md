# PRJ-001 — Seguradora: Last-Mile Integration

Cenário **sintético** de estudo para Forward Deployed Engineer.

> Uma seguradora comprou um produto de agente de atendimento, mas os atendentes continuam abrindo 3 telas: um **ERP legado SOAP** para checar o status da apólice, um **Postgres interno** com o histórico de sinistros e um **PDF de regras** por estado. Eles querem lançar em 3 semanas.

## O Delta

O produto já entrega a orquestração conversacional, as Actions e a busca em documentos. O **Delta** é a lacuna operacional que ainda obriga o atendente a abrir 3 telas. Fechar o Delta **não** é migrar nem unificar os sistemas: é construir a menor camada de integração segura e testada que faz o produto funcionar dentro da infraestrutura que o cliente já tem.

## AS-IS → TO-BE

| Fonte (AS-IS) | Tipo de dado | Ponte Last-Mile | Quick-tool |
| --- | --- | --- | --- |
| ERP legado SOAP | status vivo da apólice | adapter REST→SOAP com retry, circuit breaker e idempotência | `PRJ-001-QT-001` |
| Postgres interno | histórico de sinistros (estruturado) | SQL parametrizado + RLS, **sem RAG** | `PRJ-001-QT-002` |
| PDFs de regras estaduais | texto não estruturado | RAG com chunking por artigo, citação e abstenção | `PRJ-001-QT-003` |
| Borda da VPC do cliente | payloads com PII | gateway de redação de PII com `trace_id` | `PRJ-001-QT-004` |

No **TO-BE**, o atendente usa uma tela só: o agente chama as três pontes, recebe dados exatos e regras citadas, e a PII é redigida antes de sair da rede do cliente. O legado continua rodando por baixo.

Mapa: [`maps/fde-asis-tobe-lastmile.excalidraw`](../../maps/fde-asis-tobe-lastmile.excalidraw)

## Plano de 3 semanas

| Semana | Foco | Status |
| --- | --- | --- |
| 1 | **Conectar sem migrar:** adapter Go, conector SQL + RLS, RAG dos PDFs e gateway de PII | implementado e testado |
| 2 | **Orquestração, Evals e UAT:** orquestrador + router, 15 casos de Evals (Go/No-Go) e UAT formal com 3 sign-offs | implementado e testado |
| 3 | **Go-Live & Day 2 Operations:** observabilidade, alertas, runbook e empacotamento (Productized Consulting) | planejado |

## Quick-tools do projeto

O projeto é independente de provedor: as referências usam só `PRJ-001-QT-xxx`.

| ID | Quick-tool | Linguagem | Testes |
| --- | --- | --- | --- |
| [`PRJ-001-QT-001`](../../quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) | Adapter Go REST→SOAP | Go | `go test -v ./...` |
| [`PRJ-001-QT-002`](../../quick-tools/PRJ-001-QT-002-py-sql-rls-connector/README.md) | Conector Python SQL + RLS | Python | `pytest -v` |
| [`PRJ-001-QT-003`](../../quick-tools/PRJ-001-QT-003-py-pdf-rag-retriever/README.md) | Retriever Python RAG de regras estaduais | Python | `pytest -v` |
| [`PRJ-001-QT-004`](../../quick-tools/PRJ-001-QT-004-rust-pii-gateway/README.md) | Gateway Rust de redação de PII | Rust | `cargo test` |
| [`PRJ-001-QT-005`](../../quick-tools/PRJ-001-QT-005-py-orchestrator-router/README.md) | Orquestrador & Tool Router Python + Rust PII | Python | `pytest -v` |
| [`PRJ-001-QT-006`](../../quick-tools/PRJ-001-QT-006-py-evals-harness/README.md) | Harness Automatizado de Evals + Golden Dataset (15 casos) | Python | `pytest -v` |
| [`PRJ-001-QT-007`](../../quick-tools/PRJ-001-QT-007-py-uat-runner/README.md) | Runner Formal de UAT & Sign-off (9 critérios / 3 áreas) | Python | `pytest -v` |

## Providers para `PRJ-001-QT-001`

| ID | Provedor | Receita |
| --- | --- | --- |
| [`PRJ-001-QT-001-PRV-AWS`](../../providers/aws/PRJ-001-QT-001-PRV-AWS/README.md) | AWS | ECS Fargate privado + PrivateLink + KMS |
| [`PRJ-001-QT-001-PRV-GCP`](../../providers/gcp/PRJ-001-QT-001-PRV-GCP/README.md) | GCP | Cloud Run privado + VPC Connector + Secret Manager |
| [`PRJ-001-QT-001-PRV-AZR`](../../providers/azure/PRJ-001-QT-001-PRV-AZR/README.md) | Azure | Container Apps + Private Endpoint + Key Vault |
| [`PRJ-001-QT-001-PRV-SF`](../../providers/salesforce/PRJ-001-QT-001-PRV-SF/README.md) | Salesforce | Named Credential + External Service + Agentforce Action + Data 360 |

Composição completa em [`manifest.yaml`](manifest.yaml).
