#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
(cd "$root/lambda" && zip -q -r "$root/terraform/intake.zip" handler.py)
cd "$root/terraform"
terraform init -input=false
gateway="$(sudo docker network inspect bridge --format '{{range .IPAM.Config}}{{.Gateway}}{{end}}')"
terraform apply -auto-approve -var "lambda_endpoint=http://${gateway}:4566"
