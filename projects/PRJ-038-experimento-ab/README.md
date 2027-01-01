# PRJ-038 — Experimento A/B com CUPED e analise bayesiana

Projeto FDDS de laboratorio. Os dados sao sinteticos: 800 usuarios, metrica pre-periodo e pos-periodo, tratamento sorteado.

- CUPED ajusta o pos-periodo pela covariavel pre-periodo.
- NumPyro estima a posterior do lift sobre a metrica ajustada.
- A regra de decisao esta em `docs/decision.md`. Os numeros saem de `src/run_report.py`.

Nao houve experimento com clientes reais.

## Como rodar

```bash
python3 -m pip install numpyro
cd projects/PRJ-038-experimento-ab
PYTHONPATH=src python3 -m pytest -q
PYTHONPATH=src python3 src/run_report.py
```
