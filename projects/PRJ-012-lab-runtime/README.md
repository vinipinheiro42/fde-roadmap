# PRJ-012 — Runtime de laboratorio

Fecha o que deu para executar: workload Ready no kind, Terraform apply local e uma chamada a modelo local pequeno.

## Como rodar

```bash
python3 -m pip install torch transformers pytest
python3 -m pytest -q quick-tools/PRJ-012-QT-001-local-model
python3 -m pytest -q quick-tools/PRJ-012-QT-002-provider-compare
terraform -chdir=projects/PRJ-012-lab-runtime/terraform init
terraform -chdir=projects/PRJ-012-lab-runtime/terraform apply -auto-approve
```

O deploy no kind esta em `docs/runtime.md`.
