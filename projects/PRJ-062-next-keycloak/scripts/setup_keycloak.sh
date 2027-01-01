#!/usr/bin/env bash
set -euo pipefail
docker_cmd=(docker)
if ! docker info >/dev/null 2>&1; then
  docker_cmd=(sudo docker)
fi
for i in $(seq 1 40); do
  curl -sf http://127.0.0.1:8080/realms/master >/dev/null && break
  sleep 2
done
admin=$(curl -sf -X POST http://127.0.0.1:8080/realms/master/protocol/openid-connect/token \
  -d grant_type=password -d client_id=admin-cli -d username=admin -d password=admin \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["access_token"])')
auth="Authorization: Bearer ${admin}"
curl -sf -X POST http://127.0.0.1:8080/admin/realms -H "$auth" -H 'Content-Type: application/json' \
  -d '{"realm":"fde","enabled":true}' >/dev/null || true
profile=$(curl -sf http://127.0.0.1:8080/admin/realms/fde/users/profile -H "$auth")
python3 -c 'import json,sys; profile=json.loads(sys.argv[1]); profile["unmanagedAttributePolicy"]="ENABLED"; print(json.dumps(profile))' "$profile" > /tmp/kc-profile.json
curl -sf -X PUT http://127.0.0.1:8080/admin/realms/fde/users/profile -H "$auth" -H 'Content-Type: application/json' \
  --data @/tmp/kc-profile.json >/dev/null
curl -sf -X POST http://127.0.0.1:8080/admin/realms/fde/clients -H "$auth" -H 'Content-Type: application/json' \
  -d '{"clientId":"portal","enabled":true,"publicClient":true,"directAccessGrantsEnabled":true,"redirectUris":["http://127.0.0.1:3000/*"]}' >/dev/null || true
curl -sf -X POST http://127.0.0.1:8080/admin/realms/fde/users -H "$auth" -H 'Content-Type: application/json' \
  -d '{"username":"banco","enabled":true,"email":"banco@example.local","emailVerified":true,"firstName":"Banco","lastName":"Lab","attributes":{"tenant":["banco-lab"]}}' >/dev/null || true
uid=$(curl -sf http://127.0.0.1:8080/admin/realms/fde/users?username=banco -H "$auth" | python3 -c 'import json,sys; print(json.load(sys.stdin)[0]["id"])')
curl -sf -X PUT "http://127.0.0.1:8080/admin/realms/fde/users/${uid}" -H "$auth" -H 'Content-Type: application/json' \
  -d '{"username":"banco","enabled":true,"email":"banco@example.local","emailVerified":true,"firstName":"Banco","lastName":"Lab","attributes":{"tenant":["banco-lab"]},"requiredActions":[]}'
curl -sf -X PUT "http://127.0.0.1:8080/admin/realms/fde/users/${uid}/reset-password" -H "$auth" -H 'Content-Type: application/json' \
  -d '{"type":"password","value":"lab-local","temporary":false}'
cid=$(curl -sf "http://127.0.0.1:8080/admin/realms/fde/clients?clientId=portal" -H "$auth" | python3 -c 'import json,sys; print(json.load(sys.stdin)[0]["id"])')
curl -sf -X POST "http://127.0.0.1:8080/admin/realms/fde/clients/${cid}/protocol-mappers/models" -H "$auth" -H 'Content-Type: application/json' \
  -d '{"name":"tenant","protocol":"openid-connect","protocolMapper":"oidc-usermodel-attribute-mapper","config":{"user.attribute":"tenant","claim.name":"tenant","jsonType.label":"String","access.token.claim":"true","userinfo.token.claim":"true"}}' >/dev/null || true
echo keycloak_ready
