# Use this kit with your coding tool

This guide shows how to bring the whole kit into your own app project. The skills are readable instructions—not a plug-in that can automatically change every app or guarantee production quality. Your coding tool must be able to read the files, and you should confirm that it actually did.

## One link and access

The source of truth is [github.com/0xJesu/vibe-coder-full-stack](https://github.com/0xJesu/vibe-coder-full-stack). This repository is private. A link alone does not give students access; the owner must grant each student (or their GitHub team) read permission before cloning or downloading. If GitHub says the repository cannot be found, ask the instructor to check your account's access. Do not put a GitHub password, access token, or credential into an AI prompt.

The repository currently has no open-source license. The instructor should explicitly say what class members may copy into their own projects and whether they may redistribute any material. Do not infer permission to publish or share the materials outside the class. The owner has kept the repository private; these instructions do not change that setting.

After the instructor grants access, you can clone the kit with:

```bash
git clone https://github.com/0xJesu/vibe-coder-full-stack.git
```

## One copy-paste request for your coding agent

After your account has been granted access, paste this into an agent that can use the app project's terminal. It uses one repository link, checks access, previews the full-kit install, and pauses before changing the app repository:

> Use the complete Vibe Coder kit at `https://github.com/0xJesu/vibe-coder-full-stack`. First confirm that you can access this private repository with the GitHub permissions already available to this environment. If you cannot, stop and tell me access is missing; do not ask me to paste a password or token. Clone it only if needed. Read its `README.md`, `AGENTS.md`, and `.agents/skills/README.md`. Then run `python3 scripts/install_kit.py --target <this-app-root> --dry-run` from the kit checkout. Tell me how many files would be added, what existing files will be preserved, and which app-specific docs and skill folders will be available. Do not change my app yet. Wait for my approval to run the installer. After approval, install the kit, preserve all existing app docs, and show me the diff. For later coding tasks, load only the relevant skills and explain the changes in plain language; never deploy without approval of the exact target and commit.

## Install the complete kit into an app repository

Clone the kit once to a folder your coding tool can access. Open a terminal in the kit folder and preview the installer against the root of your existing app repository:

```bash
python3 scripts/install_kit.py --target /path/to/your-app --dry-run
```

If the proposed additions look right, run the same command without `--dry-run`:

```bash
python3 scripts/install_kit.py --target /path/to/your-app
```

The installer is repeatable and does not overwrite existing files. It makes all 64 skills available under `.agents/skills/` and includes a `.claude/skills/` mirror for Claude Code and Cline's compatible path. It also places learning references under `.vibe-kit/`, adds a root `VIBE-KIT.md` entry point, and creates app-specific starter files under `docs/` for requirements, architecture, design, API, testing, security, DevOps, and project memory. If your app already has `AGENTS.md`, `VIBE-KIT.md`, or any app-doc file, the installer preserves it; reconcile it yourself rather than replacing known project decisions.

To make the library durable in Git, review the installer diff and commit the added files to your app repo. All skills are available, but the agent should read only the relevant ones for each task. A suitable first task is a read-only assessment; the app may not need a database, API, backend, or distributed-system pattern.

## Tool-specific discovery

| Tool | Practical setup | How to check |
|---|---|---|
| **Lovable** | Lovable reads a root `AGENTS.md`; the installer creates one only if absent. The tool's workspace Skills page can import individual skills from public GitHub URLs or ZIPs. Because this kit is private, use the ZIP route only if you have the needed workspace permission: from the kit clone run `python3 scripts/package_skill.py ui-ux-quality --output ./ui-ux-quality.skill.zip`, then upload it through Settings → Skills → Add → Upload ZIP. The ZIP contains the selected `SKILL.md`, not the kit's linked glossary/checklist files; keep those references available in the app repo if needed. Lovable can also be asked to read a copied skill file in the app repository. | Ask Lovable to name the instruction/skill file it read and summarize its relevant checks before editing. If it cannot access a file or import a skill, paste that skill's text or use a workspace upload. |
| **Cline** | Cline documents project skills in `.cline/skills/` and supports compatible `.claude/skills/`; this kit installs the latter mirror. | Start/reload the session, invoke a skill by name if it appears, or ask Cline to read the exact `.claude/skills/<name>/SKILL.md` path. |
| **Claude Code** | Uses `.claude/skills/`; the installer copies this generated mirror. | Start a session in the app repo and confirm the relevant skill is available, or ask it to open the exact path. |
| **OpenCode** | Uses `.agents/skills/`; the installer copies the canonical skill library. | Start/reload the session and check its available skills; otherwise ask it to read the exact `SKILL.md`. |
| **Codex** | Uses `.agents/skills/`; the installer copies the canonical skill library. | Start/reload the session and check the skills list or invoke the skill explicitly. |
| **Kilo Code** | Supports Agent Skills in `.agents/skills/`; the installer copies the canonical library. | Start a new session or reload skills, then check its skills list or invoke the skill by name. |
| **Another tool** | Check that tool's current official docs. If automatic discovery is unsupported or unclear, provide the exact `SKILL.md` path or paste the needed skill text. | Ask the agent to state the file it read and explain which instructions it will apply. Never assume an unsupported file was loaded. |

Official references: [Lovable Skills](https://docs.lovable.dev/features/skills), [Lovable Knowledge](https://docs.lovable.dev/features/knowledge), [Cline Skills](https://docs.cline.bot/customization/skills), [OpenCode Skills](https://opencode.ai/docs/skills/), [Kilo Code Skills](https://kilo.ai/docs/customize/skills), and [Codex Skills](https://developers.openai.com/codex/skills/). Product behavior can change; follow the linked tool documentation if the interface differs.

## First ask for an assessment, not a rewrite

Use this after the kit files are visible in your app repository:

> **Review my existing app before editing it.** Read this repository's `AGENTS.md` and `VIBE-KIT.md`, inspect the existing application and tests, and read the skill catalog. Choose only the relevant skill files for this task and name the ones you actually read. Explain in plain language what the app currently does. Then list at most five prioritized improvements. For each, show the user benefit, evidence in the repository, the smallest sensible change, how we would test it, and any risk or decision I need to make. Do not edit files, add dependencies, connect services, expose secrets, change production data, or deploy during this review. Ask any blocking questions, then wait for me to choose an item.

After you select one item, use a bounded follow-up:

> Implement only improvement number __ from the agreed review. Re-read the relevant skill, state the acceptance checks, make the smallest change, run the existing relevant tests/build, try one realistic failure case, and report the exact files changed and checks run. Do not deploy or take another listed improvement unless I approve it.

## Keep app knowledge complete

The installer creates working docs in your app's `docs/` folder. Ask the agent to inspect the actual project and fill them with verified facts, using “Unknown — ask the owner” for decisions it cannot infer. Keep requirements and acceptance checks in `docs/requirements.md`; system boundaries and data flow in `docs/architecture.md`; interface rules in `docs/design.md`; API contracts in `docs/api.md`; real test commands/results in `docs/testing.md`; data/access/secrets in `docs/security.md`; build/deploy/rollback facts in `docs/devops.md`; and concise durable state in `docs/memory.md`. These are living project notes, not checkboxes to fill with invented content. Reconcile them with existing documents and update them when decisions change.

## When you are ready to deploy

Follow `.agents/skills/cloudflare-deployment/SKILL.md` with `.agents/skills/devops-delivery/SKILL.md` and the [three-session build-and-deploy course](../education/course/build-and-deploy.md). Use local checks and a preview where suitable. A deploy command can publish an app to the internet; the agent must show the exact account, project, branch/environment, commit, expected URL, and cost/data implications, then wait for your explicit approval before running it.

Do not use real customer data or secrets in class projects. Treat test output as evidence, review the diff yourself, and ask the instructor for help when you cannot explain a proposed architecture or operational risk.
