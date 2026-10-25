---
name: connection-pooling
description: Use when configuring or diagnosing reuse and capacity of database connections in an application or worker fleet.
---

# Connection Pooling

Use only when code and evidence warrant it: Inspect connection lifecycle, concurrency, database limits, and existing pool settings across all processes. Size the aggregate pool against measured demand and server capacity, not per-process intuition.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Load-test concurrent borrowing and release; verify connections return after errors, waits are bounded, and aggregate connections stay within budget.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A larger pool is not automatically faster; poolers and database drivers have different transaction/session semantics.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#8-connection-pooling) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
