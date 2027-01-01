import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "PRJ-006-QT-001-ingest-harmonize"))
from ingest import ingest
from resolve import quality, resolve


def test_marina_records_merge_on_phone():
    groups = resolve(ingest("federated"))
    marina = groups["11988881001"]
    assert len(marina) == 3
    assert quality(groups)["merged_groups"] >= 1
