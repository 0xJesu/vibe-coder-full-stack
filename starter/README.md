# Start a project with this kit

This folder explains how to copy the useful parts of the kit into a new project. Do not blindly paste every distributed-systems skill into a small app; select skills as the task requires.

## 1. Create the project folder and version history

Create an empty repository, add a README, make a first commit, and keep the default branch protected once collaborators join. Practice branches and pull requests using the [official GitHub Hello World guide](https://docs.github.com/en/get-started/using-github/hello-world).

## 2. Copy the project working agreement

Copy `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, and `.cursor/rules/` if your coding tool uses them. Keep only instruction files that match your tools. Copy `.agents/skills/` or the small subset you will actually use. Check the target agent's documentation for current local discovery paths.

## 3. Write the project brief before the first code prompt

Start with [`../docs/templates/project-kickoff.md`](../docs/templates/project-kickoff.md). Complete the user goal, happy path, failure cases, data, constraints, and acceptance criteria. Then complete the relevant templates in `../docs/templates/`.

## 4. Draw the smallest useful design

Document the user flow, components, data store, external APIs, auth boundaries, and deployment needs. Start with a modular monolith unless a measured requirement justifies a different shape. Keep an Architecture Decision Record (ADR) when a choice has important long-term consequences.

## 5. Build in verifiable increments

Follow [`../education/checklists/ai-task-loop.md`](../education/checklists/ai-task-loop.md): unit tests for logic, integration tests for important boundaries, end-to-end tests for key journeys, then a deliberate adversarial pass and human diff review. Use synthetic data and isolated environments for any concurrency simulation.

## 6. Prepare a safe delivery

Follow `../docs/devops/README.md` and `../docs/security/secrets.md` before configuring CI or deployment. A successful build is not approval to publish or to touch production data.

## Starter kit file map

- `../AGENTS.md` — cross-tool project rules.
- `../.agents/skills/` — portable Agent Skills with focused workflows.
- `../docs/templates/` — copy-and-fill project documents.
- `../docs/architecture/`, `design/`, `api/`, `testing/`, `security/`, and `devops/` — practical reference notes.
- `../education/` — three short lessons, a glossary, and checklists for learning.
