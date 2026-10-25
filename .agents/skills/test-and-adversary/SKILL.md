---
name: test-and-adversary
description: Select useful unit, integration, and end-to-end tests, then probe changes for realistic failure and abuse cases. Use when implementing or reviewing behavior, boundaries, permissions, or reliability-sensitive code.
---

# Test and Adversary

1. **Inspect.** Read instructions, test conventions, and acceptance criteria. Run a small relevant baseline test.
2. **Choose layers.** Use unit tests for logic, integration tests for boundaries, and a few E2E tests for critical flows. Prefer deterministic assertions.
3. **Use safe fixtures.** Use synthetic isolated data only. Never load-test production. Run bounded concurrency tests only on local/test systems.
4. **Cover expected behavior.** Cover success, invalid/empty input, permissions, failures, duplicates, and limits; isolate test cleanup.
5. **Think adversarially.** Probe malformed, stale, replayed input, unauthorized access, races, partial failures, and UI-only checks.
6. **Fix and repeat.** Reproduce issues, fix minimally, rerun tests, and report skipped checks.
7. **Review.** Review diffs and fixtures for secrets, destructive commands, production targets, and unbounded work.

## Verification

Report commands, isolation, and gaps. Have an agent try to break meaningful changes. Disclose risks; require human review. Tests are not proof.
