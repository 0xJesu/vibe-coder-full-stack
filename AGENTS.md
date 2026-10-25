# Project instructions for coding agents

Read this file before changing code. Treat it as the project’s working agreement. It does not replace human review or the rules of the service, framework, or repository owner.

## Before coding

1. Restate the user outcome and observable acceptance criteria in plain language. If an important fact is unknown, inspect the repository or ask a focused question; do not invent product behavior.
2. Read the relevant existing docs, code, tests, and recent conventions. Preserve the project’s current architecture unless evidence calls for a change.
3. Pick the smallest relevant skill from `.agents/skills/` and read its `SKILL.md` and any references it names. Use `education/checklists/ai-task-loop.md` for the full task cycle. Do not load all 50 topic skills for an unrelated change.
4. Write a short plan: files likely to change, risks, tests, and how the result will be checked. Prefer the simplest architecture that meets stated needs.
5. For design or behavior changes, update the applicable requirements, architecture, API, or UI notes before implementation.

## While coding

- Make one focused change at a time. Use clear names and existing project conventions; avoid unrelated cleanup, speculative abstractions, and unnecessary dependencies.
- Keep secrets out of source, logs, screenshots, commits, and examples. Use environment variables or an approved secret manager, keep `.env` ignored, and put only fake placeholders in `.env.example`. Rotate an exposed real credential; do not copy it into a new location.
- Validate external input at system boundaries. Use least privilege for bot, API, cloud, and database access. Do not disable auth, request verification, TLS, or safety checks merely to get a demo working.
- Never run destructive production commands, deploy, spend money, expose a local service publicly, or change real user data unless the owner explicitly authorized that exact action. Prefer local/test fixtures and dry runs.
- Add migrations as forward/backward-conscious changes; do not delete or rewrite user data to make a test pass. Document rollback and backup needs when a change touches persistent data.
- Add a unit test for local logic and integration/end-to-end tests where they meaningfully cover boundaries and user flows. Do not claim coverage that was not run.
- Only simulate concurrent users against an isolated local/test environment with synthetic data and a bounded load. Never point a stress test at production or an external service without explicit approval.

## After each meaningful task

1. Run the smallest relevant test first, then the project’s broader checks that are available.
2. Conduct an adversarial pass: inspect edge cases, malformed or missing input, duplicate requests, permission boundaries, failure/time-out paths, and race conditions where relevant. Try to break the change, then fix and retest findings.
3. Review the diff for accidental files, secrets, debug prints, placeholder content, broken links, inaccessible controls, and unplanned behavior.
4. Report what changed, what tests actually ran, what was not verified, and any human decision or operational risk still open.

## Skills and project map

- Canonical Agent Skills live in `.agents/skills/<skill-name>/SKILL.md`. Codex, OpenCode, and Kilo Code document support for this location. The generated `.claude/skills/` mirror is also used by Claude Code and is a compatible skill location for Cline. Check current official docs for other hosts; if discovery is unsupported or uncertain, open the exact skill file explicitly and do not claim it loaded automatically.
- The full catalog is at `.agents/skills/README.md`. Choose skills by the task; do not load every skill in every context. For web apps, consider `frontend-engineering` with `ui-ux-quality`, `backend-engineering` when server code is needed, and `database-design` only when persistence is required. Use `cloudflare-deployment` with `devops-delivery` when preparing or making an approved Cloudflare release.
- The complete kit can be copied into another project with `python3 scripts/install_kit.py --target /path/to/app`. Preview with `--dry-run`. The installer does not overwrite existing files; reconcile the generated `VIBE-KIT.md` with any existing `AGENTS.md` manually.
- The student-facing tool/access instructions are in `docs/agent-onboarding.md`; the three-session app path is in `education/course/build-and-deploy.md`.
- Course material is in `education/course/`; plain-language terms are in `education/glossary/`; acceptance checklists are in `education/checklists/`.
- Project templates and reference documents are in `docs/`, `starter/`, and `starter/project-docs/`.

## Definition of done

A change is done when the stated behavior is implemented, relevant automated checks pass or their failure is explained, the adversarial review is complete, user-facing error/loading/empty/success states are considered, applicable documentation is updated, and a human can understand the remaining risks. Passing tests alone is not a release approval.
