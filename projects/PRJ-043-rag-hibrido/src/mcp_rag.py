"""Expoe a busca hibrida como tool FastMCP."""

from fastmcp import FastMCP

from rag import answer


def build_server() -> FastMCP:
    mcp = FastMCP("prj-043-rag")

    @mcp.tool
    def search_policy(query: str) -> dict:
        return answer(query)

    return mcp
