import json

from consumer import client, drain_stats


def main() -> None:
    sqs = client()
    url = sqs.create_queue(QueueName="fde-disputes")["QueueUrl"]
    for event_id in ("e1", "e1", "e2"):
        sqs.send_message(QueueUrl=url, MessageBody=json.dumps({"event_id": event_id}))
    stats = drain_stats(url)
    if stats["accepted"] != ["e1", "e2"] or stats["deleted"] != 3:
        raise SystemExit(f"inesperado: {stats}")
    print("sqs_lab_ok", stats["accepted"])


if __name__ == "__main__":
    main()
