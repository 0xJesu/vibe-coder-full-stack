# Start a project with this kit

This folder explains how to copy the useful parts of the kit into a new project. The complete safe installer is the easiest path: run `python3 scripts/install_kit.py --target /path/to/your-app --dry-run`, review the plan, then run it without `--dry-run`. It copies all skills and the reference library without overwriting existing files, and creates app-specific starting documents for requirements, architecture, design, API, testing, security, DevOps, and project memory. Read the [student onboarding guide](../docs/agent-onboarding.md) for access and tool setup.

Do not blindly apply every skill or distributed-systems pattern to a small app. Keep all skills available for discovery, but ask the agent to read only the ones relevant to the next task.

## 1. Create the project folder and version history

Create an empty repository, add a README, make a first commit, and protect the default branch once collaborators join. Practice branches and pull requests using the [official GitHub Hello World guide](https://docs.github.com/en/get-started/using-github/hello-world).

## 2. Install the kit without replacing existing work

Run the installer from the kit clone. Use `--dry-run` first. Existing project instructions, skills, and docs are preserved; merge the kit's guidance into the existing project deliberately. The installed `VIBE-KIT.md` points agents to the full skill catalog and app-specific documents.

## 3. Fill the app's project brief before coding

Start with the generated `docs/requirements.md` and [project kickoff template](../docs/templates/project-kickoff.md). Complete the user goal, happy path, failure cases, data boundaries, constraints, and acceptance criteria. Write “Unknown — ask me” rather than guessing.

## 4. Record the smallest useful architecture and design

Use `docs/architecture.md` and `docs/design.md` to record the verified app components, data flow, decisions, user journey, interface states, responsive behavior, and accessibility needs. Do not add services, databases, or patterns unless a real requirement justifies them.

## 5. Build and verify in small increments

Use `docs/api.md` only when the app actually uses an API or external integration; use `docs/testing.md` for real commands and acceptance checks. Follow the [AI task loop](../education/checklists/ai-task-loop.md): tests, a relevant adversarial pass, and human diff review.

## 6. Prepare a safe delivery

Use `docs/security.md` and `docs/devops.md` for app-specific data, configuration, secrets, environments, tests, deployment approval, and rollback. For Cloudflare, read the [`cloudflare-deployment` skill](../.agents/skills/cloudflare-deployment/SKILL.md) with the general [`devops-delivery` skill](../.agents/skills/devops-delivery/SKILL.md). A successful build is not approval to publish or touch production.

## Installed project-document map

- `docs/requirements.md` — user outcome, scope, and observable acceptance criteria.
- `docs/architecture.md` — components, data flows, boundaries, and decisions.
- `docs/design.md` — interaction flow, visual rules, accessibility, and UI states.
- `docs/api.md` — API/integration contracts, only if applicable.
- `docs/testing.md` — tests, build commands, human checks, and known gaps.
- `docs/security.md` — data, permissions, secrets, and threat boundaries.
- `docs/devops.md` — environments, release approval, verification, and rollback.
- `docs/memory.md` — concise verified context and current project state.
- `.vibe-kit/` — original learning references, templates, and course materials.
