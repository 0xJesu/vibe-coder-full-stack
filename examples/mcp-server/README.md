# Minimal local MCP server

This Python 3.10+ example exposes one deterministic tool, `add_numbers(a, b)`, which validates two finite numeric inputs and returns their sum. It makes no network requests, reads no external data, writes no files, and needs no credentials. The server is for local use only; it does not configure or deploy a remote service.

## SDK and transport

The adapter is pinned to `mcp==2.3.0` in `pyproject.toml`. The supplied official [MCP server build guide](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server) says Python 3.10+ and MCP Python SDK 2.0.0+; its Python example documents `from mcp.server import MCPServer`, `@server.tool()`, and `server.run(transport="stdio")`. This example uses that documented API and pins a concrete 2.x release rather than relying on an unbounded latest version. Before upgrading, check the guide for the current SDK version and Python API, then update the pin and run the adapter tests.

## Install and run locally

Install [uv](https://docs.astral.sh/uv/) if needed. From this directory:

```sh
uv sync --locked
uv run server.py
```

The server waits for MCP JSON-RPC messages on standard input. Stop it with Ctrl+C. Do not use `print()` or write diagnostics to stdout: for stdio, stdout carries the protocol stream. Python logging defaults to stderr in this adapter.

## Run unit and integration tests

From this directory, the first command installs the locked local MCP SDK. The suite includes pure unit tests, a local stdio client/server integration test, and a bounded check with five concurrent synthetic requests against the local server only:

```sh
uv sync --locked
uv run python -m unittest discover -s tests -v
```

If only the SDK-independent pure logic tests are needed, run `python3 -m unittest discover -s tests -p 'test_calculator.py' -v`.

## Try it with MCP Inspector

The official [MCP Inspector guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector) currently states Node.js 22.19.0 or newer and documents `npx` use; check the live guide and local environment before class. In another terminal, from this directory, launch the Inspector with the local server command as its stdio child process:

```sh
npx -y @modelcontextprotocol/inspector uv run --directory "$PWD" server.py
```

Open the local Inspector URL it prints, connect to the server, find `add_numbers`, call it with inputs such as `a=2` and `b=3`, and confirm the result. Also try an invalid value if the UI allows it. This is the manual end-to-end client-to-tool check. Both programs run locally; do not expose them publicly or connect real credentials/data.
