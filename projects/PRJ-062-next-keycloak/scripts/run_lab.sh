#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
bash "$root/scripts/setup_keycloak.sh" >/dev/null
token=$(curl -sf -X POST http://127.0.0.1:8080/realms/fde/protocol/openid-connect/token \
  -d grant_type=password -d client_id=portal -d username=banco -d password=lab-local -d scope=openid \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["access_token"])')
code=$(curl -s -o /tmp/prj062-noauth.json -w '%{http_code}' http://127.0.0.1:3000/api/cases)
test "$code" = "401"
body=$(curl -sf http://127.0.0.1:3000/api/cases -H "Authorization: Bearer ${token}")
echo "$body" | grep -q DSP-B1
echo "$body" | grep -vq DSP-S1
echo next_keycloak_ok
