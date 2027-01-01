#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../../" && pwd)"
PROJECT="$ROOT/projects/PRJ-002-contestacao-cartao-lastmile"
DATA="$PROJECT/data"
CLIENT="${1:-banco-aurora}"

python3 "$ROOT/quick-tools/PRJ-002-QT-002-synthetic-dispute-data/generate.py" --out "$DATA" --client "$CLIENT"
python3 "$ROOT/quick-tools/PRJ-002-QT-001-soap-legacy-simulator/simulator.py" --data "$DATA/disputes.json" --port 8090 &
SOAP_PID=$!
sleep 0.3
(
  cd "$ROOT/quick-tools/PRJ-001-QT-001-go-soap-rest-adapter"
  SOAP_ENDPOINT=http://127.0.0.1:8090/soap LISTEN_ADDR=127.0.0.1:8081 go run ./cmd/adapter
) &
ADAPTER_PID=$!
sleep 0.5
cd "$PROJECT/src"
ADAPTER_URL=http://127.0.0.1:8081 DB_PATH="$DATA/contestacao.db" python3 app.py &
API_PID=$!

cleanup() {
  kill "$SOAP_PID" "$ADAPTER_PID" "$API_PID" 2>/dev/null || true
}
trap cleanup EXIT
echo "lab up: soap :8090 adapter :8081 api :8080 client=$CLIENT"
wait
