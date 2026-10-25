---
name: read-replicas
description: Use when considering read scaling or routing queries to database copies separate from the write primary.
---

# Read Replicas

Use only when code and evidence warrant it: Measure primary read load and classify reads by freshness needs before routing. Preserve primary reads for read-after-write or other strong freshness requirements unless a consistency strategy is explicit.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test routing, replica unavailability, and read-after-write behavior under simulated lag; monitor both primary and replica load.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A replica is not a current authoritative copy at every moment and adds failure/routing complexity.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#17-read-replicas) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
