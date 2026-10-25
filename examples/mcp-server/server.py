"""MCP adapter for the pure, local-only add_numbers function."""
import logging

from mcp.server import MCPServer

from calculator import add_numbers as calculate

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

server = MCPServer("local-add-numbers")


@server.tool()
async def add_numbers(a: float, b: float) -> float:
    """Add two finite numbers and return their sum."""
    logger.info("Running add_numbers tool")
    return calculate(a, b)


if __name__ == "__main__":
    # STDIO is the local transport. Do not use print() or other stdout logs:
    # stdout carries MCP JSON-RPC messages.
    server.run(transport="stdio")
