import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(REPO / "quick-tools" / "PRJ-002-QT-001-soap-legacy-simulator"))

from simulator import DEFAULT_DISPUTES, SimulatorState, serve  # noqa: E402
from caseflow import lookup, span_names  # noqa: E402
from evals import score  # noqa: E402
from mcp_tool import build_server  # noqa: E402


def test_legacy_stream_mcp_eval_and_trace(tmp_path: Path):
    server = serve("127.0.0.1", 0, SimulatorState(dict(DEFAULT_DISPUTES)))
    port = server.server_address[1]
    url = f"http://127.0.0.1:{port}/soap"
    db = tmp_path / "cases.duckdb"
    try:
        mcp = build_server(url, db)
        first = asyncio.run(mcp.call_tool("lookup_case", {"dispute_id": "DSP-2026-001"}))
        second = lookup(url, "DSP-2026-002", db)
        results = [
            {"dispute_id": "DSP-2026-001", "status": first.structured_content["status"]},
            {"dispute_id": "DSP-2026-002", "status": second["status"]},
        ]
        assert score(results)["ok"] is True
        assert "legacy.soap" in span_names()
        assert "case.lookup" in span_names()
    finally:
        server.shutdown()
