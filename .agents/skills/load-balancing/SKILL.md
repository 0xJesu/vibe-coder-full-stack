---
name: load-balancing
description: Use when distributing requests among multiple service instances or improving traffic handling across available backends.
---

# Load Balancing

Use only when code and evidence warrant it: Inspect deployment topology, session/state assumptions, health signals, capacity, and routing policy. Ensure instances can serve the same request safely before changing traffic distribution.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test backend loss, recovery, uneven load, and in-flight requests; verify routing and user-visible behavior.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A load balancer alone does not provide resilience; health checks, capacity, state, and configuration remain critical.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#31-load-balancing) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
