variable "aws_region" {
  description = "Região AWS onde o adapter será implantado."
  type        = string
  default     = "sa-east-1"
}

variable "project_id" {
  description = "ID do projeto (agnóstico de provedor)."
  type        = string
  default     = "PRJ-001"
}

variable "quick_tool_id" {
  description = "ID da quick-tool implantada por esta receita."
  type        = string
  default     = "PRJ-001-QT-001"
}

variable "vpc_id" {
  description = "VPC privada do cliente onde rodam o adapter e o ERP legado."
  type        = string
}

variable "private_subnet_ids" {
  description = "Subnets privadas (sem rota para Internet Gateway) para as tasks Fargate e o endpoint PrivateLink."
  type        = list(string)
}

variable "adapter_image" {
  description = "Imagem do adapter Go no ECR privado (ex.: <account>.dkr.ecr.<region>.amazonaws.com/prj-001-qt-001:<tag>)."
  type        = string
}

variable "soap_endpoint" {
  description = "URL interna do ERP legado SOAP."
  type        = string
}

variable "soap_credentials_secret_arn" {
  description = "ARN do segredo no AWS Secrets Manager com as credenciais do ERP SOAP (nunca em texto plano)."
  type        = string
}

variable "platform_principal_arns" {
  description = "Principals da plataforma autorizados a consumir o endpoint service PrivateLink."
  type        = list(string)
  default     = []
}

variable "desired_count" {
  description = "Número de tasks do adapter."
  type        = number
  default     = 2
}

variable "adapter_timeout_ms" {
  description = "Timeout de cada chamada ao ERP SOAP, em milissegundos."
  type        = number
  default     = 800
}
