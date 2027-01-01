# PRJ-004-QT-005-PRV-SF — Sharing e Action no Salesforce

Receita de documentacao. Nao foi implantada em nenhuma org.

O dono ainda nao decidiu usar uma org gratuita. Este recorte fica simulado no Postgres do PRJ-004.

## O que a org faria

- Perfis e permission sets para gerente, parceiro e cobranca
- Regras de compartilhamento por carteira
- Named Credential para a API Experience
- External Service a partir de `external-service-openapi.yaml`
- Agentforce Action que consulta o cliente no contexto do usuario

## Arquivos

- `named-credential.yaml`
- `external-service-openapi.yaml`
- `agentforce-action-spec.yaml`
