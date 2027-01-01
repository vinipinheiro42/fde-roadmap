# PRJ-069 — Previsao para decisao e sobrevivencia

Estende a serie sintetica do PRJ-063.

- Compara Ridge com baseline ingenuo de sete dias.
- Mede a cobertura P90 e amplia o intervalo ate a cobertura chegar a 0.90 nesta amostra.
- Ajusta regressao quantilica P50 e P90.
- Estima Kaplan-Meier e um NPV sintetico.
- Decide manter ou aumentar capacidade conforme o P90.

Os numeros ficam em `docs/metrics.json`.
