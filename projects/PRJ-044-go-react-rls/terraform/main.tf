terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "2.5.2"
    }
  }
}

resource "local_file" "release" {
  filename = "${path.module}/applied.txt"
  content  = "prj044 helm release recorded locally\n"
}
