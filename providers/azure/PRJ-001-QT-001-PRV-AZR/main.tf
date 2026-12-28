# PRJ-001-QT-001-PRV-AZR
# Receita de deploy do Adapter Go REST→SOAP (PRJ-001-QT-001) no Azure:
# Container Apps (environment interno) + Private Endpoint + Key Vault.
#
# Receita de referência para estudo: revise rede, RBAC e custos antes de aplicar.

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.100"
    }
  }
}

provider "azurerm" {
  features {}
}

locals {
  name = lower("${var.project_id}-${replace(var.quick_tool_id, "${var.project_id}-", "")}-prv-azr")
  tags = {
    Project   = var.project_id
    QuickTool = var.quick_tool_id
    Provider  = "PRV-AZR"
    ManagedBy = "terraform"
  }
}

resource "azurerm_resource_group" "adapter" {
  name     = "rg-${local.name}"
  location = var.location
  tags     = local.tags
}

resource "azurerm_log_analytics_workspace" "adapter" {
  name                = "log-${local.name}"
  location            = azurerm_resource_group.adapter.location
  resource_group_name = azurerm_resource_group.adapter.name
  sku                 = "PerGB2018"
  retention_in_days   = 30
  tags                = local.tags
}

# --- Container Apps Environment interno --------------------------------------

resource "azurerm_container_app_environment" "adapter" {
  name                           = "cae-${local.name}"
  location                       = azurerm_resource_group.adapter.location
  resource_group_name            = azurerm_resource_group.adapter.name
  log_analytics_workspace_id     = azurerm_log_analytics_workspace.adapter.id
  infrastructure_subnet_id       = var.infrastructure_subnet_id
  internal_load_balancer_enabled = true
  tags                           = local.tags
}

resource "azurerm_user_assigned_identity" "adapter" {
  name                = "id-${local.name}"
  location            = azurerm_resource_group.adapter.location
  resource_group_name = azurerm_resource_group.adapter.name
  tags                = local.tags
}

# --- Key Vault ----------------------------------------------------------------

resource "azurerm_role_assignment" "kv_secrets_user" {
  scope                = var.key_vault_id
  role_definition_name = "Key Vault Secrets User"
  principal_id         = azurerm_user_assigned_identity.adapter.principal_id
}

resource "azurerm_container_app" "adapter" {
  name                         = "ca-${local.name}"
  container_app_environment_id = azurerm_container_app_environment.adapter.id
  resource_group_name          = azurerm_resource_group.adapter.name
  revision_mode                = "Single"
  tags                         = local.tags

  identity {
    type         = "UserAssigned"
    identity_ids = [azurerm_user_assigned_identity.adapter.id]
  }

  secret {
    name                = "soap-credentials"
    key_vault_secret_id = var.soap_credentials_secret_id
    identity            = azurerm_user_assigned_identity.adapter.id
  }

  ingress {
    external_enabled = false
    target_port      = 8080
    transport        = "http"

    traffic_weight {
      latest_revision = true
      percentage      = 100
    }
  }

  template {
    min_replicas = 1
    max_replicas = 5

    container {
      name   = "adapter"
      image  = var.adapter_image
      cpu    = 0.25
      memory = "0.5Gi"

      env {
        name  = "SOAP_ENDPOINT"
        value = var.soap_endpoint
      }

      env {
        name        = "SOAP_CREDENTIALS"
        secret_name = "soap-credentials"
      }
    }
  }

  depends_on = [azurerm_role_assignment.kv_secrets_user]
}

# --- Private Endpoint ---------------------------------------------------------

resource "azurerm_private_endpoint" "adapter" {
  name                = "pe-${local.name}"
  location            = azurerm_resource_group.adapter.location
  resource_group_name = azurerm_resource_group.adapter.name
  subnet_id           = var.private_endpoint_subnet_id
  tags                = local.tags

  private_service_connection {
    name                           = "psc-${local.name}"
    private_connection_resource_id = azurerm_container_app_environment.adapter.id
    subresource_names              = ["managedEnvironments"]
    is_manual_connection           = false
  }
}

output "adapter_fqdn" {
  description = "FQDN interno do Container App."
  value       = azurerm_container_app.adapter.ingress[0].fqdn
}

output "private_endpoint_ip" {
  value = azurerm_private_endpoint.adapter.private_service_connection[0].private_ip_address
}
