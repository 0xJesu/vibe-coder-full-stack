# Project memory

> Living summary for people and coding assistants. Keep this file short, current, and free of secrets. Record decisions and current state, not guesses; update it when a human confirms a material change.

## Current state

- **Updated:** 2026-10-25
- **Documentation:** Beginner-oriented sample requirements, architecture, UI/UX, API, security, testing, and DevOps guidance are documented in this `docs/` set.
- **Sample product:** Tiny Tasks, a one-person local browser task list used to explain requirements and verification.
- **Implementation state:** This documentation task does not implement or verify an application. Do not infer that the sample has working code, tests, storage, or deployment.
- **Course boundary:** The course consists of three one-hour sessions. It teaches concepts broadly; hands-on work remains small and local. No live integration, production data, public hosting, or production deployment is authorized.

## Current decisions

| Decision | Current position | Reference |
|---|---|---|
| Architecture default | Start with the smallest understandable shape. Tiny Tasks can be browser-only; a real server-backed need may start as one modular monolith and one primary store. | [ADR 0001](architecture/decisions/0001-start-simple.md) |
| Scope | The course capstone is intentionally small. Add/list/complete plus invalid-input handling is a sensible first slice; extra features are optional. | [Sample PRD](PRD.md) |
| Safety | Use synthetic local data, no course credentials, and human review for impactful decisions. Deployment requires explicit approval for the exact release. | [Security](security/secrets.md), [DevOps](devops/README.md) |

## Working assumptions to confirm for a real project

Tiny Tasks assumes one person, one browser, short plain-text task titles, no cross-device sync, and no need to recover data if browser-local state is cleared. The implementation may be in-memory; browser-local persistence is optional. These are teaching assumptions only, not confirmed needs of another product.

## Open questions

- Does the intended capstone need persistence across refresh, or is in-memory state enough for the lesson?
- If persistence is desired, which browser-local mechanism and data-loss expectations are acceptable? No provider or framework has been selected here.
- What title length, deletion behavior, language, or accessibility needs should be confirmed before implementation?
- Who is the human reviewer for a real project, and who can approve any future live integration or deployment?

Write **Unknown — ask a human** where an answer is material. Do not put credential values, personal data, customer data, or private incident details here.