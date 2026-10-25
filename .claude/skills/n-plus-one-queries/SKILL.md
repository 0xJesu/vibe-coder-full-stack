---
name: n-plus-one-queries
description: Use when a page, endpoint, or job issues repeated per-record database queries or latency grows with result count.
---

# N+1 Queries

Use only when code and evidence warrant it: Trace query count for a representative request and identify the repeated relation. Prefer targeted eager loading, batching, or a join only when it avoids unnecessary data transfer.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Assert query count stays bounded as fixture size increases and confirm results, pagination, and memory use remain reasonable.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Do not indiscriminately preload every relation; it can replace query overhead with large payloads or duplicate rows.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#9-n1-queries) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
