import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from mcp_rag import build_server
from rag import answer, grounded


def test_hybrid_search_returns_the_deadline_policy():
    result = answer("qual o prazo da contestacao")
    assert "30 dias" in result["answer"]
    assert grounded(result["answer"], result["sources"])


def test_mcp_tool_returns_a_grounded_answer():
    mcp = build_server()
    result = asyncio.run(mcp.call_tool("search_policy", {"query": "prazo contestacao"}))
    body = result.structured_content
    assert "30 dias" in body["answer"]
    assert grounded(body["answer"], body["sources"])
