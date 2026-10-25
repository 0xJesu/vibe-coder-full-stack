# Vibe Coder Full-Stack Kit

Have an app idea you can't stop thinking about, but building it sounds like a secret club? This kit is your way in. It shows you how to work with an AI coding agent, a tool that can help write and update code, to take your idea from first sketch toward a tested web app. You'll learn by doing: plan the app, shape its screens, add features, catch bugs, and prepare to launch. The agent can type fast; you stay in charge of what gets built and whether it works. No magic button, and no need to swallow a 600-page textbook before you start.

You do not need every guide at once. Pick the ones that match your next step. Bringing the whole kitchen to make toast is impressive, but not very practical.

## One repository link

**Repository:** [github.com/0xJesu/vibe-coder-full-stack](https://github.com/0xJesu/vibe-coder-full-stack)

This repository is private. A link by itself does not let students in, so the owner must give each student or team permission to read it. The owner has chosen to keep it private, and this project does not change that. There is no open-source license, either. In other words, the instructor should explain what students may copy and whether they may share it. See [LICENSE-NOTICE.md](LICENSE-NOTICE.md).

Once you have access, copy the kit to your computer with:

```bash
git clone https://github.com/0xJesu/vibe-coder-full-stack.git
```

## Start here

1. **Get access and copy the kit.** If you cannot open the repository, ask the instructor to give you GitHub read access. Then clone the kit somewhere your coding tool can reach.
2. **Pick a course.** Want to build, improve, and launch an app? Start with the [three-session build-and-deploy course](education/course/build-and-deploy.md). The [three-session GitHub/Discord/AI/MCP course](education/course/index.md) is a separate course about the tools and basics.
3. **Add the kit to your app project.** From your kit folder, first preview what the installer would copy. This preview does not change any files:
   ```bash
   python3 scripts/install_kit.py --target /path/to/your-app --dry-run
   ```
   If the list looks right, run the same command again without `--dry-run`. It adds the full skill library, a matching set of guides for Claude and Cline, learning materials, and starter documents. It leaves files that are already there alone.
4. **Ask the agent to look before it edits.** Follow [agent onboarding](docs/agent-onboarding.md). Ask your coding agent to inspect the app, say which guides it actually read, and suggest the most important improvements first.
5. **Build one small thing at a time.** Ask the agent to make one improvement, then check its work before moving on. Use the app's own documents in its `docs/` folder, run the checks, and review the change list (also called a diff). Get clear approval before anything is published or launched. Small steps make it easier to spot mistakes and easier to undo them.

## What the installer adds to your app project

The installer puts guides where different coding tools know to look for them. `.agents/skills/` works with tools such as Codex, OpenCode, and Kilo Code. `.claude/skills/` works with Claude Code and Cline's compatible path. The guides are available for the agent to find, but it should read only the ones that fit the task. Pasting every guide into one giant prompt is a bit like reading the entire cookbook to make a sandwich.

Lovable has its own Skills feature and reads an `AGENTS.md` file at the top of a project. The [agent onboarding guide](docs/agent-onboarding.md) explains how to set things up for each tool.

The installer also adds reference guides and lessons under `.vibe-kit/`. It creates starter documents in `docs/` for **requirements, architecture, design, APIs, testing, security, deployment, and project memory**. These documents help the agent understand your app. Existing files are never replaced. Ask the agent to fill them in using facts from the actual app, and to ask questions when information is missing. Making up answers may be fast, but it is not a feature.

## What's in the kit

- **64 guides for coding agents:** 14 guides for common jobs, such as planning, building the frontend and backend, setting up a database, designing screens, using APIs, checking security, testing, and deploying to Cloudflare. Plus 50 guides on specific engineering topics.
- **Project setup helpers:** A safe installer, instructions for setting up different coding tools, starter project documents, and templates for planning, requirements, tests, and important architecture choices.
- **Learning materials:** Two different three-session courses, plain-language glossaries, diagrams, and checklists, including a 20-point checklist for checking app screens.
- **Examples you can run on your computer:** A pretend Discord interaction and a local-only MCP server. Neither needs real production credentials.
- **Checks for the kit itself:** Tools to check its folders and links, run the examples, check generated guides, and test the installer and skill packager.

## How to get good results from the guides

A guide is a set of written steps, not software that runs by itself. It cannot promise that an app is safe or correct. Give the agent access to the kit, ask it to inspect your app, and choose only the guides needed for the job. A good first request asks the agent to point to evidence in the project and suggest a ranked list of improvements, without changing anything. You choose one improvement, then ask the agent to make and test that change. Your first prompt can be simple: "Look around, tell me what you found, and suggest what I should improve first. Don't edit anything yet."

Before deploying to Cloudflare, read the `cloudflare-deployment` and `devops-delivery` guides, and check Cloudflare's latest instructions. Before anything is deployed, approve the exact project, account, environment, branch or commit, and whether the result will be public. No surprise launches, please.

Some tools cannot access a private GitHub repository. If that happens, invite the learner, copy the files using an account that has permission, or share them in another way approved by the owner. Do not assume an agent has read a private link if it does not have access.

Lovable imports guides from public GitHub links or ZIP files. Since this repository is private, someone with the right workspace permission can package a guide like this:

```bash
python3 scripts/package_skill.py ui-ux-quality --output ./ui-ux-quality.skill.zip
```

Then upload the ZIP in Lovable. Generated `*.skill.zip` files are ignored by Git, so they will not accidentally be added to the repository.

## Check that the kit works

Use Python 3.10 or newer, then run:

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
node --test examples/discord-bot/test/*.test.js
```

To check the sample MCP server, you also need Node.js 20 or newer and `uv`:

```bash
uv sync --directory examples/mcp-server --locked
uv run --directory examples/mcp-server python -m unittest discover -s tests -v
```

The MCP integration checks make a limited number of made-up requests to a server running only on your computer. Passing checks are useful evidence, but they do not prove that everything is safe or correct. Never use real customer information or production passwords and keys in course exercises or load tests.

## Sources and extra help

For tool setup and platform details, see [agent onboarding](docs/agent-onboarding.md) and the [Cloudflare deployment guide](.agents/skills/cloudflare-deployment/SKILL.md).

The foundations course links to the [GitHub Hello World guide](https://docs.github.com/en/get-started/using-github/hello-world), [Discord developer quick start](https://docs.discord.com/developers/quick-start/getting-started), [Agent Skills specification](https://agentskills.io/specification), [MCP server build tutorial](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server), and [MCP Inspector guide](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector). See [education/sources.md](education/sources.md) for the full list and notes about how the sources are used.
