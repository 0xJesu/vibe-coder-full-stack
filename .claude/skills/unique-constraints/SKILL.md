---
name: unique-constraints
description: Use when a value or combination of values must not be duplicated, especially under concurrent creation.
---

# Unique Constraints

Use only when code and evidence warrant it: Define the exact uniqueness rule, including normalization, case, nulls, and scope. Check existing duplicates and make the database enforce the rule; translate violations into a useful application response.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Race two inserts with the same normalized key and verify one is rejected; test edge cases matching database semantics.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** An application pre-check alone is race-prone; cleanup and constraint rollout may need staged planning.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#14-unique-constraints) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
