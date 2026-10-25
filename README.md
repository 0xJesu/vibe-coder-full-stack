# Vibe Coder Full-Stack Kit

A practical, plain-language kit that helps non-technical builders use AI coding tools to plan, improve, test, and deploy small web applications. It gives agents a complete library of project skills and reusable reference material, while teaching learners to choose only the parts that fit their app.

## One repository link

**Repository:** [github.com/0xJesu/vibe-coder-full-stack](https://github.com/0xJesu/vibe-coder-full-stack)

This repository is private. A link alone does not give students access; the owner must grant each student (or their team) read permission. The owner has intentionally kept the repository private, and this project does not change its visibility. There is no open-source license, so the instructor should explicitly state what students may copy and whether they may redistribute any material. See [LICENSE-NOTICE.md](LICENSE-NOTICE.md).

Clone it after access has been granted:

```bash
git clone https://github.com/0xJesu/vibe-coder-full-stack.git
```

## Start here

1. **Get access and clone the kit.** Ask the instructor to grant GitHub read access if you cannot open the repository. Then clone it to a location your coding tool can access.
2. **Choose a class path.** For the main goal—building, improving, and deploying an app—use the [three-session build-and-deploy course](education/course/build-and-deploy.md). The [three-session GitHub/Discord/AI/MCP course](education/course/index.md) is a separate foundations track.
3. **Install the full kit into your app repository.** From the kit clone, preview the safe, no-overwrite install with `python3 scripts/install_kit.py --target /path/to/your-app --dry-run`. If the proposed files look right, run the same command without `--dry-run`. This copies the full skill library, a Claude/Cline-compatible skill mirror, learning references, and starter docs. Existing files are left untouched.
4. **Ask for a read-only assessment first.** Follow [agent onboarding](docs/agent-onboarding.md) and have the agent inspect the app, name the relevant skill files it actually read, and prioritize improvements before editing.
5. **Implement in small reviewed slices.** Use the app-specific documents in its `docs/` folder, run its checks, review the diff, and get explicit approval before publishing or deploying.

## What the installer places in an app project

The installer makes both standard discovery locations available: `.agents/skills/` for compatible agents such as Codex, OpenCode, and Kilo Code, and `.claude/skills/` for Claude Code and Cline's compatible path. All skills are present for discovery; agents should read only the relevant skill instructions for a task instead of stuffing every full skill into one prompt. Lovable has a workspace Skills feature and reads a root `AGENTS.md`; see the tool-by-tool setup in [agent onboarding](docs/agent-onboarding.md).

It also adds the kit's reference docs and lessons under `.vibe-kit/`, then creates app-specific starting documents under `docs/` for **requirements, architecture, design, API, testing, security, DevOps/deployment, and project memory**. It never replaces existing files. Have the agent fill these documents from the actual app and ask questions instead of inventing missing facts.

## What's in the kit

- **64 agent skills:** 14 practical workflow skills—including requirements, architecture, frontend/backend implementation, database design, UI/UX, APIs, security, tests, general delivery, and Cloudflare deployment—plus 50 focused engineering-topic skills.
- **Project setup:** safe full-kit installer, tool onboarding, project-document starters, and templates for kickoff briefs, requirements, tests, and architecture decisions.
- **Learning resources:** two distinct three-session course paths, plain-language glossaries, diagrams, and checklists, including a 20-point UI quality checklist.
- **Runnable local examples:** a simulated Discord interaction and a local-only MCP server; neither needs production credentials.
- **Validation:** repository structure/link checks, example suites, generated skill-mirror checks, and tests for the installer and skill packager.

## How to use the skills well

A skill is a small Markdown workflow, not executable software and not a guarantee that an app is safe or correct. Give the agent access to the kit files, ask it to inspect the app, and select the narrowest useful skill set. A good first prompt asks for evidence from the repository and a prioritized improvement plan without editing; the learner chooses one change, then the agent implements and tests only that slice. Before deploying to Cloudflare, read `cloudflare-deployment` and `devops-delivery`, check the current Cloudflare docs, and require approval of the exact project, account, environment, branch/commit, and public exposure.

For tools that cannot access the private repository, invite the learner, copy the files through an authorized account, or provide an owner-approved distribution. Do not ask an agent to fetch a private GitHub URL without access and assume it succeeded. Lovable imports skills from public GitHub URLs or ZIPs; a private-repository skill can be packaged with `python3 scripts/package_skill.py ui-ux-quality --output ./ui-ux-quality.skill.zip` and uploaded by someone with the necessary workspace permission. Generated `*.skill.zip` files are ignored by Git.

## Validate this kit

Use Python 3.10 or newer:

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
node --test examples/discord-bot/test/*.test.js
```

For the MCP sample (Node.js 20+ and `uv` required):

```bash
uv sync --directory examples/mcp-server --locked
uv run --directory examples/mcp-server python -m unittest discover -s tests -v
```

The MCP integration suite makes bounded synthetic calls only to a local stdio server. Passing checks are evidence, not proof of safety or correctness. Never use production credentials or customer data for course exercises or concurrency simulations.

## Reference sources

Tool setup and platform details are linked in [agent onboarding](docs/agent-onboarding.md) and the [Cloudflare deployment skill](.agents/skills/cloudflare-deployment/SKILL.md). The foundations course uses the [GitHub Hello World guide](https://docs.github.com/en/get-started/using-github/hello-world), [Discord developer quick start](https://docs.discord.com/developers/quick-start/getting-started), [Agent Skills specification](https://agentskills.io/specification), [MCP server build tutorial](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server), and [MCP Inspector guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector). See [education/sources.md](education/sources.md) for the complete source list and use notes.
