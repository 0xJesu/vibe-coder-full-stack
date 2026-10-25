# DevOps: build, run, and operate safely

DevOps covers how software is checked, packaged, released, and observed after it runs. This guide describes cross-provider questions and safeguards, not commands for a specific CI vendor, cloud provider, framework, or deployment platform. For Cloudflare-specific preparation, use the [`cloudflare-deployment` skill](../../.agents/skills/cloudflare-deployment/SKILL.md) alongside this guide and follow current [Cloudflare Workers](https://developers.cloudflare.com/workers/) or [Pages](https://developers.cloudflare.com/pages/) documentation.

## Course boundary

The foundations course capstone is local and disposable. It does not include production deployment, a public tunnel, live credentials, production data, or production load testing. The separate [build-and-deploy course](../../education/course/build-and-deploy.md) teaches a guarded student deployment workflow. A CI example can run checks on a branch, but it does not itself authorize publishing or releasing an application.

## Continuous integration (CI)

A small CI workflow should run the checks that are available and relevant: formatting or static checks if configured, unit tests, integration tests, and a build or package check. Start with fast, reliable checks. Make failures visible and understandable. Do not add provider-specific workflow steps until a provider is selected and its official guidance is consulted. A green CI result is useful evidence, not a security review or release approval.

## Configuration and secrets

Keep environment-specific settings separate from source. Validate required configuration at startup and fail clearly when something essential is missing. Never place real credentials in code, build logs, screenshots, prompts, or committed sample configuration. Use an approved secret-injection mechanism for a real deployment; local development may use an ignored environment file when permitted. Examples should contain only unmistakably fake placeholder values. Limit who and what can read each secret, and rotate a value if it is exposed.

## Build and deploy

A build creates an artifact that can be checked before release. Record what was built and from which reviewed change. Deployment is a separate, potentially high-impact action: **it requires explicit human approval for the exact environment and change.** Before approval, identify the target, expected impact, configuration and secret readiness, migration or data implications, health checks, rollback path, and person responsible. Do not infer approval from a successful build, a prior deployment, or a general request to write documentation.

No deployment is performed as part of this reference document or the one-hour foundations lessons.

## Health and observability

For a service that is actually deployed, define a small, safe way to tell whether it can accept work and whether its key dependencies are functioning. Health checks must not disclose secrets or sensitive internals. Logs and metrics should help diagnose failures while minimizing personal data; avoid recording credentials, sensitive request bodies, or unnecessary identifiers. Decide who reviews alerts and what action is expected. An application that is only a local browser sample does not need service health endpoints or production monitoring.

## Rollback and data changes

Before a release that changes behavior or persistent data, know how to restore a previously working version and what happens to data created or migrated during the change. A code rollback may not undo a data migration. Prefer tested, forward/backward-conscious changes, backups where appropriate, and a documented recovery owner. Do not run destructive or production commands without explicit authorization and a reviewed recovery plan.

## Release readiness checklist

- [ ] CI checks correspond to requirements and report their real results.
- [ ] Build artifact and source change have been reviewed.
- [ ] Target environment, configuration, permissions, and secrets are confirmed without exposing secret values.
- [ ] Data migration, backup, recovery, and rollback implications are understood.
- [ ] Health signals, safe logging, and operational ownership are defined where applicable.
- [ ] A human explicitly approves the exact deployment before any deploy action.
- [ ] Post-release verification and a stop/rollback decision owner are agreed.

Passing this checklist is not a substitute for context-specific review. If the product, data, provider, or environment is unknown, pause and ask rather than inventing deployment instructions.
