---
name: cache-stampedes
description: Use when expiry or cache misses cause many concurrent requests to recompute the same expensive value.
---

# Cache Stampedes

Use only when code and evidence warrant it: Measure synchronized rebuilds and identify hot keys. If material, add one suitable control such as request coalescing, staggered TTL, or stale-while-refresh, with bounded waits.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Expire a hot key under concurrent load; verify only bounded rebuild work occurs and stale/failure behavior is intentional.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Coordination itself adds complexity and may become a bottleneck; do not solve an unmeasured risk with distributed locks.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#23-cache-stampedes) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
