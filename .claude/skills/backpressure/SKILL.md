---
name: backpressure
description: Use when producers can outpace consumers and queues, memory, or latency grow under sustained load.
---

# Backpressure

Use only when code and evidence warrant it: Measure arrival and service rates; define whether to wait, reject, shed, or reduce intake and establish queue/resource bounds with explicit caller behavior.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Load-test beyond consumer capacity; verify backlog remains bounded, producers are slowed or rejected predictably, and recovery drains safely.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Unlimited buffering only defers overload and may exhaust resources; backpressure can surface failures that callers must handle.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#47-backpressure) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
