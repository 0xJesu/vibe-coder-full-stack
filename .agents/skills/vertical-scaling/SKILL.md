---
name: vertical-scaling
description: Use when one instance’s measured CPU, memory, or I/O limits suggest that a larger resource allocation may help.
---

# Vertical Scaling

Use only when code and evidence warrant it: Profile the bottleneck and compare an incremental resource increase with query/code fixes and scaling alternatives. Check capacity ceilings, cost, and restart or failover implications.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Benchmark representative load before and after and verify resource use, latency, and recovery behavior.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A larger instance does not fix inefficient work or a single failure point; check provider-specific limits rather than assuming capacity.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#33-vertical-scaling) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
