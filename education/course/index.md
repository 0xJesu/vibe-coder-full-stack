# AI-Assisted Coding for Beginners: Three 60-Minute Sessions

## Course at a glance

This course gives a nontechnical beginner a safe, practical first experience with AI-assisted software work. It moves from GitHub and a tiny simulated Discord command, through a repeatable development workflow and project instructions, to a small local Model Context Protocol (MCP) server tested with MCP Inspector.

| Session | Focus | Small practical result |
|---|---|---|
| [Session 1](session-1.md) | Git/GitHub, Discord app concepts, safety, AI-assisted first command | A reviewed local `/hello`-style command simulation and a repository change on a branch |
| [Session 2](session-2.md) | AI-assisted SDLC, requirements, architecture, UI/UX, APIs, DevOps, rules/checklists, project skills | A concise project brief, task checklist, and a verified explanation of how the selected coding assistant discovers project instructions |
| [Session 3](session-3.md) | A small MCP server and MCP Inspector | A local-only `add_numbers` tool, tested without a live service or credentials |

Each session is **exactly 60 minutes**. The times in each agenda add to 60; a teacher should time-box discussion and park follow-up questions rather than extend the session.

## Scope and honest limits

Three hours is an introduction, not a professional software engineering qualification. It cannot deeply teach or implement all 50 distributed-systems topics. Most distributed-systems material in this course is **awareness and checklist coverage**: recognize the issue, ask whether it applies, and know when to seek expert review. The only deliberately hands-on technical scope is small and local: one toy command simulation and one deterministic MCP tool. See [`../glossary/distributed-systems-and-data.md`](../glossary/distributed-systems-and-data.md) for terminology and [`../checklists/ai-task-loop.md`](../checklists/ai-task-loop.md) for the task loop; these are supporting references, not prerequisites to master in three hours.

This course does not promise or attempt a live Discord bot, public endpoint, production deployment, or production load test. Use a local mock/simulation for the Discord command. Build and inspect the MCP server locally over the stdio transport. Do not connect a live account or expose a local server to the internet as part of the exercises.

## Course-wide safety and quality rules

- Treat AI output as an untrusted draft. The learner remains responsible for understanding the change, checking the diff, running relevant tests, and asking for human review before sharing or merging it.
- Never put a bot token, password, API key, private key, OAuth credential, personal data, or production data in a prompt, source file, chat, screenshot, commit, or public repository. For this course, no secret is needed. If a future task requires credentials, use the platform's approved secret store or a local ignored environment file; commit only a clearly fake `.env.example`. If a real secret is exposed, stop, revoke/rotate it through the provider, and remove it from future use—deleting a line from the latest commit may not erase history.
- Keep test servers, data, and generated traffic local and disposable. Do not deploy or tunnel a server publicly. The examples should not make network calls.
- After every meaningful task, use the adversarial test prompts in the session guides: ask the assistant to find a way the change could fail, be abused, leak information, or violate the requirement. Treat its answer as hypotheses to test—not proof of safety.
- Tests are evidence, not a substitute for human review. A teacher or reviewer should inspect the change, its diff, test results, permissions, and any tool inputs before accepting it.

## What learners should be able to do afterward

A learner who completes the sessions should be able to explain the purpose of a repository, branch, commit, pull request, requirement, API, test level, deployment, project instruction/skill, MCP server, and MCP Inspector in plain language; ask a coding assistant for a small bounded change; check the result; distinguish local simulation from a live integration; and identify when the work needs more experience or review.

## Source note

Official product/API behavior in the lessons is limited to the supplied official documentation. The course uses the GitHub Hello World tutorial, Discord developer quick start, MCP server build guide, and MCP Inspector guide below. Follow the linked guides for current setup and exact product-specific steps; do not infer undocumented behavior from this lesson.

- GitHub Hello World: https://docs.github.com/en/get-started/using-github/hello-world
- Discord developer quick start: https://docs.discord.com/developers/quick-start/getting-started
- MCP build-server guide: https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server
- MCP Inspector guide: https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector
