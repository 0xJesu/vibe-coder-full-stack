---
name: query-optimization
description: Use when a database query is a measured performance or resource bottleneck and its shape can be improved.
---

# Query Optimization

Use only when code and evidence warrant it: Capture representative SQL, row counts, latency, and plan; reduce unnecessary work, columns, or round trips before adding infrastructure. Preserve semantics and result ordering.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Benchmark equivalent outputs on realistic data and inspect query count, rows examined, latency, and resource use.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Avoid tuning from tiny fixtures or query aesthetics; improvements in one workload may regress another.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#11-query-optimization) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
