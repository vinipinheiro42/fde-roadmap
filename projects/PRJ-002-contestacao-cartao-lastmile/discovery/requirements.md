# Requisitos

## Funcionais

- Consultar status da contestacao no legado, sem migrar o SOAP.
- Listar transacoes do cliente com filtro pela carteira do atendente.
- Responder pergunta de politica com citacao ou abstencao.
- Informar se o legado classificou o caso como fraude (`FRAUD_UNAUTHORIZED`) ou comercial (`COMMERCIAL`).
- Com o legado fora do ar, avisar indisponibilidade e nao inventar status.

## Nao funcionais

- Timeout, retry e circuit breaker na frente do SOAP.
- Logs sem PII em claro nos casos de teste.
- Laboratorio local com dados sinteticos.

## Restricoes

- Sem credencial real e sem servico pago.
- Sem experiencia Salesforce neste projeto.
