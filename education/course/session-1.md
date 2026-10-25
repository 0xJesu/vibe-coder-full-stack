# Session 1 — GitHub, Discord Concepts, Safety, and a First Tiny Command

**Duration: exactly 60 minutes**

**Mode:** guided, local-first, AI-assisted; no public deployment and no live Discord credential required.

## Prerequisites

- A laptop with a browser and access to a coding assistant approved by the teacher. A local runtime or starter project is helpful; the teacher should prepare a working example in advance so setup problems do not consume the session.
- A GitHub account is optional for the exercise: GitHub's Hello World tutorial can be followed without knowing code, a command line, or Git installation, but an account is needed to create a repository there. Learners without an account can use a teacher-provided local repo and observe the web workflow.
- No Discord bot token, public server, or programming experience is required. Use a fake/local command simulation.

## Expected outcomes

By the end, a learner can describe a repository, branch, commit, and pull request; explain why a Discord token is secret and why a real interaction endpoint is out of scope today; ask AI to make one bounded tiny command change; run a basic test; challenge the generated change; and decide whether it is understandable enough to ask a person to review.

## Learner-friendly definitions

- **Git:** a tool that records snapshots of changes so you can review or return to earlier work.
- **GitHub:** a website for hosting and collaborating on Git repositories.
- **Repository (repo):** the project folder plus its recorded change history.
- **Branch:** a separate line of work where a change can be tried without immediately changing the main version.
- **Commit:** a named saved snapshot of changes.
- **Pull request (PR):** a proposal to review and combine a branch into another branch; it is a review point, not proof that code is correct.
- **Bot token:** a password-like credential that can authorize a bot. Anyone who gets it may be able to act as that bot, depending on its access.
- **Simulation/mock:** a deliberately fake stand-in for a real service; it tests a small piece of behavior but does not prove Discord connectivity.

## Minute-by-minute agenda (60 minutes total)

| Minutes | Activity |
|---:|---|
| 0–5 | Welcome, goals, explain local-only scope and agree on stop rules |
| 5–12 | Safety briefing: secrets, AI as draft, live-vs-simulated boundary; inspect the starter repo |
| 12–22 | GitHub flow: repo, branch, edit, commit, PR/diff; learner makes or observes one small README change |
| 22–34 | Discord concepts: app/bot, slash-command idea, permissions/intents at a high level, and why a public interaction endpoint is not part of this lab |
| 34–47 | AI-assisted task: specify and build one tiny local `/hello` command simulation; learner runs it and inspects the change |
| 47–56 | Tests and adversarial review: unit test, simulated integration/e2e check, bounded local repeat/concurrency check, human review |
| 56–60 | Checkpoint, learner explains the change and records one question for later |

## Teacher notes

Prepare a tiny starter app that accepts an input command in a local function or terminal simulation and returns a fixed greeting. Keep it independent of the Discord API. If using an existing framework or command handler, explain that the mock only tests the application's logic. Discord's official quick start covers creating an app, using sensitive credentials, installation scopes/permissions, registering slash commands, request verification, and configuring an interaction endpoint; the lesson should not improvise those product-specific steps. That guide uses a public URL for Discord to send interaction requests. Do not use a tunnel or publish an endpoint in this class.

The GitHub official Hello World guide explicitly introduces repos, branches, commits, and pull requests; it also notes that no coding, command-line, or Git-installation knowledge is required for its web tutorial. Let learners use the GitHub UI if CLI steps are unfamiliar. The teacher owns any shared demo repo; learners should work in a branch or a disposable copy, not directly on protected/shared main.

### Activity facilitation and safety language

- At minute 5, say: “There is no need for a real credential today. Do not paste secrets into AI, a terminal transcript, or a screenshot.” Show a fake placeholder only, never a valid token.
- At minute 12, point out the exact diff before commit. A successful commit records what happened; it does not establish that the program is safe or correct.
- At minute 22, explain that Discord's HTTP API and Gateway API are different interfaces, and do not imply that a local mock is registered with Discord. The official quick start describes an HTTP interaction endpoint and request verification; neither should be reproduced casually in an unreviewed beginner project.
- At minute 34, ask the learner to write the acceptance criteria before asking the assistant to code.
- Keep a parking lot for account setup, permissions, real event handling, hosting, and deployment. Those are later topics, not hidden prerequisites.

## Learner steps

### 1. Inspect a repository and make a reviewable change (minutes 12–22)

1. Open the prepared repository. Identify its README and current branch (`main` may be the default branch).
2. Create or switch to a short-lived branch, for example `lesson/hello-command`.
3. Make one harmless README change such as adding “This is a local learning demo.”
4. Review the diff and commit with a message describing the change. If available, open a PR and read the diff; do not merge without the teacher's review.
5. Ask the teacher to explain any unfamiliar button or warning before proceeding.

**Checkpoint A:** Learner points to the branch, changed line, commit message, and (if created) proposed PR. **Adversarial check after this task:** ask the assistant, “Review this diff as a cautious maintainer. What unintended file, secret, or unrelated change might be included? What evidence should I inspect?” Verify its observations against the actual diff; do not accept its claims blindly.

### 2. Define the fake command before coding (minutes 22–34)

Write a tiny requirement: “Given the exact local command `/hello`, return a friendly fixed greeting; for any other command, show a safe ‘unknown command’ response. This is a local simulation, not connected to Discord.” Name the expected input and output. Do not request real event listeners, permission changes, network access, or secrets.

The official Discord getting-started guide demonstrates a `/test` command in an app and explains that a real interactions endpoint needs a public URL configured in app settings. This class borrows only the idea of a small command response; it does not claim to complete the official Discord setup.

**Checkpoint B:** Learner can say what the simulation proves (command logic) and does not prove (Discord installation, registration, authorization, network delivery, or production behavior). **Adversarial check after this task:** ask, “Could this requirement accidentally cause a real Discord request, reveal private data, or claim a live integration? Rewrite it to keep the exercise local.”

### 3. Ask AI for a bounded implementation (minutes 34–47)

Use the prepared project's language/framework. Example prompt:

> Implement only the local command behavior in this starter project: `/hello` returns the fixed text `Hello from the local demo!`; other input returns a friendly unknown-command result. Do not add network access, Discord credentials, a public endpoint, telemetry, or unrelated dependencies. First tell me which file you plan to edit and the acceptance tests you will add. After coding, summarize the diff and how to run the tests. Do not change files until I confirm the plan.

Review the plan, accept only the small scope, and have the assistant make the change. Read every changed line. If you cannot explain the code or the assistant added extra files/dependencies, stop and ask it to simplify or ask the teacher. Never paste a token even if the assistant asks for one.

**Checkpoint C:** Learner identifies the handler, expected greeting, and one changed file. **Adversarial check after this task:** ask a fresh review prompt: “Assume the implementation is wrong. Try inputs with capitalization, empty text, whitespace, an unexpected command, and unusual characters. Find any crash, misleading response, or accidental external call. Cite the code path.” Then run suitable cases yourself.

### 4. Test, check, review, and close (minutes 47–60)

For a ready local harness, use the [Discord example](../../examples/discord-bot/README.md). Run `node --test examples/discord-bot/test/*.test.js` from the repository root; it runs the pure handler tests and a subprocess-based local E2E simulation, without contacting Discord.

- **Unit test:** test the command handler by itself: `/hello` returns exactly the expected greeting; an unknown input returns the documented response. Include a blank or unexpected input if appropriate.
- **Integration test:** run the local command adapter/CLI wrapper that calls the handler and verify that input and response are wired together. Do not call Discord.
- **End-to-end (E2E) test:** follow the learner-visible local path from starting the demo, entering `/hello`, and seeing the response. State clearly that this is E2E for the local simulation only.
- **Local-only simulated concurrency/load check:** invoke the pure local handler repeatedly and, if the prepared harness supports it, run a small bounded batch (for example, 5–10 parallel calls) with fixed inputs. Check that outputs remain correct. This is a classroom sanity check, not a capacity benchmark or proof about Discord.
- **Human review:** compare requirement to diff and tests; confirm no secret, personal data, network call, unexplained dependency, or unrelated edit; ask learner to explain the result. Do not merge until the teacher/reviewer approves.

**Checkpoint D:** Learner points to one passing test, describes one adversarial case considered, and gives one reason a person still needs to review the code.

## Official reference

- **GitHub Hello World:** https://docs.github.com/en/get-started/using-github/hello-world
- **Discord developer quick start:** https://docs.discord.com/developers/quick-start/getting-started
