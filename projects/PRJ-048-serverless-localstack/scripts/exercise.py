"""Invoca a Lambda no LocalStack e confere idempotencia e DLQ."""

from __future__ import annotations

import json
import os

import boto3

ENDPOINT = "http://127.0.0.1:4566"


def client(name):
    os.environ.setdefault("AWS_ACCESS_KEY_ID", "test")
    os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "test")
    return boto3.client(name, endpoint_url=ENDPOINT, region_name="us-east-1")


def invoke(payload: dict) -> dict:
    raw = client("lambda").invoke(
        FunctionName="prj048-intake",
        Payload=json.dumps({"body": json.dumps(payload)}).encode(),
    )
    body = json.loads(raw["Payload"].read())
    return json.loads(body["body"])


def main() -> None:
    key = "k-" + os.urandom(4).hex()
    first = invoke({"idempotency_key": key, "case_id": "DSP-1"})
    second = invoke({"idempotency_key": key, "case_id": "DSP-1"})
    bad = client("lambda").invoke(
        FunctionName="prj048-intake",
        Payload=json.dumps({"body": json.dumps({"case_id": "DSP-2"})}).encode(),
    )
    bad_body = json.loads(json.loads(bad["Payload"].read())["body"])
    queue = client("sqs").get_queue_url(QueueName="dispute-events")["QueueUrl"]
    dlq = client("sqs").get_queue_url(QueueName="dispute-dlq")["QueueUrl"]
    messages = client("sqs").receive_message(QueueUrl=queue, MaxNumberOfMessages=10, WaitTimeSeconds=2).get("Messages", [])
    dead = client("sqs").receive_message(QueueUrl=dlq, MaxNumberOfMessages=10, WaitTimeSeconds=2).get("Messages", [])
    assert first["replayed"] is False
    assert second["replayed"] is True
    assert bad_body["error"] == "idempotency_key"
    assert any(key in message["Body"] for message in messages)
    assert len(dead) >= 1
    print("serverless_ok")


if __name__ == "__main__":
    main()
