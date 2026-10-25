---
name: replication-lag
description: Use when replica-backed reads may be stale or when a user observes delayed visibility after a write.
---

# Replication Lag

Use only when code and evidence warrant it: Trace write-to-replica visibility and define the product’s freshness expectation. Use primary reads, session stickiness, or another documented approach only for paths that require read-after-write.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Introduce controlled lag in tests and verify freshness-sensitive flows and ordinary stale-tolerant reads behave as specified.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Lag is variable; do not promise a fixed bound without evidence and monitoring.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#18-replication-lag) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
