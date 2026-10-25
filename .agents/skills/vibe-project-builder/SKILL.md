---
name: vibe-project-builder
description: Guide an AI coding agent through a small full-stack project task from repository inspection to tested implementation and human review. Use when starting or advancing a project feature, prototype, or scoped change.
---

# Vibe Project Builder

Follow this sequence; do not skip discovery or approval gates.

1. **Inspect.** Read `AGENTS.md`, `VIBE-KIT.md` if present, app-specific requirements/architecture/design/API/testing/security/DevOps/memory docs, relevant code, and tests. Browse the skill catalog, then read only the skills that fit this task. Record the outcome, likely files, risks, and checks. Ask a focused question when a missing decision changes behavior; otherwise mark it as unknown rather than inventing a fact.
2. **Requirements.** Define user stories, acceptance criteria, scope, exclusions, assumptions, and edge cases; resolve material ambiguity.
3. **Design.** Choose the simplest architecture; map data flow, boundaries, contracts, security, and UI states. Use `frontend-engineering` for UI code, `backend-engineering` for necessary server behavior, and `database-design` only if persistent storage is required. Record consequential ADRs and update the app's project docs when a decision changes.
4. **Break down.** Break work into small steps; identify tests and rollback needs.
5. **Implement.** Make only scoped changes; follow existing conventions, validate boundaries, and keep secrets out of code and logs.
6. **Test.** Run the smallest relevant checks first, then available broader checks. Report exactly what ran.
7. **Adversarial review.** Have an agent probe meaningful changes for invalid input, permissions, failures, duplicates, and races. Fix and retest findings; inspect the diff for accidental changes and secrets.
8. **Human approval.** Summarize behavior, tests, and risks in plain language. If deployment is requested, use `devops-delivery` and the provider-specific skill; for Cloudflare, read `cloudflare-deployment`. Do not deploy, expose a public service, or access production data without approval of the exact environment and change.

## Verification

Check acceptance criteria, diff, and tests. Disclose unverified risks and require human review; tests are evidence, not proof.
