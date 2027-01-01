#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
sudo docker exec redpanda rpk topic delete dispute-contract >/dev/null 2>&1 || true
sudo docker exec redpanda rpk topic create dispute-contract -p 1 >/dev/null
printf '%s\n' \
  '{"event_id":"c1","amount":10}' \
  '{"event_id":"c1","amount":10}' \
  '{"amount":3}' \
  '{"event_id":"c3"}' \
  '{"event_id":"c2","amount":20}' \
  | sudo docker exec -i redpanda rpk topic produce dispute-contract >/dev/null
dotnet run --project "$root/dotnet/Consumer.csproj" -- --consume
(cd "$root/java" && mvn -q -DskipTests package && java -jar target/prj047-0.1.0.jar --consume)
python3 - <<'PY'
import json
dotnet = json.load(open("/tmp/dotnet-accepted.json"))
java = json.load(open("/tmp/java-accepted.json"))
assert dotnet == ["c1", "c2"], dotnet
assert java == ["c1", "c2"], java
print("contract_ok")
PY
