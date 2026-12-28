# PRJ-001-QT-001-PRV-GCP — Adapter Go no GCP

**Quick-tool:** [`PRJ-001-QT-001`](../../../quick-tools/PRJ-001-QT-001-go-soap-rest-adapter/README.md) · **Projeto:** `PRJ-001`

## Arquitetura

- **Cloud Run privado:** o serviço usa `INGRESS_TRAFFIC_INTERNAL_ONLY`, então só aceita chamadas vindas da rede interna, de Private Service Connect ou de um balanceador interno. A invocação exige `roles/run.invoker` para as service accounts da plataforma.
- **Serverless VPC Access Connector:** dá ao Cloud Run saída para a VPC do cliente, onde está o ERP legado SOAP, com todo o tráfego de saída passando pela VPC (`ALL_TRAFFIC`).
- **Secret Manager:** as credenciais do ERP SOAP ficam em um segredo com réplica regional e são montadas como variável de ambiente via `secret_key_ref`. Só a service account do adapter pode lê-las.
- **Service account dedicada** com o mínimo de permissões.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `main.tf` | APIs, service account, segredo, VPC connector, Cloud Run e IAM de invocação |
| `variables.tf` | Projeto, região, VPC, CIDR do connector, imagem, endpoint SOAP e invocadores |

## Uso (referência)

```bash
terraform init
terraform plan \
  -var gcp_project=<projeto-gcp> \
  -var network=<vpc-do-cliente> \
  -var adapter_image=southamerica-east1-docker.pkg.dev/<projeto-gcp>/fde/prj-001-qt-001:latest \
  -var soap_endpoint=https://erp.interno.example/soap
```

Depois do apply, adicione a versão do segredo com as credenciais reais (fora do Terraform, para não gravar segredo no state):

```bash
gcloud secrets versions add <nome-do-segredo> --data-file=-
```

> Receita de estudo: não foi aplicada em nenhum projeto GCP.
