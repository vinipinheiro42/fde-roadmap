# PRJ-066 — Uplift comparavel

Dados sinteticos. Tres estimadores: S-Learner, X-Learner e uma floresta de uplift com uma floresta por braco.

A avaliacao usa AUUC, Qini, ganho do primeiro decil e uma politica que trata quando `uplift * 10 > 1.2`.

Os numeros ficam em `docs/metrics.json`. A floresta e um laboratorio local, nao um pacote de causal forest de producao.
