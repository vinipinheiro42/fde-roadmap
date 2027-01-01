# Hackathon — PRJ-002

Quatro exercicios. Nenhum altera o contrato publico sem teste.

1. Novo status no legado: acrescente `CREDIT_POSTED` no simulador e no gerador, e um caso de eval.
2. Nova regra de acesso: um perfil `auditor` ve as duas carteiras, sem permissao de supervisao.
3. Incidente: ligue `unavailable` no simulador, siga o runbook e atualize o postmortem com o horario do laboratorio.
4. Assessment: rode `sql_dates.sql` na massa gerada e compile `height_checker.cpp`.

```bash
g++ -std=c++17 hackathon/height_checker.cpp -o /tmp/height_checker && /tmp/height_checker
sqlite3 data/contestacao.db < hackathon/sql_dates.sql
```
