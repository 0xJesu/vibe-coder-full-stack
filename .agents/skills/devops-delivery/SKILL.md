---
name: devops-delivery
description: Prepare a safe, observable software delivery path covering configuration, CI, artifacts, deployment readiness, health checks, and rollback. Use when changing build/release workflows or preparing an application for a deployment.
---

# DevOps Delivery

1. **Inspect.** Read instructions, build/CI/deployment config, health checks, and runbooks. Confirm environment; do not assume release approval.
2. **Separate configuration.** Validate environment config at startup. Keep credentials outside files/logs; use managed injection and fake example values.
3. **Build CI incrementally.** Run lint, tests, and reproducible builds. Track artifact source/version; exclude secrets.
4. **Plan deployment.** Document prerequisites, migration, impact, rollback, health checks, and redacted observability.
5. **Prepare, do not release.** Use local/approved staging. Never deploy, expose, spend, alter production data, or run destructive commands without explicit approval.
6. **Review failure paths.** Have an agent probe missing config, failed checks, partial rollout, migrations, and rollback; retest.
7. **Communicate.** Present checks, monitoring, rollback, and risks for human decision.

## Verification

Verify environment, artifact, CI, health, rollback, and secrets. Disclose gaps; require human deployment approval.
