# PRJ-023 — Microsservicos locais

Tres processos HTTP no laboratorio:

- atendimento devolve o caso sintetico
- cobranca devolve o saldo sintetico
- o gateway junta as duas respostas

Se a cobranca para, o gateway responde 503. Nao ha cluster nem service mesh.
