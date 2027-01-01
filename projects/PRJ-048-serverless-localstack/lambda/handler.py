import json
import os

import boto3

ENDPOINT = os.environ.get("AWS_ENDPOINT", "http://127.0.0.1:4566")


def client(name):
    return boto3.client(name, endpoint_url=ENDPOINT, region_name="us-east-1")


def handler(event, context):
    body = json.loads(event.get("body") or "{}")
    key = body.get("idempotency_key")
    if not key:
        client("sqs").send_message(QueueUrl=os.environ["DLQ_URL"], MessageBody=json.dumps(body))
        return {"statusCode": 400, "body": json.dumps({"error": "idempotency_key"})}
    table = boto3.resource("dynamodb", endpoint_url=ENDPOINT, region_name="us-east-1").Table(os.environ["TABLE"])
    existing = table.get_item(Key={"idempotency_key": key}).get("Item")
    if existing:
        return {"statusCode": 200, "body": json.dumps({"replayed": True, "idempotency_key": key})}
    table.put_item(Item={"idempotency_key": key, "case_id": body.get("case_id", ""), "note": body.get("note", "")})
    client("sqs").send_message(QueueUrl=os.environ["QUEUE_URL"], MessageBody=json.dumps(body))
    return {"statusCode": 200, "body": json.dumps({"replayed": False, "idempotency_key": key})}
