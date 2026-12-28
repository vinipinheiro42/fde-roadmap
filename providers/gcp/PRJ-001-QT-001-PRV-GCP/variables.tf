variable "gcp_project" {
  description = "ID do projeto GCP."
  type        = string
}

variable "gcp_region" {
  description = "Região GCP."
  type        = string
  default     = "southamerica-east1"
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

variable "network" {
  description = "Nome da VPC do cliente."
  type        = string
}

variable "connector_subnet_cidr" {
  description = "CIDR /28 dedicado ao Serverless VPC Access Connector."
  type        = string
  default     = "10.8.0.0/28"
}

variable "adapter_image" {
  description = "Imagem do adapter Go no Artifact Registry (ex.: southamerica-east1-docker.pkg.dev/<projeto>/fde/prj-001-qt-001:<tag>)."
  type        = string
}

variable "soap_endpoint" {
  description = "URL interna do ERP legado SOAP."
  type        = string
}

variable "platform_invoker_members" {
  description = "Service accounts da plataforma autorizadas a invocar o Cloud Run (roles/run.invoker)."
  type        = list(string)
  default     = []
}
