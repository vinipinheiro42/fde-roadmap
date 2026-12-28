# PRJ-001-QT-001-PRV-GCP
# Receita de deploy do Adapter Go REST→SOAP (PRJ-001-QT-001) no GCP:
# Cloud Run com ingress interno + Serverless VPC Access Connector + Secret Manager.
#
# Receita de referência para estudo: revise rede, IAM e custos antes de aplicar.

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.gcp_project
  region  = var.gcp_region
}

locals {
  name = lower("${var.project_id}-${replace(var.quick_tool_id, "${var.project_id}-", "")}-prv-gcp")
  labels = {
    project    = lower(var.project_id)
    quick_tool = lower(var.quick_tool_id)
    provider   = "prv-gcp"
  }
}

resource "google_project_service" "apis" {
  for_each = toset([
    "run.googleapis.com",
    "vpcaccess.googleapis.com",
    "secretmanager.googleapis.com",
  ])
  service            = each.value
  disable_on_destroy = false
}

# --- Identidade do adapter ----------------------------------------------------

resource "google_service_account" "adapter" {
  account_id   = substr(local.name, 0, 30)
  display_name = "Adapter Go ${var.quick_tool_id}"
}

# --- Secret Manager -----------------------------------------------------------

resource "google_secret_manager_secret" "soap_credentials" {
  secret_id = "${local.name}-soap-credentials"
  labels    = local.labels

  replication {
    user_managed {
      replicas {
        location = var.gcp_region
      }
    }
  }

  depends_on = [google_project_service.apis]
}

resource "google_secret_manager_secret_iam_member" "adapter_access" {
  secret_id = google_secret_manager_secret.soap_credentials.id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${google_service_account.adapter.email}"
}

# --- VPC Connector ------------------------------------------------------------

resource "google_vpc_access_connector" "adapter" {
  name          = substr(local.name, 0, 25)
  region        = var.gcp_region
  network       = var.network
  ip_cidr_range = var.connector_subnet_cidr
  min_instances = 2
  max_instances = 3

  depends_on = [google_project_service.apis]
}

# --- Cloud Run privado --------------------------------------------------------

resource "google_cloud_run_v2_service" "adapter" {
  name     = local.name
  location = var.gcp_region
  labels   = local.labels

  # Aceita apenas tráfego interno (VPC / Private Service Connect / balanceador interno).
  ingress = "INGRESS_TRAFFIC_INTERNAL_ONLY"

  template {
    service_account = google_service_account.adapter.email

    vpc_access {
      connector = google_vpc_access_connector.adapter.id
      egress    = "ALL_TRAFFIC"
    }

    scaling {
      min_instance_count = 1
      max_instance_count = 5
    }

    containers {
      image = var.adapter_image

      ports {
        container_port = 8080
      }

      env {
        name  = "SOAP_ENDPOINT"
        value = var.soap_endpoint
      }

      env {
        name = "SOAP_CREDENTIALS"
        value_source {
          secret_key_ref {
            secret  = google_secret_manager_secret.soap_credentials.secret_id
            version = "latest"
          }
        }
      }

      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
    }
  }

  depends_on = [google_secret_manager_secret_iam_member.adapter_access]
}

resource "google_cloud_run_v2_service_iam_member" "invokers" {
  for_each = toset(var.platform_invoker_members)
  name     = google_cloud_run_v2_service.adapter.name
  location = google_cloud_run_v2_service.adapter.location
  role     = "roles/run.invoker"
  member   = each.value
}

output "adapter_uri" {
  description = "URI interna do Cloud Run (acessível só pela rede privada)."
  value       = google_cloud_run_v2_service.adapter.uri
}

output "soap_credentials_secret" {
  value = google_secret_manager_secret.soap_credentials.id
}
