#!/usr/bin/env bash
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
export AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_DEFAULT_REGION=us-east-1

opencode --version | grep -q .
aws --endpoint-url http://127.0.0.1:4566 s3 ls s3://fde-lab | grep -q hello.txt
curl -sf 'http://127.0.0.1:4443/storage/v1/b?project=fde-lab' | grep -q fde-lab
python3 - <<'PY'
from azure.storage.blob import BlobServiceClient
conn = "DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;BlobEndpoint=http://127.0.0.1:10000/devstoreaccount1;"
data = BlobServiceClient.from_connection_string(conn).get_blob_client("fdelab", "hello.txt").download_blob().readall()
assert data == b"lab"
print("labs_ok")
PY
