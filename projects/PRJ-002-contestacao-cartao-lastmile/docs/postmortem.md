# Postmortem — legado de contestacoes indisponivel

- Data: laboratorio local, dados sinteticos
- Duracao: janela de teste, nao um incidente de producao
- Impacto: a consulta de status passou a responder em modo degradado; transacoes e politica continuaram

## Linha do tempo

1. Simulador SOAP configurado com `unavailable=true`
2. Adapter devolveu 503 / fallback
3. Orquestrador informou indisponibilidade e nao repetiu `UNDER_REVIEW`
4. Simulador restaurado; consulta voltou a trazer o status

## Causa

Indisponibilidade injetada no simulador do legado. Nao houve falha de rede real nem deploy.

## O que funcionou

- Circuit breaker e fallback do adapter
- Recusa a inventar status
- RLS e redacao de PII seguiram ativos

## O que falhou

- Sem o legado, o atendente nao ve o status ao vivo
- A classificacao de fraude ao vivo tambem some; o registro interno so e citado se a pergunta de fraude ocorrer em modo degradado e o caso estiver no escopo

## Acoes

- Manter o runbook junto do alerta `degraded_mode_high`
- Nao adicionar cache de status antigo como se fosse status atual
