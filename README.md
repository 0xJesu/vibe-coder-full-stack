# Vibe Coder Full-Stack Kit

A beginner-friendly learning path plus a reusable set of project instructions and coding-agent skills. The goal is not to make a beginner memorize every engineering term; it is to help an AI-assisted builder ask better questions, choose simple designs, test changes, and know when human review is needed.

## Start here

1. Read [the three-session course](education/course/index.md) in order. It is designed for three one-hour classes.
2. Copy the [starter project checklist](starter/README.md) into a new project, then fill in the requirements and architecture templates before asking an agent to code.
3. Ask your coding agent to read [`AGENTS.md`](AGENTS.md) and select the relevant skill before each task. Codex and GitHub Copilot support the canonical `.agents/skills/` location; Claude Code reads the generated `.claude/skills/` mirror. Other tools may need their own configuration or a skill supplied explicitly.
4. Work in small tasks using [the AI task loop](education/checklists/ai-task-loop.md). Require appropriate tests, an adversarial “try to break it” pass, and human review.

## What is included

- **Three practical classes:** GitHub and a small Discord bot; AI-assisted SDLC and software design; an MCP server and Inspector.
- **A reusable project stack:** requirements, architecture, UI/UX, API, security, testing, DevOps, runbook, project-memory, and decision-record templates in `docs/` and `starter/`.
- **Agent skills:** one quick skill for each of the 50 data/distributed-systems terms in the supplied X post, a 20-check UI-quality skill, and focused project skills for requirements, architecture, UI/API design, testing, security, DevOps, Discord, and MCP. Browse [the skill catalog](.agents/skills/README.md).
- **Plain-language glossaries:** core software-delivery terms plus all 50 engineering topics, with examples and cautions.
- **A UI-quality checklist:** the 20 chatbot checks from the supplied screenshot, converted into testable acceptance criteria.

## A safe default architecture

Start with one well-structured application. Add one primary database only if persistence is actually needed; split into services or add queues, distributed caches, replicas, sharding, CQRS, or event sourcing only when a concrete requirement and measured evidence justify the extra complexity. The glossary and skills teach these as decision tools, not a mandatory shopping list.

```mermaid
flowchart LR
  U[Person] --> UI[Web page or Discord app]
  UI --> APP[One application: routes, validation, business rules]
  APP -. only if persistence is needed .-> DB[(Primary database)]
  APP -. only when useful .-> Q[Queue]
  Q -.-> W[Background worker]
  W --> EXT[External service]
  HOST[AI host] --> MCP[MCP server]
  MCP --> APP
```

## How the skills work

Skills are concise Markdown instructions for agents; they are not executable programs. Each folder contains a `SKILL.md` with standard YAML metadata and an actionable workflow. The canonical repository location is `.agents/skills/`, which Codex and GitHub Copilot support for project skills. Claude Code uses `.claude/skills/`; regenerate that mirror after skill edits with `python3 scripts/sync_skills.py`. Root `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, and `.cursor/rules/` provide project-instruction entry points. Skill activation depends on the host, its settings, and the task; check current official docs and do not assume an unsupported tool loaded a file.

For example: “Read `AGENTS.md` and the `race-conditions` skill. Inspect this code, explain whether the pattern applies, propose a small change, test it, then try to break it. Do not change production data.”

## Validate this kit

Use Python 3.10 or newer:

```bash
python3 scripts/validate_repo.py
```

Run the local Discord unit/E2E simulation and the MCP unit/integration suite (Node.js 20+ and `uv` required):

```bash
node --test examples/discord-bot/test/*.test.js
uv sync --directory examples/mcp-server --locked
uv run --directory examples/mcp-server python -m unittest discover -s tests -v
```

The MCP integration suite issues five bounded concurrent synthetic calls only to the local stdio server. Passing checks are evidence, not proof of safety or correctness. Review the changes, security posture, dependencies, data handling, and deployment plan before release. Never use production credentials or customer data for course exercises or concurrency simulations.

## Reference sources

The course links to the official [GitHub Hello World workflow](https://docs.github.com/en/get-started/using-github/hello-world), [Discord developer quick start](https://docs.discord.com/developers/quick-start/getting-started), [Agent Skills specification](https://agentskills.io/specification), [MCP server build tutorial](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server), and [MCP Inspector guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector). The 50-term list was supplied from the [X post](https://x.com/LoopandPixels/status/2113866553770840064); it is treated as a topic checklist, not as technical authority. The screenshot checks are reproduced in the linked UI checklist.

For the complete source list and use notes, see [education/sources.md](education/sources.md). This is prepared as a private repository with no open-source license selected; see [LICENSE-NOTICE.md](LICENSE-NOTICE.md).
