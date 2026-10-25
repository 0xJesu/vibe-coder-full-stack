# Build, improve, and deploy a small app with an AI coding tool

This three-session track is the practical path for learners who want to make an app better and put a safe, small version online. It works with Lovable or a repository-based coding agent such as Cline, OpenCode, or Kilo Code. The exact buttons and file discovery differ by tool; use the [agent onboarding guide](../../docs/agent-onboarding.md) first.

The goal is a small, explainable app—not a production business system. Students use a project they own or have permission to change, synthetic/demo data, and their own Cloudflare account when they reach deployment. Never put real secrets, customer data, or production data into a class project. A student should not deploy without reviewing and approving the exact app and target.

## Before class

The instructor should check that students can access the private course repository and explain the class-use permission for its materials. Each learner should have an app project (or create a small one during class), access to their chosen tool, and a way to run the app locally or use its preview. For the deployment session, Cloudflare account setup and any account limits or costs should be checked in advance; do not assume that a particular feature, plan, domain, or database is free.

Use the supplied [project kickoff brief](../../docs/templates/project-kickoff.md) and the kit's [AI task loop](../checklists/ai-task-loop.md). Suggested skills are listed below; choose only skills that fit the actual app.

## Session 1 — Give the app a clear job (60 minutes)

**Outcome:** a one-page product brief, a simple user flow, and one small app slice that runs in the learner's chosen tool.

| Time | Activity |
|---|---|
| 0–5 min | Introduce the outcome: build one helpful path, not a pile of features. Review the safety and permission rules. |
| 5–15 min | Fill in the kickoff brief: who the app serves, the main task, what is out of scope, and three observable acceptance checks. |
| 15–25 min | Ask the agent to inspect the current app and explain the main files in plain language. Choose the `requirements-planner` and/or `system-architecture` skill only if useful. |
| 25–45 min | Implement one thin user journey. Use the `ui-ux-quality` skill for clear navigation, responsive layout, and useful empty/error/success states. Keep integrations mocked unless the feature truly requires them. |
| 45–55 min | Run the app or tool preview. Try the happy path and one bad or empty input. Ask the agent to explain the files it changed. |
| 55–60 min | Save the brief and a short list of questions for next time. No deployment yet. |

**Copy-paste prompt:**

> Read the project brief and this repository's agent instructions. Inspect the existing app and tell me, in plain language, how a user completes the main task and which files make that happen. Ask me about important unknowns. Then implement only the smallest first slice that satisfies the agreed acceptance checks. Use the relevant skills, preserve existing conventions, keep external integrations mocked, and tell me exactly how to run and test it. Do not deploy.

## Session 2 — Improve the parts that matter (60 minutes)

**Outcome:** one or two prioritized app improvements, a meaningful test, and a human-reviewed diff.

| Time | Activity |
|---|---|
| 0–5 min | Re-state the user outcome and acceptance checks. Review what worked and what failed in the first slice. |
| 5–15 min | Ask the agent for a read-only review, following the assessment prompt in the [agent onboarding guide](../../docs/agent-onboarding.md). Limit the plan to five evidence-based improvements. |
| 15–30 min | Select one improvement. Use `system-architecture` for a real boundary/data decision; `api-integrator` only if an API exists or is needed; `ui-ux-quality` for the interface. Ask the agent to explain trade-offs before editing. |
| 30–45 min | Implement one bounded change. Use `security-and-secrets` if handling identity, sensitive data, inputs, permissions, or credentials. Add or update the smallest relevant automated test. |
| 45–55 min | Run the test/build. Ask `test-and-adversary` to look for an invalid-input, failure, permission, duplicate, or mobile/accessibility issue that applies. Verify its claims rather than treating them as proof. |
| 55–60 min | Review the diff. Learner explains the change and records what remains unverified. No deployment yet. |

**Copy-paste prompt:**

> Make only the improvement I selected: __. Before editing, state the acceptance checks and name the skill files you will use. Keep the smallest sensible architecture; do not add a database, service, API, or dependency without explaining why this requirement needs it. Implement and test the change, try one relevant failure case, and show me the diff summary. Stop if you discover a decision that changes scope.

## Session 3 — Prepare and deploy to Cloudflare (60 minutes)

**Outcome:** a learner can explain the hosting target, pass a preflight, and—only after personal review and approval—deploy a small demo version and verify its URL.

| Time | Activity |
|---|---|
| 0–10 min | Explain the difference between the app build, Cloudflare Workers (request-running code), Pages (site hosting), and Wrangler (Cloudflare's CLI). Review current official platform docs. |
| 10–20 min | Read the app and choose the smallest suitable target: keep an existing target; otherwise assess static Pages versus a Worker/framework runtime. Do not add a backend just because Cloudflare offers one. Read `cloudflare-deployment` and `devops-delivery`. |
| 20–30 min | Run existing checks and build. Confirm the output directory, target project/account, environment, branch, public URL, configuration, and any bindings/secrets. Use fake data and no real customer secrets. |
| 30–40 min | Review the deployment plan and exact command/action. A preview can still create a public URL or Cloudflare resource. The student must decide whether to proceed and approve that exact preview. If account setup or target is unclear, use this time for a local `wrangler dev` or troubleshooting instead. |
| 40–50 min | If approved, deploy to the agreed preview or demo target. For a static Pages Direct Upload, Cloudflare documents `npx wrangler pages deploy <BUILD_OUTPUT_DIRECTORY>`; a branch preview can use `--branch=<BRANCH_NAME>`. For a Worker, follow the project's Wrangler config and current official guide. These commands publish; they are not dry runs. |
| 50–60 min | Open the deployment URL and check the primary user flow, a narrow/mobile layout, and browser/network errors. Identify the last-known-good version and rollback route. Record the commit, URL, tests, remaining gaps, and an owner for cleanup if the demo is temporary. |

**Copy-paste prompt:**

> Read `AGENTS.md`, `.agents/skills/cloudflare-deployment/SKILL.md`, and `.agents/skills/devops-delivery/SKILL.md`. Inspect this app and prepare a Cloudflare deployment plan only: recommend Workers or Pages based on the existing app, name the exact project/account/environment/branch and commit, build/test commands, required configuration and secrets by name only, expected public URL, possible cost/data impacts, verification steps, and rollback. Run only local checks. Do not create a project, log in, publish a preview, deploy, or expose a secret. Show me the exact next command and wait for my approval before running any deployment action.

## Teacher and learner checks

A successful build is not a deployment, and a deployment is not proof the app is safe or ready for real users. Before closing, ask the learner to explain:

- What user problem does this app solve, and what did the team deliberately leave out?
- Which files implement the main journey and how was it tested?
- Why is the selected Cloudflare target appropriate for this app?
- Where are configuration and secrets kept, and what must never be committed?
- What evidence shows the deployed URL works, and what is not yet verified?
- How would the learner stop or roll back a bad release, and what data changes would not be undone?

If learners do not have access to Cloudflare or a suitable app, end with a local build/preflight exercise. Do not pretend a local result is a live deployment.

## Official Cloudflare references

- [Workers getting started](https://developers.cloudflare.com/workers/get-started/guide/)
- [Pages Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/)
- [Wrangler environments](https://developers.cloudflare.com/workers/wrangler/environments/)
- [Workers secrets](https://developers.cloudflare.com/workers/configuration/secrets/)
- [Workers rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/)
