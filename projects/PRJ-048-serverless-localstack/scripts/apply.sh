#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
(cd "$root/lambda" && zip -q -r "$root/terraform/intake.zip" handler.py)
cd "$root/terraform"
terraform init -input=false
terraform apply -auto-approve
