# Runtime de laboratorio

- Kubernetes: cluster kind local. O Deployment `attend-runtime` ficou Ready com a imagem `prj010-lab` carregada no no. Nao e cluster de cliente.
- Terraform: `apply` local criou `applied.txt`. AWS, GCP e Azure nao foram aplicados.
- Modelo: `hf-internal-testing/tiny-random-gpt2` gerou texto. O checkpoint e aleatorio e a saida nao serve para atendimento.
- Bedrock nao foi chamado.
