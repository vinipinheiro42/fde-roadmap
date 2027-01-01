# Limitacoes

- Cliente, pessoas, cartoes e contestacoes sao ficticios.
- O "legado SOAP" e um simulador local.
- SQLite substitui o Postgres no teste. Ha um schema de referencia para Postgres, sem instancia implantada.
- Nao ha modelo de linguagem. O prompt em `prompts/status_reply.txt` e referencia; o codigo decide.
- A checagem de fraude le o campo `kind` do legado. Nao ha escore, regra de dispositivo nem fila de alertas.
- Docker Compose esta no repositorio; Docker nao foi executado neste laboratorio.
- Receitas de nuvem do PRJ-001 continuam sem deploy.
- Nenhuma org Salesforce foi usada.
- Autenticacao da API e um cabecalho `X-User-Id` de laboratorio.
