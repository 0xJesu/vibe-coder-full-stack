---
name: system-architecture
description: Design or review a software feature’s components, boundaries, data flow, and key trade-offs without overengineering. Use when planning a new system, changing major behavior, or comparing implementation approaches.
---

# System Architecture

1. **Inspect.** Read repository guidance, architecture notes, code, and tests. Preserve boundaries unless evidence supports change; restate requirements.
2. **Start simple.** Choose the simplest design for stated needs. Prefer one application and database; do not default to microservices. Add distributed components only for concrete requirements.
3. **Map the design.** Map entry points, components, stores, services, trust boundaries, and ownership. Trace a request and failure path; specify boundary data and validation.
4. **Compare options.** Compare alternatives across complexity, latency, cost, reliability, security, and reversibility. Separate evidence from assumptions.
5. **Record decisions.** Write ADRs for consequential choices: context, decision, alternatives, consequences, revisit trigger.
6. **Plan delivery.** Plan small changes, compatibility, migrations, rollback, observability, and tests.
7. **Challenge the design.** Ask an agent to probe failures, coupling, data loss, permissions, and excess complexity; review the diff.

## Verification

Check responsibilities, data flows, boundaries, and justified complexity. Run tests, disclose risks, and require human review for migrations or release; tests are not proof.
