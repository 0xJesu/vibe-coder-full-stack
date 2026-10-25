---
name: database-sharding
description: Use when a single database’s measured capacity or isolation limits prompt evaluation of splitting data across instances.
---

# Database Sharding

Use only when code and evidence warrant it: First test simpler indexing, query, capacity, and partitioning options. If sharding is justified, choose a stable shard key and document routing, hot-key, migration, and cross-shard query behavior.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test key distribution, shard routing, shard failure, and cross-shard operations using realistic skewed data.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Sharding materially increases operational complexity; do not introduce it based on speculative scale.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#19-database-sharding) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
