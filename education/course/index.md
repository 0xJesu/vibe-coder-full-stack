# Learn to build and ship with an AI coding tool

## Choose your path

| Path | Best for | Outcome |
|---|---|---|
| [Build, improve, and deploy a small app](build-and-deploy.md) | The main class goal: beginners using Lovable or a coding agent | A scoped app slice, a tested improvement, and a reviewed Cloudflare deployment when the learner has access and approves the exact target |
| [GitHub, Discord, AI-assisted development, and MCP foundations](#foundations-track) | Learners who want a broader introduction to developer concepts | Local simulations and plain-language understanding of repository work, agent instructions, and MCP |

The two tracks are separate. The foundations course is not a Cloudflare deployment course; its three sessions are exactly one hour each and intentionally do not deploy a live service.

## Foundations track

The foundations track is a safe, practical introduction for nontechnical beginners. It moves from GitHub and a tiny simulated Discord command, through a repeatable development workflow, to a small local Model Context Protocol (MCP) server tested with MCP Inspector.

| Session | Focus | Small practical result |
|---|---|---|
| [Session 1](session-1.md) | Git/GitHub, Discord app concepts, safety, AI-assisted first command | A reviewed local `/hello`-style command simulation and a repository change on a branch |
| [Session 2](session-2.md) | AI-assisted SDLC, requirements, architecture, UI/UX, APIs, DevOps, rules/checklists, project skills | A concise project brief, task checklist, and verified explanation of how the selected coding assistant discovers project instructions |
| [Session 3](session-3.md) | A small MCP server and MCP Inspector | A local-only `add_numbers` tool, tested without a live service or credentials |

Each foundations session is **exactly 60 minutes**. The times in each agenda add to 60; time-box discussion and park follow-up questions rather than extending the session.

## Foundations-track scope and safety

Three hours is an introduction, not a professional software engineering qualification. It cannot deeply teach or implement all 50 distributed-systems topics. Most distributed-systems material is awareness and checklist coverage: recognize the issue, ask whether it applies, and know when to seek expert review. See the [engineering glossary](../glossary/distributed-systems-and-data.md) and [AI task loop](../checklists/ai-task-loop.md) for references.

The foundations course capstone is local and disposable. It does not promise or attempt a live Discord bot, public endpoint, production deployment, or production load test. The Discord command is a mock/simulation; the MCP server uses local stdio. Do not connect live accounts or expose a local server to the internet for these exercises.

Across both tracks, treat AI output as an untrusted draft. Do not put a bot token, password, API key, private key, OAuth credential, personal data, or production data in prompts, source, screenshots, commits, or a public repository. Use only fake data in course exercises. Review changes and test evidence before accepting them.

## What learners should be able to do

After the build-and-deploy track, a learner should be able to explain the app's goal and scope, find the relevant architecture/design/API/test/operations notes, ask an agent to use named skills, review a small implementation and its checks, and explain the target and risks of a Cloudflare deployment.

After the foundations track, a learner should be able to explain the purpose of a repository, branch, commit, pull request, requirement, API, test level, deployment, project instruction/skill, MCP server, and MCP Inspector; ask a coding assistant for a small bounded change; distinguish local simulation from a live integration; and identify when work needs more experience or review.

## Reference sources

Tool discovery details are in the [agent onboarding guide](../../docs/agent-onboarding.md). The foundations lessons use official [GitHub Hello World](https://docs.github.com/en/get-started/using-github/hello-world), [Discord developer quick start](https://docs.discord.com/developers/quick-start/getting-started), [MCP server build guide](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server), and [MCP Inspector guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector). Follow those official guides for current setup and exact product behavior.
