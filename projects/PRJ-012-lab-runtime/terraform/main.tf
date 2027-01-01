terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "2.5.2"
    }
  }
}

resource "local_file" "lab" {
  filename = "${path.module}/applied.txt"
  content  = "terraform_apply_ok"
}
