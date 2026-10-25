import asyncio
from contextlib import asynccontextmanager
from pathlib import Path
import sys
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

EXAMPLE_DIR = Path(__file__).resolve().parents[1]
SERVER_PATH = EXAMPLE_DIR / "server.py"


@asynccontextmanager
async def local_mcp_session():
    """Run one disposable local MCP server and client for a test's lifetime."""
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
        cwd=str(EXAMPLE_DIR),
    )
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            yield session


class LocalStdioMCPIntegrationTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovers_and_calls_the_expected_tool_over_local_stdio(self):
        async with local_mcp_session() as session:
            response = await session.list_tools()
            self.assertEqual([tool.name for tool in response.tools], ["add_numbers"])

            result = await session.call_tool(
                "add_numbers", arguments={"a": 2, "b": 3}
            )
            self.assertFalse(result.is_error)
            self.assertEqual(result.structured_content["result"], 5.0)

    async def test_five_bounded_concurrent_calls_use_only_local_synthetic_inputs(self):
        async with local_mcp_session() as session:
            pairs = [(index, index + 0.5) for index in range(5)]
            results = await asyncio.gather(
                *(
                    session.call_tool(
                        "add_numbers", arguments={"a": first, "b": second}
                    )
                    for first, second in pairs
                )
            )
            self.assertTrue(all(not result.is_error for result in results))
            self.assertEqual(
                [result.structured_content["result"] for result in results],
                [first + second for first, second in pairs],
            )


if __name__ == "__main__":
    unittest.main()
