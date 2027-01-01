# PRJ-008 — Plataforma multi-tenant regulada

Provedor ficticio atende dois bancos. Um tenant regulado fica em arquivo separado. Cota impede vizinho barulhento. Failover promove a replica.

Kubernetes e Postgres replica nao foram executados. O isolamento e o failover rodaram no laboratorio local.

RTO declarado: promover replica. RPO declarado: ultimo backup de arquivo.

## Como rodar

```bash
python3 -m pytest -q quick-tools/PRJ-008-QT-001-tenant-context
python3 -m pytest -q quick-tools/PRJ-008-QT-002-tenant-quota
python3 -m pytest -q quick-tools/PRJ-008-QT-003-isolation-tests
python3 -m pytest -q quick-tools/PRJ-008-QT-004-failover
python3 -m pytest -q quick-tools/PRJ-008-QT-005-ci-secret-scan
```
