# Test levels in plain language

Choose the test that reaches the behavior or boundary you need to check. A large test suite is not automatically a good test suite; each test should protect an observable requirement.

| Level | What it checks | Example | What it does not prove |
|---|---|---|---|
| Unit | One small piece of logic in isolation | Input validation rejects a blank note | That databases, APIs, or browser flows are wired correctly |
| Integration | Two or more parts work together at a boundary | App code talks to a test database or mocked API | That a full user journey works in every browser |
| End-to-end | A user-like journey through the system | A local user saves a note and sees a confirmation | That every edge case, user, or production condition is safe |
| Adversarial/negative | A deliberate attempt to break or misuse behavior | Duplicate request, malformed input, permission denial, or timeout | That no unknown attack or bug remains |
| Manual review | A person checks meaning, context, risk, and usability | Reviewer inspects diff, permissions, error message, mobile layout | That the software will never fail after release |

Run simple tests early, then the broader checks needed for the feature. After every meaningful task, ask an adversarial reviewer to identify failure paths, verify the evidence yourself, and add safe tests where appropriate. Use only synthetic data in isolated local/test environments for concurrency checks. Never run load tests against production without explicit authorization.
