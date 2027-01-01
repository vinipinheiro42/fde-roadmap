import json

from consumer import client, drain


def main() -> None:
    sqs = client()
    url = sqs.create_queue(QueueName="fde-disputes")["QueueUrl"]
    for event_id in ("e1", "e1", "e2"):
        sqs.send_message(QueueUrl=url, MessageBody=json.dumps({"event_id": event_id}))
    accepted = drain(url)
    if accepted != ["e1", "e2"]:
        raise SystemExit(f"inesperado: {accepted}")
    print("sqs_lab_ok", accepted)


if __name__ == "__main__":
    main()
