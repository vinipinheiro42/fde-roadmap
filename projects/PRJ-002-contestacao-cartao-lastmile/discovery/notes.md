# Notas de descoberta simulada

## Atendimento

O atendente abre tres telas. Se o legado atrasa, a ligacao trava. A pergunta mais comum e o status. A segunda e se a compra foi nao reconhecida ou se e desacordo comercial.

## Operacoes

O legado nao tem API REST. Status e classificacao (`FRAUD_UNAUTHORIZED` ou `COMMERCIAL`) ja existem la. Nao ha fila de eventos neste recorte.

## Seguranca / privacidade

Atendente de uma carteira nao pode ver cliente de outra. CPF, cartao, e-mail e telefone nao devem ir para log. Redacao de PII protege log e exportacao; o acesso continua sendo o controle de quem ve o dado.

## Processo atual

1. Tela do legado SOAP: status e tipo da contestacao
2. Tela do banco interno: compras do cartao
3. PDF: prazo, documentos e alcada
