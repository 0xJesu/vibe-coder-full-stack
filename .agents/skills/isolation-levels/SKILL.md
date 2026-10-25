---
name: isolation-levels
description: Use when concurrent transactions expose inconsistent reads, lost updates, serialization failures, or when changing transaction isolation.
---

# Isolation Levels

Use only when code and evidence warrant it: Describe the anomaly to prevent before selecting a level; inspect the database’s documented semantics, then use the least restrictive guarantee that preserves the business invariant.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Run concurrent integration tests for the relevant interleaving and assert allowed outcomes, including expected serialization failures.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Isolation names are not portable contracts; stronger isolation may reduce throughput or require transaction retries.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#5-isolation-levels) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
