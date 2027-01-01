"""Tool MCP que consulta o legado e grava o evento."""

from __future__ import annotations

from pathlib import Path

from fastmcp import FastMCP

from caseflow import lookup


def build_server(legacy_url: str, db_path: Path) -> FastMCP:
    mcp = FastMCP("prj-039-case")

    @mcp.tool
    def lookup_case(dispute_id: str) -> dict:
        return lookup(legacy_url, dispute_id, db_path)

    return mcp
