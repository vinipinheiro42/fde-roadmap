# PRJ-002-QT-001 — Simulador SOAP de contestacoes

Servidor local que finge o legado SOAP do banco. Recebe `GetDisputeStatusRequest` e devolve status, `kind`, abertura e prazo.

## Como funciona

O processo escuta `/soap`. Atraso, HTTP 500 e HTTP 503 sao ligados por flag ou por `POST /admin/config`. Os dados vem de um JSON gerado pela QT-002 ou do conjunto padrao do laboratorio.

## Como rodar

```bash
python3 simulator.py --port 8090
python3 -m pytest -v
```

Outro uso: o mesmo servidor pode servir qualquer legado SOAP de status, trocando o JSON.
