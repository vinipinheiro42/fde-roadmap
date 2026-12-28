# PRJ-001-QT-001-PRV-AZR — Adapter Go no Azure

**Quick-tool:** [`PRJ-001-QT-001`](../../../quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) · **Projeto:** `PRJ-001`

## Arquitetura

- **Container Apps:** o adapter Go roda em um *Container Apps Environment* com balanceador interno (`internal_load_balancer_enabled = true`) e ingress `external_enabled = false`, dentro da VNet do cliente.
- **Private Endpoint:** expõe o environment gerenciado para a rede privada (e para a plataforma via peering/ExpressRoute), sem endpoint público.
- **Key Vault:** as credenciais do ERP SOAP são referenciadas do Key Vault por uma *user-assigned managed identity* com o papel `Key Vault Secrets User`; nada fica em texto plano.
- **Log Analytics:** logs do environment com retenção de 30 dias.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `main.tf` | Resource group, Log Analytics, environment interno, identity, Container App, Private Endpoint e RBAC do Key Vault |
| `variables.tf` | Região, subnets, imagem, endpoint SOAP e IDs do Key Vault/segredo |

## Uso (referência)

```bash
terraform init
terraform plan \
  -var infrastructure_subnet_id=/subscriptions/<sub>/.../subnets/cae \
  -var private_endpoint_subnet_id=/subscriptions/<sub>/.../subnets/pe \
  -var adapter_image=<registry>.azurecr.io/prj-001-qt-001:latest \
  -var soap_endpoint=https://erp.interno.example/soap \
  -var key_vault_id=/subscriptions/<sub>/.../vaults/<kv> \
  -var soap_credentials_secret_id=https://<kv>.vault.azure.net/secrets/erp-soap
```

> Receita de estudo: não foi aplicada em nenhuma assinatura Azure.
