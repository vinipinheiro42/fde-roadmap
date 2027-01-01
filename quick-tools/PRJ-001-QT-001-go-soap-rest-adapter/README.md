# PRJ-001-QT-001 — Adapter Go REST→SOAP

**Projeto:** `PRJ-001` (Seguradora — Last-Mile Integration) · **Semana 1:** Conectar sem migrar · **Tópico:** Last-Mile Integration

## O que resolve

`ERP legado | SOAP → REST (IA) | JSON`

O agente moderno fala **REST + JSON**, mas o ERP legado da seguradora só entende **SOAP + XML**. Este adapter é um serviço pequeno de tradução e proteção colocado na frente do ERP:

- **Tradução:** `GET /v1/policies/{policy_id}` (JSON) → envelope SOAP `GetPolicyStatusRequest` → resposta XML → JSON limpo (`PolicyDTO`).
- **Retry com backoff exponencial:** falhas transitórias (HTTP 500) são repetidas com espera crescente antes de devolver erro.
- **Circuit breaker:** após falhas consecutivas o disjuntor abre e responde *fallback* imediato (HTTP 503, `fallback: true`) sem continuar batendo no legado.
- **Timeout:** se o ERP demorar além do limite, devolve fallback gracioso em vez de travar o atendimento.
- **Idempotência:** a chave `X-Idempotency-Key` é repassada ao ERP e respostas bem-sucedidas ficam em cache por chave, evitando chamadas duplicadas.
- **Go:** binário único e leve para rodar dentro da VPC do cliente, com concorrência de rede eficiente.
- **Reuso no PRJ-002:** o mesmo adapter expoe `GET /v1/disputes/{dispute_id}` para o legado SOAP de contestacoes, com o mesmo retry, timeout, circuit breaker e fallback. Sem o legado, a resposta nao inventa status.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `adapter.go` | Adapter REST→SOAP, circuit breaker, retry/backoff, cache de idempotência e handler HTTP |
| `dispute.go` | Contrato de contestacao reaproveitado no PRJ-002 |
| `soap_mock.go` | ERP SOAP simulado (`httptest`) com falhas, atraso e captura da chave de idempotência |
| `dispute_mock.go` | Legado SOAP de contestacoes simulado para os testes do contrato novo |
| `adapter_test.go` | 4 testes: sucesso + idempotência, retry, timeout com fallback, circuit breaker |
| `dispute_test.go` | Status, retry, fallback e regressao do endpoint de apolice |
| `cmd/adapter/main.go` | Processo HTTP do adapter (`SOAP_ENDPOINT`, `LISTEN_ADDR`) |
| `go.mod` | Módulo `soapadapter` (somente biblioteca padrão) |

## Testes

```bash
go test -v ./...
```

## Deploy por provedor

- AWS: [`providers/aws/PRJ-001-QT-001-PRV-AWS/`](../../providers/aws/PRJ-001-QT-001-PRV-AWS/README.md)
- GCP: [`providers/gcp/PRJ-001-QT-001-PRV-GCP/`](../../providers/gcp/PRJ-001-QT-001-PRV-GCP/README.md)
- Azure: [`providers/azure/PRJ-001-QT-001-PRV-AZR/`](../../providers/azure/PRJ-001-QT-001-PRV-AZR/README.md)
- Salesforce: [`providers/salesforce/PRJ-001-QT-001-PRV-SF/`](../../providers/salesforce/PRJ-001-QT-001-PRV-SF/README.md)
