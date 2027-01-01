"""Cria a rota POST /events no API Gateway do LocalStack e envia um caso."""

from __future__ import annotations

import json
import os
import urllib.request

import boto3

ENDPOINT = "http://127.0.0.1:4566"


def main() -> None:
    os.environ.setdefault("AWS_ACCESS_KEY_ID", "test")
    os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "test")
    api = boto3.client("apigateway", endpoint_url=ENDPOINT, region_name="us-east-1")
    lam = boto3.client("lambda", endpoint_url=ENDPOINT, region_name="us-east-1")
    rest = api.create_rest_api(name="prj048")
    api_id = rest["id"]
    root = api.get_resources(restApiId=api_id)["items"][0]["id"]
    resource = api.create_resource(restApiId=api_id, parentId=root, pathPart="events")
    api.put_method(restApiId=api_id, resourceId=resource["id"], httpMethod="POST", authorizationType="NONE")
    arn = lam.get_function(FunctionName="prj048-intake")["Configuration"]["FunctionArn"]
    uri = f"arn:aws:apigateway:us-east-1:lambda:path/2015-03-31/functions/{arn}/invocations"
    api.put_integration(
        restApiId=api_id,
        resourceId=resource["id"],
        httpMethod="POST",
        type="AWS_PROXY",
        integrationHttpMethod="POST",
        uri=uri,
    )
    api.create_deployment(restApiId=api_id, stageName="lab")
    url = f"{ENDPOINT}/restapis/{api_id}/lab/_user_request_/events"
    request = urllib.request.Request(
        url,
        data=json.dumps({"idempotency_key": "k-api", "case_id": "DSP-9"}).encode(),
        method="POST",
    )
    request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, timeout=10) as response:
        body = json.loads(response.read())
    if body.get("idempotency_key") != "k-api":
        raise SystemExit(body)
    print("apigateway_ok")


if __name__ == "__main__":
    main()
