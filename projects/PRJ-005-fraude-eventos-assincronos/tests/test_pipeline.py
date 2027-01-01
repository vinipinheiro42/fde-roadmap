import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools" / "PRJ-005-QT-001-idempotent-event-log"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from eventlog import EventLog
from pipeline import run_triage


def test_duplicate_and_ranking(tmp_path):
    events = tmp_path / "events.jsonl"
    log = EventLog(events)
    log.append({"event_id": "e1", "merchant": "loja-fria", "label": "ok"})
    log.append({"event_id": "e2", "merchant": "loja-quente", "label": "fraud"})
    log.append({"event_id": "e2", "merchant": "loja-quente", "label": "fraud"})
    result = run_triage(events, tmp_path / "cases.json")
    assert len(result["dossiers"]) == 2
    assert result["dossiers"][0]["merchant"] == "loja-quente"
    assert result["dossiers"][0]["action"] == "prepare_dossier_only"
    assert result["chain_ok"] is True
