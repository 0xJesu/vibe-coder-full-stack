# Test plan: [feature]

- **Feature/issue:**
- **Owner:**
- **Test environment:** local / isolated test only
- **Synthetic data only:** yes (describe fixtures and cleanup)
- **Scope excluded:**

## Acceptance criteria to tests

| Acceptance criterion | Unit test | Integration test | End-to-end/manual check |
|---|---|---|---|
| | | | |

## Failure and adversarial cases

List malformed input, empty results, duplicate/replayed actions, timeouts, permission failures, partial errors, and relevant concurrent requests. Do not target production.

If concurrency is genuinely relevant, record the isolated disposable target, synthetic-data plan, fixed request/client cap, maximum duration, stop condition, and cleanup below. Keep the test bounded; never send stress or concurrency traffic to production or an external service. Skip concurrency testing if there is no concrete question it answers.

- **Concurrency question / reason (or N/A):**
- **Target and bound (clients, requests, duration):**
- **Stop condition and cleanup:**

## Run commands and expected results

```text
# Replace with commands actually supported by this project
```

- **Actual result and evidence:**
- **Checks skipped/unavailable and why:**
- **Known defects or accepted risks:**

## Human review

- [ ] Review code and test diff.
- [ ] Check secrets, permissions, data handling, accessibility, and rollback implications.
- [ ] Record skipped or flaky checks and why.
- [ ] Use only local/isolated test resources and synthetic data; no production testing.
- [ ] Confirm who approves a deployment; tests alone do not authorize release.
