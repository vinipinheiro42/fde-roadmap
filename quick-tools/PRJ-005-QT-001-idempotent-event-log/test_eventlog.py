from pathlib import Path

from eventlog import EventLog, IdempotentConsumer


def test_duplicate_event_has_single_effect(tmp_path: Path):
    log = EventLog(tmp_path / "events.jsonl")
    event = {"event_id": "evt-1", "merchant": "loja-a", "amount": 10}
    log.append(event)
    log.append(event)
    consumer = IdempotentConsumer()
    consumer.consume(log.read_all(), lambda e: None)
    assert len(consumer.effects) == 1


def test_handler_error_goes_to_dlq(tmp_path: Path):
    consumer = IdempotentConsumer()

    def boom(_event):
        raise ValueError("bad event")

    consumer.consume([{"event_id": "evt-2"}], boom)
    assert consumer.dlq and not consumer.effects
