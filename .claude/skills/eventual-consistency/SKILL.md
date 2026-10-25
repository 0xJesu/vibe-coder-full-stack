---
name: eventual-consistency
description: Use when replicas, caches, or derived views update asynchronously and temporary disagreement is possible.
---

# Eventual Consistency

Use only when code and evidence warrant it: Identify authoritative state, affected reads, convergence mechanism, and acceptable stale window. Make the user experience explicit and use a stronger read path only where requirements demand it.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Delay propagation in tests; verify stale and converged states, ordering, and recovery after missed processing.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** “Eventually” needs a measurable operational expectation where users depend on it; do not hide permanent processing failure as harmless staleness.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#42-eventual-consistency) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
