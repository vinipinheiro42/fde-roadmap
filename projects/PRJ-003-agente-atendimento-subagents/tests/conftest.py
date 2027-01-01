import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[1]
REPO = PROJECT.parents[1]
sys.path.insert(0, str(PROJECT / "src"))
sys.path.insert(0, str(REPO / "quick-tools" / "PRJ-002-QT-002-synthetic-dispute-data"))

from generate import generate  # noqa: E402


@pytest.fixture(scope="session")
def db_path(tmp_path_factory):
    out = tmp_path_factory.mktemp("p3")
    generate(out, seed=42)
    return out / "contestacao.db"
