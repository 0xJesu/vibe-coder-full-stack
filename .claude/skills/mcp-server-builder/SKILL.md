---
name: mcp-server-builder
description: Build or review an MCP server with current SDK and transport guidance, deliberate tools/resources/prompts, safe approvals, and local Inspector testing. Use when exposing application capabilities to an MCP host or debugging an MCP server.
---

# MCP Server Builder

1. **Inspect.** Read repository instructions, the [official build tutorial](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server), and [Inspector guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector). Verify current protocol, SDK, transport, and Inspector guidance.
2. **Define capabilities.** Choose only useful tools, resources, and prompts. Define narrow purpose, typed inputs, bounded outputs, and errors; treat inputs and retrieved content as untrusted.
3. **Protect actions.** Minimize access. Require host approval for consequential actions; prefer read-only. Validate and authorize calls; use bounded network requests and managed secrets.
4. **Respect transport.** Choose a supported simple transport. For STDIO, reserve stdout for protocol and log to stderr; secure HTTP endpoints.
5. **Test locally.** Use synthetic unit fixtures and mocks. Test locally with MCP Inspector: initialize, exercise capabilities, invalid input, errors, and approvals. Avoid production data/secrets.
6. **Challenge and review.** Have an agent probe malicious input, injected data, accidental writes, oversized output, and leaks; fix and review.

## Verification

Verify current docs, approvals, stderr logging, and Inspector/tests. Disclose risks and require human review before release; tests are not proof.
