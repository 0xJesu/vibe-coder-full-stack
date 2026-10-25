---
name: partitioning
description: Use when managing a large table or dataset and access/retention patterns may benefit from dividing it into partitions.
---

# Partitioning

Use only when code and evidence warrant it: Inspect the database’s partitioning model, query predicates, retention needs, and current plan. Choose a partition key aligned to common filters and ensure queries can prune irrelevant partitions.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Compare plans and maintenance operations on realistic partition volumes, including queries missing the partition key.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Partitioning is not automatically faster and can complicate uniqueness, foreign keys, and migrations.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#20-partitioning) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
