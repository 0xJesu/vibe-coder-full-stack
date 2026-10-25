# The AI task loop

Use this checklist before asking a coding agent to build or change software. The order matters: clear goals prevent expensive guesses, and small verified tasks make failures easier to find.

## 1. Agree on the goal

- Who is this for, and what are they trying to do?
- What should happen in the happy path?
- What should happen when input is missing, invalid, slow, duplicated, or unavailable?
- What is explicitly out of scope?
- Write observable acceptance criteria. Prefer “A signed-in member can save one note and see it after refresh” over “make notes work.”

## 2. Inspect and plan

- Ask the agent to read the repository instructions, relevant docs, code, and tests before proposing edits.
- Select one relevant skill; do not load every skill for every change.
- Sketch the simplest architecture and the main data path. Identify users, data, boundaries, external services, and security assumptions.
- Note files likely to change, risks, tests, and how to roll back. Ask for human input when a product decision cannot be inferred safely.

## 3. Design before implementation

- Confirm the user flow, page states, keyboard/mobile behavior, and wording for success and failure.
- Agree on API inputs/outputs, validation, authorization, timeouts, and error behavior before wiring services together.
- Define data ownership and constraints. Add a schema or migration only when the feature requires persistence.
- Prefer a modular single application first. Treat queues, caches, replicas, sharding, CQRS, event sourcing, and distributed transactions as optional tools for demonstrated constraints, not default ingredients.

## 4. Implement one small task

- Change only the agreed scope; preserve existing behavior unless the acceptance criteria say otherwise.
- Keep credentials out of source. Use placeholders and local/test secrets only.
- Add a focused unit test for logic. Add an integration test for an important boundary and an end-to-end test for a critical user journey when practical.
- Stop and show the diff if the task reveals a material product or security decision.

## 5. Verify, then try to break it

- Run relevant automated checks and report their actual output; do not say “all tests pass” if tests were skipped.
- Perform an adversarial pass after every meaningful task: malformed input, empty state, double submit, duplicate webhook/request, permission denial, timeout, partial failure, refresh/back navigation, small screen, keyboard-only use, and concurrency where relevant.
- For concurrency, use bounded synthetic load against an isolated local/test environment only. Never simulate concurrent users against production.
- Fix discovered defects and rerun the relevant tests. Passing tests reduces risk; it does not prove there are no bugs.

## 6. Human review and release

- Review the diff, permissions, data handling, dependencies, migration/rollback needs, accessibility, logs, and user-visible states.
- Ask a human to decide on ambiguous product behavior, sensitive-data retention, external permissions, irreversible operations, and deployment.
- Keep deployment separate from implementation. Verify environment, secret injection, backup/rollback path, health checks, and monitoring before a human-approved release.
- Summarize change, tests run, risks, and anything still needing a person.
