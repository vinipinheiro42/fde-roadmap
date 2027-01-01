"""Grava contestacao sintetica no DynamoDB do LocalStack."""

from __future__ import annotations

import os

import boto3


def resource():
    os.environ.setdefault("AWS_ACCESS_KEY_ID", "test")
    os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "test")
    os.environ.setdefault("AWS_DEFAULT_REGION", "us-east-1")
    return boto3.resource("dynamodb", region_name="us-east-1", endpoint_url="http://127.0.0.1:4566")


def ensure_table():
    dynamodb = resource()
    existing = [table.name for table in dynamodb.tables.all()]
    if "dispute_cases" not in existing:
        table = dynamodb.create_table(
            TableName="dispute_cases",
            KeySchema=[{"AttributeName": "case_id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "case_id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )
        table.wait_until_exists()
    return dynamodb.Table("dispute_cases")


def put_once(case_id: str, status: str) -> str:
    table = ensure_table()
    current = table.get_item(Key={"case_id": case_id}).get("Item")
    if current:
        return current["status"]
    table.put_item(Item={"case_id": case_id, "status": status})
    return status
