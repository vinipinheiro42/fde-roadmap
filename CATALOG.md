# Catálogo — FDE Roadmap

Índice único de todos os itens do repositório. Para achar uma peça: pegue o ID no mapa ou no projeto e procure aqui.

| ID | Tipo | Nome | Linguagem/Stack | Tópico do Roadmap FDE | Projeto | Providers disponíveis |
| --- | --- | --- | --- | --- | --- | --- |
| `PRJ-001` | Projeto | [Seguradora — Last-Mile Integration](projects/PRJ-001-seguradora-lastmile/README.md) | Go + Python + Rust | FDE Glossary: Delta · Last-Mile Integration · UAT | PRJ-001 | AWS, GCP, Azure, Salesforce |
| `PRJ-001-QT-001` | Quick-tool | [Adapter Go REST→SOAP](quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) | Go 1.23 (stdlib) | Last-Mile Integration | PRJ-001 | [AWS](providers/aws/PRJ-001-QT-001-PRV-AWS/README.md), [GCP](providers/gcp/PRJ-001-QT-001-PRV-GCP/README.md), [Azure](providers/azure/PRJ-001-QT-001-PRV-AZR/README.md), [Salesforce](providers/salesforce/PRJ-001-QT-001-PRV-SF/README.md) |
| `PRJ-001-QT-002` | Quick-tool | [Conector Python SQL + RLS](quick-tools/PRJ-001-QT-002-py-sql-rls-connector/README.md) | Python 3 (sqlite3, pytest) | Last-Mile Integration | PRJ-001 | — |
| `PRJ-001-QT-003` | Quick-tool | [Retriever Python RAG de PDFs](quick-tools/PRJ-001-QT-003-py-pdf-rag-retriever/README.md) | Python 3 (stdlib, pytest) | Last-Mile Integration | PRJ-001 | — |
| `PRJ-001-QT-004` | Quick-tool | [Gateway Rust de redação de PII](quick-tools/PRJ-001-QT-004-rust-pii-gateway/README.md) | Rust (somente std) | Last-Mile Integration · Segurança/PII | PRJ-001 | — |
| `PRJ-001-QT-005` | Quick-tool | [Orquestrador & Tool Router Python + Rust PII](quick-tools/PRJ-001-QT-005-py-orchestrator-router/README.md) | Python 3 + Rust CLI (pytest) | Last-Mile Integration · Orquestração | PRJ-001 | — |
| `PRJ-001-QT-006` | Quick-tool | [Harness Automatizado de Evals + Golden Dataset](quick-tools/PRJ-001-QT-006-py-evals-harness/README.md) | Python 3 (stdlib, pytest) | Evals · Go/No-Go Gates | PRJ-001 | — |
| `PRJ-001-QT-007` | Quick-tool | [Runner Formal de UAT & Sign-off Report](quick-tools/PRJ-001-QT-007-py-uat-runner/README.md) | Python 3 (stdlib, pytest) | UAT · Sign-off | PRJ-001 | — |
| `PRJ-001-QT-001-PRV-AWS` | Provider | [ECS Fargate privado + PrivateLink + KMS](providers/aws/PRJ-001-QT-001-PRV-AWS/README.md) | Terraform (AWS) | Deploy / VPC do cliente | PRJ-001 | AWS |
| `PRJ-001-QT-001-PRV-GCP` | Provider | [Cloud Run privado + VPC Connector + Secret Manager](providers/gcp/PRJ-001-QT-001-PRV-GCP/README.md) | Terraform (Google) | Deploy / VPC do cliente | PRJ-001 | GCP |
| `PRJ-001-QT-001-PRV-AZR` | Provider | [Container Apps + Private Endpoint + Key Vault](providers/azure/PRJ-001-QT-001-PRV-AZR/README.md) | Terraform (AzureRM) | Deploy / VPC do cliente | PRJ-001 | Azure |
| `PRJ-001-QT-001-PRV-SF` | Provider | [Named Credential + External Service + Agentforce Action + Data 360](providers/salesforce/PRJ-001-QT-001-PRV-SF/README.md) | OpenAPI 3.0 + YAML | Enterprise Software FDE | PRJ-001 | Salesforce |

## Mapas

| Arquivo | Conteúdo |
| --- | --- |
| [`maps/fde-roadmap-visual.excalidraw`](maps/fde-roadmap-visual.excalidraw) | Mapa visual do roadmap FDE com seções, tópicos e subtópicos |
| [`maps/fde-audit-map.excalidraw`](maps/fde-audit-map.excalidraw) | Mapa de auditoria do roadmap |
| [`maps/fde-asis-tobe-lastmile.excalidraw`](maps/fde-asis-tobe-lastmile.excalidraw) | AS-IS → Last-Mile → Deploy (VPC do cliente × plataforma) → TO-BE |
