---
name: cache-invalidation
description: Use when cached values become stale after writes or when choosing expiration, refresh, or invalidation behavior.
---

# Cache Invalidation

Use only when code and evidence warrant it: Identify source of truth, cache keys, all write paths, acceptable staleness, and invalidation races. Prefer the simplest bounded TTL when exact invalidation is not required.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test updates, deletes, concurrent refreshes, and stale-entry expiry; verify cache failure falls back safely.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Invalidating one key may miss derived variants; never treat an ordinary cache as authoritative data.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#21-cache-invalidation) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
