---
name: distributed-caching
description: Use when multiple application instances need a shared cache or local caches cause measurable duplication or inconsistency.
---

# Distributed Caching

Use only when code and evidence warrant it: Confirm local caching is insufficient and identify source of truth, key namespace, TTL, invalidation, outage fallback, and sensitive data risks. Keep cached values reconstructible where possible.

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
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
