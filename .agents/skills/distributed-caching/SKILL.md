---
name: distributed-caching
description: Use when selecting caching strategies, when multiple application instances need a shared cache, or when local caches cause measurable duplication or inconsistency.
---

# Distributed Caching

Use only when code and evidence warrant it: Confirm local caching is insufficient and identify source of truth, key namespace, TTL, invalidation, outage fallback, and sensitive data risks. Keep cached values reconstructible where possible.

For a new caching strategy, choose a cache layer (browser/CDN/HTTP, in-process, or shared/distributed) and a read/write pattern (such as cache-aside, read-through, or write-through) only when it fits the system. Define freshness, source of truth, cacheable data and sensitivity, and bypass/failure behavior before adding a cache. Use the focused skills below for invalidation, stampede, and eviction details.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test cache hit/miss, service outage, stale values, and concurrent updates across instances; compare load and latency to baseline.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Networked cache availability and consistency become dependencies; avoid storing irreplaceable data as cache.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#24-distributed-caching) — term definition and limitations.
- [Cache invalidation](../cache-invalidation/SKILL.md) — freshness, TTL, refresh, and write-path behavior.
- [Cache stampedes](../cache-stampedes/SKILL.md) — concurrent rebuilds after expiry or misses.
- [Redis eviction](../redis-eviction/SKILL.md) — memory limits and key eviction behavior.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
