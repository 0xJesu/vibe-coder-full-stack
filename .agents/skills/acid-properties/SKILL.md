---
name: acid-properties
description: Use when reviewing transaction guarantees, data integrity requirements, or claims about database consistency and durability.
---

# ACID Properties

Use only when code and evidence warrant it: Translate atomicity, consistency, isolation, and durability into concrete invariants and failure cases for the actual database and configuration. Validate provider/version semantics before relying on them.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test rollback, constraint preservation, concurrent access, and restart/persistence behavior using supported integration tests.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** ACID labels do not guarantee system-wide atomicity or identical behavior across database engines.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#4-acid-properties) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
