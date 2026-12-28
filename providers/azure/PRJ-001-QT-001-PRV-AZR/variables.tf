variable "location" {
  description = "Região Azure."
  type        = string
  default     = "brazilsouth"
}

variable "project_id" {
  description = "ID do projeto FDE (agnóstico de provedor)."
  type        = string
  default     = "PRJ-001"
}

variable "quick_tool_id" {
  description = "ID da quick-tool implantada por esta receita."
  type        = string
  default     = "PRJ-001-QT-001"
}

variable "infrastructure_subnet_id" {
  description = "Subnet delegada a Microsoft.App/environments para o Container Apps Environment interno."
  type        = string
}

variable "private_endpoint_subnet_id" {
  description = "Subnet onde será criado o Private Endpoint do Container Apps Environment."
  type        = string
}

variable "adapter_image" {
  description = "Imagem do adapter Go no Azure Container Registry privado."
  type        = string
}

variable "soap_endpoint" {
  description = "URL interna do ERP legado SOAP."
  type        = string
}

variable "key_vault_id" {
  description = "ID do Key Vault (com acesso privado) que guarda as credenciais do ERP SOAP."
  type        = string
}

variable "soap_credentials_secret_id" {
  description = "ID versionless do segredo no Key Vault com as credenciais do ERP SOAP."
  type        = string
}
