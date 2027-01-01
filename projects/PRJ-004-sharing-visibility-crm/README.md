# PRJ-004 — Sharing e visibilidade no CRM

Banco Aurora ficticio. Gerente, parceiro e cobranca fazem a mesma pergunta e recebem recortes diferentes. O agente nao amplia o acesso.

## Como funciona

1. O usuario autentica com JWT de laboratorio.
2. O sharing le papel e carteira no Postgres.
3. Campos restritos nao saem para o parceiro.
4. Escrita repetida com a mesma chave nao duplica efeito.
5. A receita Salesforce fica em `providers/salesforce/PRJ-004-QT-005-PRV-SF/` e nao foi implantada.

## Como rodar

```bash
python3 -m pip install fastapi pyjwt 'psycopg[binary]' httpx pytest
python3 -m pytest -q quick-tools/PRJ-004-QT-001-sharing-visibility
python3 -m pytest -q quick-tools/PRJ-004-QT-002-access-test-matrix
python3 -m pytest -q quick-tools/PRJ-004-QT-003-customer-identity
python3 -m pytest -q quick-tools/PRJ-004-QT-004-idempotency-key
python3 -m pytest -q quick-tools/PRJ-004-QT-005-layered-integration
python3 -m pytest -q projects/PRJ-004-sharing-visibility-crm/tests
```

## O que e real e o que nao e

- Real: Postgres local, JWT, FastAPI, testes de acesso cruzado.
- Simulado: CRM, usuarios, clientes.
- Nao feito: org Salesforce, Private Connect, deploy.
