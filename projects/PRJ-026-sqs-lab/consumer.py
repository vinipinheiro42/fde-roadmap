"""Consome a fila do LocalStack e ignora event_id repetido."""

from __future__ import annotations

import json
import os

import boto3


def client():
    os.environ.setdefault("AWS_ACCESS_KEY_ID", "test")
    os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "test")
    os.environ.setdefault("AWS_DEFAULT_REGION", "us-east-1")
    return boto3.client("sqs", region_name="us-east-1", endpoint_url="http://127.0.0.1:4566")


def drain(queue_url: str) -> list[str]:
    return drain_stats(queue_url)["accepted"]


def drain_stats(queue_url: str) -> dict:
    sqs = client()
    seen: set[str] = set()
    accepted: list[str] = []
    deleted = 0
    while True:
        batch = sqs.receive_message(QueueUrl=queue_url, MaxNumberOfMessages=10, WaitTimeSeconds=1)
        messages = batch.get("Messages", [])
        if not messages:
            break
        for message in messages:
            event_id = json.loads(message["Body"])["event_id"]
            if event_id not in seen:
                seen.add(event_id)
                accepted.append(event_id)
            sqs.delete_message(QueueUrl=queue_url, ReceiptHandle=message["ReceiptHandle"])
            deleted += 1
    return {"accepted": accepted, "deleted": deleted}
