---
name: event-driven-architecture
description: Use when components need to react to facts asynchronously or decouple producers from multiple consumers.
---

# Event-Driven Architecture

Use only when code and evidence warrant it: Define event ownership, schema/versioning, delivery, ordering, replay, and consumer failure semantics. Compare with a simpler direct call before separating components.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test duplicate/out-of-order events, schema evolution, consumer outage, and end-to-end observable outcomes.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Events make control flow less direct and can create stale projections; avoid a distributed event system for a simple synchronous workflow.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#39-event-driven-architecture) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
