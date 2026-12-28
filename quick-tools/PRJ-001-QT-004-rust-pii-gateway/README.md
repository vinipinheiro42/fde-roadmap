# PRJ-001-QT-004 — Gateway Rust de redação de PII

**Projeto:** `PRJ-001` (Seguradora — Last-Mile Integration) · **Semana 1:** Conectar sem migrar · **Tópico:** Last-Mile Integration · Segurança/PII

## O que resolve

`Payload com PII | texto → Gateway Rust | texto redigido + trilha de auditoria`

Antes de qualquer payload sair da rede interna do cliente (por exemplo, para um LLM), o gateway redige **PII** (*Personally Identifiable Information*):

- CPF, e-mail, telefone e número de cartão são substituídos por marcadores (`[CPF_REDACTED]`, etc.).
- Identificadores de negócio que não são PII (número de apólice, valores, artigos) são preservados.
- Cada execução gera um `trace_id` único (`trc-pii-...`) e contagens por tipo de PII para a trilha de auditoria, sem registrar o dado cru.
- **Rust:** baixa latência (microssegundos por payload) e binário único para rodar dentro da VPC restrita do cliente.

Todos os dados de exemplo são fictícios.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `src/lib.rs` | `redact_pii` + testes |
| `src/main.rs` | CLI de demonstração |
| `Cargo.toml`, `Cargo.lock` | Dependências |

## Testes

```bash
cargo test
cargo run
```
