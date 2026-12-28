# PRJ-001-QT-001-PRV-SF — Adapter Go consumido pelo Salesforce

**Quick-tool:** [`PRJ-001-QT-001`](../../../quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) · **Projeto:** `PRJ-001`

## Arquitetura

- **Named Credential:** guarda a URL privada do adapter e a autenticação (mTLS) sem expor credenciais no código. A chamada sai por conectividade privada (Private Connect / PrivateLink) até a VPC do cliente, onde o adapter está implantado por uma das receitas de nuvem (`PRV-AWS`, `PRV-GCP` ou `PRV-AZR`).
- **External Service:** importa o contrato OpenAPI do adapter e gera a ação invocável `getPolicyStatus`.
- **Agentforce Action:** expõe a consulta de status da apólice ao agente, com instruções de entrada, tratamento de fallback (503) e de apólice não encontrada (404), e guardrails contra PII.
- **Data 360:** relaciona as demais quick-tools do projeto (SQL + RLS, RAG de regras estaduais e redação de PII) e aponta o Testing Center para a massa de UAT.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `external-service-openapi.yaml` | Contrato OpenAPI 3.0 do `GET /v1/policies/{policy_id}` (200, 404, 503 fallback) |
| `agentforce-action-spec.yaml` | Named Credential, External Service, Agentforce Action, Data 360 e checks do Testing Center |

## Como usar (referência)

1. Implantar o adapter na nuvem do cliente com uma das receitas `providers/<cloud>/PRJ-001-QT-001-PRV-<CLOUD>/`.
2. Criar a Named Credential apontando para o endpoint privado do adapter.
3. Registrar o External Service a partir de `external-service-openapi.yaml`.
4. Criar a Agentforce Action conforme `agentforce-action-spec.yaml` e validar no Testing Center antes do UAT.

> Referência de estudo com dados sintéticos; não foi implantada em nenhuma org.
