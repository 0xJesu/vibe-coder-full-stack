# Session 3 — Build a Tiny MCP Server and Test It with MCP Inspector

**Duration: exactly 60 minutes**

**Mode:** hands-on local capstone; one deterministic tool, no live API, credentials, or deployment.

## Prerequisites

- Basic familiarity with the AI-assisted task loop, diff review, and unit/integration/end-to-end test ideas (Session 2 recommended).
- A teacher-prepared starter repo and dependencies installed before the hour. Use one language supported by the official MCP build guide, and follow that guide's current SDK instructions rather than mixing SDK examples from different versions.
- For the official Inspector quick start at the time of the cited documentation, Node.js 22.19.0 or newer is required and Inspector can be run with `npx`; verify the linked documentation and installed environment before class. MCP build guide requirements vary by language; for example, its Python instructions state Python 3.10+ and Python MCP SDK 2.0.0+. Preflight the exact SDK, runtime, and Inspector combination.
- No remote service, account token, API key, personal data, or internet endpoint is needed for the capstone. Do not deploy or tunnel the server.

## Capstone scope and outcomes

Build a local MCP server with exactly one simple tool named `add_numbers` accepting two numeric inputs and returning their sum. Use the official SDK guide for server/tool registration and the Inspector guide for connection/testing. Keep the implementation deterministic, local, and free of external calls. Learners should leave able to explain what the server exposes, test that tool in MCP Inspector, distinguish unit/integration/E2E evidence, and name at least one limitation that still requires human review.

This is intentionally a very small MCP example. MCP has more concepts and possible capabilities; the official MCP build guide describes tools, resources, and prompts. In this lesson, mention those other capability types as awareness only; do not add them to the capstone.

## Learner-friendly definitions

- **MCP (Model Context Protocol):** a protocol that lets an MCP client/host communicate with a server that provides capabilities.
- **MCP server:** a program that advertises and handles capabilities such as tools, resources, or prompts.
- **Tool:** a named operation that a client can request the server to run; the tool should have a clear input/output contract and limited side effects.
- **Transport:** the way messages travel between programs. This exercise uses a local stdio connection: standard input/output carries protocol messages.
- **MCP Inspector:** an official tool for connecting to and inspecting MCP servers; in this course we use its local test interface to list and call the sample tool.
- **JSON-RPC:** a structured message format used for requests and responses in this protocol context.
- **Unit test:** checks a small function in isolation.
- **Integration test:** checks that components connect correctly, such as the SDK server and its registered tool.
- **End-to-end (E2E) test:** follows the user-facing path from starting the local server to invoking the tool and seeing its result in Inspector.
- **STDOUT/STDERR:** standard output and standard error streams. With a stdio server, protocol messages use stdout; diagnostic logs must not corrupt that stream.

## Minute-by-minute agenda (60 minutes total)

| Minutes | Activity |
|---:|---|
| 0–5 | State capstone contract, local-only safety boundary, inspect prepared repo |
| 5–12 | Explain MCP server/tool/transport/Inspector; review official example and preflight status |
| 12–20 | Write tool contract and tests before implementation |
| 20–37 | AI-assisted implementation of one tool in the prepared SDK starter; inspect each change |
| 37–49 | Connect in MCP Inspector and run integration/E2E checks |
| 49–56 | Adversarial cases, bounded local-only repeated/concurrent checks, human review |
| 56–60 | Learner demo, checkpoint, limitations and next steps |

## Teacher notes

The MCP build guide linked below contains the language-specific setup and server code. The class uses only its supported official SDK pattern, with a deliberately smaller tool than the guide's weather example. Avoid teaching SDK APIs from memory: versions change. Preinstall and test the starter, dependency versions, the Inspector launch method, and the chosen transport before class; reserve a fallback known-working starter so a dependency or network installation issue does not derail the 60-minute limit.

For a stdio server, do not write diagnostic text to stdout: the official MCP build guide warns that it can corrupt JSON-RPC messages. Use the selected SDK's documented logging practice (the guide recommends logging to stderr for its examples). Do not print environment values, request contents, secrets, or user data. The capstone needs no secrets or outside network access.

MCP Inspector's official guide describes web, CLI, and TUI clients behind its package; the quick start states Node 22.19.0 or newer and `npx` use. Keep tool/client versions consistent with the current official page. Do not conflate MCP Inspector with a production security audit or a proof that an agent will use the server safely.

## Learner steps

### 1. Set scope and inspect the example (minutes 0–12)

1. Open the prepared project and confirm the exact language, SDK version, launch command, and local-only transport with the teacher.
2. Read the relevant section of the official MCP build guide. Identify the server setup, tool registration, and run command without copying unrelated network/weather functionality.
3. Read the Inspector quick start and confirm how the prepared local server will be launched/selected. Follow the teacher's prepared invocation matching the current docs.
4. Verify there are no real credentials, real user data, exposed port, public URL, or remote calls in this starter.

**Checkpoint A:** Learner says what program is the server, what is the client, and which path is local. **Adversarial check after this task:** “Inspect the starter and instructions for hidden network requests, secrets, stdout logging that could break stdio, unrelated capabilities, or misleading claims. List file/line evidence; do not guess.” Confirm against the actual repo.

### 2. Write the contract and tests (minutes 12–20)

Tool contract: `add_numbers(a, b)` accepts two finite numeric inputs and returns their numeric sum. No file writes, network access, user identity, or hidden state. Agree how invalid inputs are rejected, using the selected SDK's documented input validation/error convention. Example cases: `(2, 3) -> 5`; `(0, 0) -> 0`; `(-4, 1.5) -> -2.5`; invalid/missing/non-finite values produce a clear validation error rather than an incorrect result.

Write or describe the expected unit tests before asking AI to implement. Do not expand the scope to arbitrary code execution, filesystem access, web search, or environment inspection.

**Checkpoint B:** Learner can name a normal case and a negative case. **Adversarial check after this task:** “Try to break this contract with strings, missing values, very large values, NaN/infinity if representable, and repeated calls. Which should be rejected or handled? Which behavior is unspecified and should be clarified?” Choose reasonable deterministic rules; do not let the assistant silently invent a broader tool.

### 3. Implement one tool with AI (minutes 20–37)

Use a bounded prompt such as:

> In this prepared MCP SDK project, implement only the agreed `add_numbers` tool, following the official documentation/version already in the repo. Keep it local and deterministic. Do not add network requests, secrets, file access, telemetry, extra tools, or dependencies. Preserve stdio protocol output: diagnostics must go to the SDK-documented safe logging stream, not stdout. First state the files you will edit and how the tests map to the contract; wait for approval before editing. Then summarize the diff and commands run.

Inspect the plan, approve only the minimal change, then review the diff. Run the project tests. If the output uses an unfamiliar SDK API, check the official guide rather than trusting AI. If setup/API mismatch takes more than the reserved time, switch to the teacher's preflighted starter and still complete the Inspector testing/learning outcomes.

**Checkpoint C:** Learner points to the tool registration and pure calculation/validation logic. **Adversarial check after this task:** Ask a separate review pass: “Assume this MCP tool is buggy or unsafe. Attempt malformed inputs, unexpected values, excessive numeric values, accidental side effects, secret leakage, and protocol-breaking logging. Cite exact code and propose tests. Do not make changes.” Run only the relevant safe local cases and verify its findings.

### 4. Test through Inspector and review evidence (minutes 37–60)

- **Unit tests:** exercise the calculator/validator directly with normal, zero, negative/fractional, and invalid cases. They should not start a server or access a network.
- **Integration test:** start the server with the SDK-supported local transport and confirm the MCP client can initialize/list the expected tool and receive valid protocol responses. This repository includes that local stdio integration test in [`test_server_integration.py`](../../examples/mcp-server/tests/test_server_integration.py); the Inspector is also suitable for manual inspection of connection and tool call.
- **End-to-end test:** from the prepared local launch command, connect MCP Inspector to the server, find `add_numbers`, call it with a valid pair, compare returned value to the expected result, then try one invalid input and check the error is understandable. The [MCP example guide](../../examples/mcp-server/README.md) shows the local Inspector invocation. This demonstrates the local client-to-tool path only.
- **Local-only simulated concurrency/load check:** this repository's integration test sends five simultaneous fixed-input calls to a disposable local stdio server. That is a bounded smoke check, not a production load test. In another starter, use only a small fixed batch against an isolated local/test environment and synthetic data; if safe concurrency is not straightforward, repeat sequentially and document that concurrency was not tested. No public traffic, third-party load generator, remote service, or capacity claim.
- **Human review:** inspect the diff, test evidence, declared inputs/outputs, logging stream, permissions/side effects, and dependency changes. Confirm the server exposes only the intended tool and has no secret or network dependency. Learner must explain the behavior. Do not connect to a live agent or share/install/deploy the server without separate authorization and review.

**Checkpoint D:** Learner demonstrates one successful Inspector call, one rejected/invalid case, names the tested boundary and an untested risk, and receives a human review before accepting or merging the change.

## Limits and next study

The capstone does not teach production MCP security, authorization design, multi-user server operation, deployment, fault tolerance, or full distributed-systems engineering. It does not establish production readiness. Three one-hour sessions cannot deeply implement all 50 distributed-systems topics; most are awareness/checklist items. Use [`../glossary/distributed-systems-and-data.md`](../glossary/distributed-systems-and-data.md) and [`../checklists/ai-task-loop.md`](../checklists/ai-task-loop.md) as next references.

## Official references

- **MCP build-server guide:** https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server
- **MCP Inspector guide:** https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector
