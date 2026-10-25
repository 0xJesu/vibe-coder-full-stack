# Testing strategy

Tests provide evidence that chosen behaviors work under the cases exercised; they do not prove that a system is bug-free or safe. In a one-hour class, explain the layers and implement a few high-value tests rather than attempting exhaustive coverage.

## Match tests to the risk

| Layer | What it checks | Tiny Tasks example |
|---|---|---|
| Unit | One small piece of logic in isolation | Whitespace-only task titles are rejected; a valid title is normalized as specified. |
| Integration | A meaningful boundary between components | Task logic and its chosen local storage adapter agree on save/load behavior, if persistence is included. |
| End-to-end (E2E) | A user-visible journey through the running application | Add a task, see it in the list, and mark it complete. |

Do not add a database or external service just to have an integration test. Test the boundary that exists. The in-memory version may need only unit tests and a focused UI-level check. If a test uses a real provider, keep it opt-in and separately approved; the course baseline is offline/local.

## Start from acceptance criteria

For each criterion, identify its simplest repeatable test and any human review it needs. Include the ordinary success case and at least one relevant invalid, empty, slow, duplicated, or unavailable case. Keep fixtures deterministic and synthetic. A test name should explain the expected behavior rather than merely name an implementation function.

## Adversarial pass

Try to make the feature fail or behave misleadingly. For Tiny Tasks, consider blank and whitespace-only input, very long text, repeated submit, unknown task identifiers, toggling twice, removing the last item, refresh with and without persistence, and narrow-screen or keyboard-only use. For projects with external boundaries, also examine malformed responses, denied permission, duplicated requests, timeouts, partial failures, and sensitive data in errors or logs. Choose cases that actually apply; do not claim a checked case that was skipped.

## Concurrency is optional and bounded

Concurrency tests are not a beginner capstone requirement. Use them only when there is a concrete question about simultaneous work, and only against an isolated disposable local/test environment with synthetic data. Before starting, set a small fixed request cap and duration; for a teaching exercise, a ceiling such as five simulated clients for no more than 30 seconds is ample unless a human reviewer explicitly approves a different bounded test. Monitor the target, stop on errors or unexpected cost, and clean up test data. Never aim stress or concurrency traffic at production or an external service.

## Running and reporting

Run the smallest relevant checks first, then available broader checks. Record the command or method, actual result, environment, and anything not tested. Distinguish automated checks from human review. Do not say “all tests pass” when tests were skipped or unavailable. A passing suite is not deployment approval.

## Practical checklist

- [ ] Important acceptance criteria map to repeatable tests or a documented human check.
- [ ] Unit, integration, and E2E layers are selected where useful—not added ceremonially.
- [ ] Success and meaningful invalid/empty/failure states are covered.
- [ ] Adversarial review considers duplicate actions, malformed input, permissions, timeouts, and race conditions where applicable.
- [ ] Test data is synthetic; no production credentials or user data are used.
- [ ] Any concurrency test is bounded, local/test-only, and stopped if unexpected behavior occurs.
- [ ] Results and gaps are reported honestly; human review remains part of acceptance.
