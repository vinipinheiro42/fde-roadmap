# PRJ-001-QT-002 — Conector Python SQL parametrizado + RLS (sem RAG)

**Projeto:** `PRJ-001` (Seguradora — Last-Mile Integration) · **Semana 1:** Conectar sem migrar · **Tópico:** Last-Mile Integration

## O que resolve

`Postgres interno | histórico de sinistros → Tool determinística | JSON exato`

Dado estruturado (valores pagos, reservas, status, datas) **não vai para RAG**: precisa de número exato e filtro rigoroso. Este conector lê o histórico de sinistros com:

- **SQL parametrizado** (parâmetros bindados `?`), bloqueando SQL injection.
- **Row-Level Security (RLS) por perfil e estado:** o escopo do usuário é resolvido no banco (`user_scopes`), nunca informado pelo chamador. Atendente de SP só vê sinistros de SP; supervisor nacional (`ALL`) vê todos.
- **Valores exatos em `Decimal`**, somando total pago e reserva aberta por apólice.
- Usuário sem escopo cadastrado recebe `PermissionError`.

O laboratório usa SQLite em memória com massa sintética. Em Postgres real, a mesma regra é aplicada com `SET LOCAL app.region_scope` + `CREATE POLICY`, e o filtro no conector continua como defesa em profundidade.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `db_rls.py` | Schema, seed sintético e `ClaimsRepository` com RLS |
| `test_sql_rls.py` | 4 testes: atendente SP vê só SP, atendente SP não vê RJ, supervisor vê RJ, SQL injection bloqueada |

## Testes

```bash
pytest -v
```
