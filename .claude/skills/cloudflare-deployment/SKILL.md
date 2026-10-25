---
name: cloudflare-deployment
description: Prepare or deploy an existing web app to Cloudflare Workers or Pages. Use when choosing a Cloudflare target, configuring Wrangler, validating a preview, managing bindings or secrets, or planning a deployment and rollback.
---

# Cloudflare Deployment

Use this with `devops-delivery`; this skill adds Cloudflare-specific checks. Follow the current official Cloudflare documentation linked below when product details may have changed.

1. **Inspect before choosing.** Read the project instructions, `package.json` scripts, framework configuration, existing `wrangler.*` files, build output, data stores, and current hosting setup. Keep an existing working Cloudflare target unless the owner asks to change it. Do not add Cloudflare products, a database, or a backend by default.
2. **Choose the smallest suitable target.** Use Workers when the application needs a request-handling runtime or a supported full-stack framework integration. Use Pages when the existing project is a static site or already uses Pages. For a new framework-based project, check Cloudflare's current framework guide and compatibility notes before recommending a target. Explain trade-offs in plain language and ask if the target, domain, account, or cost implications are unclear.
3. **Plan the change.** State the target (Workers or Pages), app/framework, build command and output directory, bindings, environment, branch/commit, expected public URL, data impact, cost uncertainty, and rollback path. Separate local checks, preview, and production. Never treat a preview as a production release.
4. **Check the project locally first.** Use the repository's existing lockfile and documented install process. Run the available lint, tests, and production build; do not invent script names. For Workers, use `npx wrangler dev` when the project is configured for Wrangler. Review the local result and console output.
5. **Keep settings and secrets safe.** Put non-sensitive, environment-specific values in the project's documented Wrangler configuration. Use Cloudflare secrets for sensitive values. Never put real credentials in source, prompts, logs, screenshots, or committed `.env`/`.dev.vars` files. Check `.gitignore` for local secret files. Define bindings and variables for each environment where required; do not assume staging inherits production configuration.
6. **Set up CI only when requested.** Use the project's existing CI and current Cloudflare guidance. Store the narrowly scoped Cloudflare API token as a protected CI secret; never print it. Separate preview and production credentials/permissions where practical. Do not introduce a new CI provider or deploy workflow without explaining the maintenance and access implications.
7. **Prepare a preview.** Confirm the preview branch/environment and whether it creates or changes a Cloudflare resource. For a configured Workers environment, a preview may use `npx wrangler deploy --env <configured-preview-environment>`; for Pages Direct Upload, a branch preview may use `npx wrangler pages deploy <BUILD_OUTPUT_DIRECTORY> --branch=<BRANCH_NAME>`. These are deployment commands, not dry runs. Do not run them until the user has approved the exact account, project, target environment/branch, commit, and public exposure.
8. **Require explicit release approval.** Before any production deploy, present the exact target account/project, Worker or Pages project, production environment/branch, source commit, commands/actions, expected URL, potential costs, data/migration impact, and rollback. Stop for approval of that exact release. A general wish to deploy is not approval for an unreviewed production change.
9. **Deploy only the approved target.** Use the repository's configured framework and Wrangler commands from current Cloudflare docs. For a new Pages Direct Upload project, project creation and production deployment can affect a live public resource; obtain approval before creating or deploying it. Do not run a command against a guessed account or environment.
10. **Verify the result.** Check the returned deployment URL, expected pages and key user journey, mobile layout, forms/API behavior, console/network errors, and environment-specific configuration. Do not claim success if only the build passed. Report the deployed commit, URL, checks performed, and anything not tested.
11. **Prepare rollback and data recovery.** Identify the exact last-known-good deployment/version and the documented rollback action before release. Cloudflare Workers can roll back to a recent version, but rollback may be unavailable if bound resources were deleted/changed or a Durable Object lifecycle changed. A code rollback does not reverse data migrations. For Pages, confirm the project's current rollback/previous-deployment procedure before release. Never execute rollback or destructive migration commands without approval.
12. **Teach as you go.** Explain in one or two plain-language sentences what Workers/Pages, Wrangler, an environment, a binding, and a secret mean when first relevant. Ask the learner to describe the target and acceptance check before proceeding; do not hide uncertainty behind provider jargon.

## Verification checklist

- [ ] Target and framework are justified by the inspected app, not guessed.
- [ ] Existing tests and production build pass, or failures are reported accurately.
- [ ] Preview and production are clearly distinguished; deployment commands are approved for the exact target.
- [ ] No credentials, personal data, or production data were committed or logged.
- [ ] Bindings, environment variables, and secrets are correct for the selected environment.
- [ ] The deployed URL and primary user journey were checked.
- [ ] Rollback and data-recovery limitations are explained.

## Official references

- [Workers getting started](https://developers.cloudflare.com/workers/get-started/guide/)
- [Pages Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/)
- [Wrangler environments](https://developers.cloudflare.com/workers/wrangler/environments/)
- [Workers secrets](https://developers.cloudflare.com/workers/configuration/secrets/)
- [Workers rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/)
- [Cloudflare Workers platform](https://developers.cloudflare.com/workers/)
