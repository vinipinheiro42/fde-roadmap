import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[1]
REPO = PROJECT.parents[1]
SRC = PROJECT / "src"
GEN = REPO / "quick-tools" / "PRJ-002-QT-002-synthetic-dispute-data"

for path in (str(SRC), str(GEN)):
    if path not in sys.path:
        sys.path.insert(0, path)

from generate import generate  # noqa: E402


@pytest.fixture(scope="session")
def db_path(tmp_path_factory):
    out = tmp_path_factory.mktemp("data")
    generate(out, seed=42, client_id="banco-aurora")
    return out / "contestacao.db"
