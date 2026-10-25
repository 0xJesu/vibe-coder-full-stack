# Session 2 — A Safe AI-Assisted Development Loop

**Duration: exactly 60 minutes**

**Mode:** planning and checklist workshop; use a tiny local example, not a deployable product.

## Prerequisites

- Session 1 or equivalent familiarity with a repo, a diff, and the idea that AI-generated code needs review.
- Access to a coding assistant/workspace whose project-instruction and skill behavior can be inspected. The exact product is host-specific; the teacher should prepare a small safe example and know the official discovery/configuration behavior of the chosen tool.
- No secrets or external API account. Use fake data and a local-only project.

## Expected outcomes

Learners can turn a vague idea into small testable requirements; sketch a simple architecture and UI/API boundary; tell where UX, testing, and deployment considerations enter an AI-assisted software development lifecycle (SDLC); use a repository rules/checklist and task loop; distinguish a repository instruction file from a tool-discovered reusable skill; verify which instructions were actually applied; and use adversarial review plus human approval as a normal part of every task.

## Learner-friendly definitions

- **SDLC:** the repeating work of understanding a need, designing, building, checking, releasing, and maintaining software.
- **Requirement:** a statement of what a user needs or a system must do, ideally written so it can be checked.
- **Acceptance criterion:** a concrete condition that shows a requirement is met.
- **Architecture:** a high-level map of the parts of a system and how information moves between them.
- **UI/UX:** user interface is what people see and operate; user experience is how the whole interaction feels and works.
- **API:** a defined way for one program to request data or an action from another program.
- **DevOps:** practices that connect building and operating software, including repeatable checks, configuration, releases, and monitoring.
- **Checklist:** a short memory aid for steps that should not be skipped; it does not replace judgment.
- **Project instruction:** guidance attached to a repository/workspace, often read by an assistant or team member.
- **Skill:** a reusable set of task instructions or workflow knowledge that an assistant can load when relevant. Whether it is automatically discovered, and where it lives, depends on the specific assistant/host.
- **Threat/adversarial test:** a deliberate attempt to find an input or situation that breaks a requirement or crosses a safety boundary.

## Minute-by-minute agenda (60 minutes total)

| Minutes | Activity |
|---:|---|
| 0–5 | Set the scope: a complete loop, not a complete software-engineering education |
| 5–13 | Walk through the AI-assisted task loop and SDLC stages |
| 13–23 | Turn a vague request into requirements and acceptance criteria |
| 23–32 | Sketch architecture and API boundaries for the small example |
| 32–40 | Review a simple UI/UX journey and accessibility/usability questions |
| 40–48 | DevOps awareness: tests, config, release, monitoring; add repo rules and a pre-merge checklist |
| 48–54 | Show how this host discovers/uses project skills; verify discovery rather than assume it |
| 54–60 | Apply adversarial prompts, review checklist, human sign-off, and recap |

## Teacher notes

Use one toy example such as a local-only “study note” tool. Do not build a multi-user cloud product or connect an external API. The purpose is to practice narrowing the work and spotting questions, not to implement every architectural concern.

**Important about skill discovery:** there is no product-independent path or guarantee that an assistant will automatically load a file named `SKILL.md`. Before class, consult the selected coding assistant's current official documentation/configuration and show the actual mechanism for that environment. If the selected tool has no discoverable project-skill feature, demonstrate a clearly labeled manual “read this project skill” step instead. Do not represent a file as active merely because it exists in the repo. The learner should check the tool's visible context/session output, invoke an available skill explicitly where supported, and test whether its specific instructions affect a harmless task. Keep secrets and untrusted user input out of project instructions.

The course checklist and glossary are linked below. Their contents are useful prompts for further study, not a promise that the whole field can be covered in this hour.

## Learner steps

### 1. Map a task to the development loop (minutes 5–13)

Starting from “I want a study helper,” place these steps in order and explain that real work revisits them: understand the user/problem → write a requirement → choose a small design → implement one task → test/review → decide whether/how to release → observe and improve. Ask the assistant to help only with the next bounded task; do not ask it to invent a whole product.

Use [`../checklists/ai-task-loop.md`](../checklists/ai-task-loop.md) as the practice reference. Identify where the human can pause, correct an assumption, or decline a change.

**Checkpoint 1:** Learner can name a stop-and-review point before code and another before release. **Adversarial check after this task:** “Find assumptions in this request that could lead to overbuilding, collecting unnecessary data, or making an unsafe promise. Ask clarifying questions instead of coding.” Compare the response with the original request.

### 2. Write requirements before implementation (minutes 13–23)

Example request: “Help me keep a study note locally.” In pairs, make it testable and bounded. Possible acceptance criteria:

1. A learner can enter a short note and see the saved result locally.
2. A blank note is rejected with a clear message.
3. The demo uses fake content, needs no login, sends no network requests, and stores no real personal data.
4. The learner can clear the demo data.

Separate “must have” from “nice to have.” Ask: Who is the user? What is explicitly out of scope? What should happen on blank/long/unusual input? What data should never be collected? Record unresolved questions rather than letting AI silently decide.

**Checkpoint 2:** Each criterion can be checked by a person or test. **Adversarial check after this task:** “Try to satisfy these requirements in a way the user would still find harmful, confusing, privacy-invasive, or misleading. Identify ambiguity and propose a negative test for each risk.” The learner chooses which changes belong in scope.

### 3. Sketch architecture and API boundaries (minutes 23–32)

Draw four boxes or name four responsibilities: screen/input, local command/function, local storage/mock, and tests. Arrows should show what data travels where. For the class example, keep persistence in memory or a disposable local test file; do not send notes to a real remote API.

Define an API at the simplest level: a function accepts a note and returns success or a friendly validation error. Explain that an API need not be internet-based; it is a contract between parts of a program. Mention that authentication, authorization, rate limiting, retries, idempotency, queues, consistency, observability, and failure recovery can matter in distributed systems—but here those are **awareness/checklist topics**, not implementation goals.

**Checkpoint 3:** Learner can name what component owns validation and where the sample data goes. **Adversarial check after this task:** “Assume one component is unavailable, receives malformed input, or is called twice. Which requirement fails? What is the simplest local test? Do not add a server or dependency unless a requirement needs it.”

### 4. Consider the user experience and operational path (minutes 32–48)

Walk through this simple journey: open → understand what to do → enter a note → receive confirmation or a useful error → clear the note. Look for plain language, readable labels, keyboard/assistive technology considerations appropriate to the medium, visible error recovery, and a clear explanation of local-only storage.

Then mark a practical SDLC checklist:

- **Build:** one task per change; small diff; no unrelated dependencies.
- **Test:** unit, integration, and end-to-end tests chosen for the relevant boundary.
- **Config/secrets:** configuration is separate from source; no real secret in prompts, code, commit, or screenshots; fake values only.
- **Release/DevOps:** no live deployment in this course; before any real release, require environment review, access/permission review, human approval, and an approved secret-handling plan.
- **Operate:** know how to observe failures, stop/roll back a change, and avoid logging private data; these need further design in any real service.
- **Review:** inspect the diff and tests; AI assertions are not evidence unless verified.

**Checkpoint 4:** Learner points out one usability improvement and one release/operations concern. **Adversarial check after this task:** ask the assistant to attack the acceptance criteria and journey: “Can a person accidentally lose a note, enter an enormous value, misunderstand where data goes, or see a secret in an error/log? Give concrete cases.” Choose a safe, in-scope test; do not automatically implement every suggestion.

### 5. Repo rules, checklist, and project-skill discovery (minutes 40–54)

In a prepared disposable repository, read the repo's rules (for example README/CONTRIBUTING or the host-specific instruction file) and identify language, test, scope, and secret rules. Create a short checklist such as: confirm requirement; state plan; edit only relevant files; run named tests; inspect diff; ask adversarial reviewer; request human sign-off. Apply it to the mock task.

For a project skill demonstration, the teacher should show the host's actual documented discovery mechanism and the skill metadata/instructions visible to the assistant. Learner steps:

1. Locate the configured project skill using that tool's documented method (or follow the manual-load exercise if unsupported).
2. Read the skill's scope and any instructions it inherits; confirm it is appropriate and trusted.
3. Ask the assistant to state what relevant project guidance it has loaded, with the evidence visible in the selected tool. If the host cannot report this, do not claim discovery succeeded.
4. Give a harmless task that should follow one specific instruction and check the output against that instruction.
5. Review for conflicting, unsafe, stale, or overbroad instructions. Do not add secrets, hidden behavior, or instructions to bypass human review.

A skill does not replace a requirement, tests, permissions, or review; discovery differs among tools, and skill text is still untrusted input to inspect.

**Checkpoint 5:** Learner distinguishes repo-wide rules from a reusable skill and can say how they verified the selected assistant used it. **Adversarial check after this task:** “Could this project skill be missed, applied to the wrong task, contradict repo rules, or encourage unsafe actions? What direct evidence and harmless test would reveal that?”

### 6. Wrap with human review (minutes 54–60)

The learner explains the brief, expected behavior, what is deliberately out of scope, tests, and one concern to a partner/teacher. Reviewer checks that requirement and diff match, no real data or credentials were used, the skill/discovery claim is accurate, and AI did not add unrelated services. Get human approval before accepting or merging.

**Checkpoint 6:** Learner can state “what I know,” “what I tested,” and “what still needs review.”

## Distributed-systems boundary

These sessions do not deeply implement all 50 distributed-system topics. Treat topics such as concurrency, load, failure modes, retries, consistency, queues, observability, security boundaries, and data lifecycle as awareness and checklist prompts unless the small capstone explicitly covers one. Read [`../glossary/distributed-systems-and-data.md`](../glossary/distributed-systems-and-data.md) for definitions; do not mistake a short discussion or a local test for production expertise.

## Official references

This session teaches general planning concepts and does not assert product-specific API behavior. When a later task needs official facts, use the docs for that exact platform. Relevant course references:

- **GitHub Hello World:** https://docs.github.com/en/get-started/using-github/hello-world
- **Discord developer quick start:** https://docs.discord.com/developers/quick-start/getting-started
- **MCP build-server guide:** https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server
- **MCP Inspector guide:** https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector
