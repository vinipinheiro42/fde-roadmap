# PRJ-001-QT-001-PRV-AWS — Adapter Go na AWS

**Quick-tool:** [`PRJ-001-QT-001`](../../../quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) · **Projeto:** `PRJ-001`

## Arquitetura

- **ECS Fargate privado:** o binário Go roda em tasks sem IP público, em subnets privadas da VPC do cliente, ao lado do ERP legado SOAP.
- **PrivateLink:** um Network Load Balancer interno é publicado como *VPC endpoint service*, com aceitação manual e lista de principals autorizados. A plataforma de IA chama o adapter por conexão privada, sem expor nada na internet.
- **KMS:** chave dedicada com rotação para criptografar logs (CloudWatch) e o segredo do ERP.
- **Secrets Manager:** credenciais do ERP SOAP entram como `secrets` na task definition, nunca em variável de ambiente em texto plano.
- **Security groups:** o adapter só recebe tráfego do NLB interno e só sai para a faixa privada onde está o ERP.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `main.tf` | Cluster/serviço Fargate, task definition, NLB interno, endpoint service PrivateLink, KMS, IAM e logs |
| `variables.tf` | Região, VPC, subnets, imagem, endpoint SOAP, ARN do segredo e principals |

## Uso (referência)

```bash
terraform init
terraform plan \
  -var vpc_id=vpc-xxxxxxxx \
  -var 'private_subnet_ids=["subnet-aaaa","subnet-bbbb"]' \
  -var adapter_image=<conta>.dkr.ecr.sa-east-1.amazonaws.com/prj-001-qt-001:latest \
  -var soap_endpoint=https://erp.interno.example/soap \
  -var soap_credentials_secret_arn=arn:aws:secretsmanager:sa-east-1:<conta>:secret:erp-soap
```

> Receita de estudo: não foi aplicada em nenhuma conta. Ajuste CIDRs, certificados TLS do listener e políticas antes de usar em ambiente real.
