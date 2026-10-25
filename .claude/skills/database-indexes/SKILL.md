---
name: database-indexes
description: Use when a measured query is slow and an index or index change is being considered.
---

# Database Indexes

Use only when code and evidence warrant it: Match candidate index columns and order to real filters, joins, sorting, and selectivity; inspect existing indexes and write costs before proposing changes.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Compare representative query plans and latency before/after on realistic data; verify uniqueness and write workloads if relevant.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Indexes consume storage and slow writes; do not add one solely because a column appears in a query.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#10-database-indexes) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
