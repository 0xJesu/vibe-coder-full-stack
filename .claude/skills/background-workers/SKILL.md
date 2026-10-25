---
name: background-workers
description: Use when slow, deferred, or retryable tasks should run outside the user-facing request path.
---

# Background Workers

Use only when code and evidence warrant it: Inspect task lifecycle and queue/worker facilities already present. Make task input explicit, work bounded, effects idempotent where needed, and user-visible status understandable.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test worker restart during a task, duplicate execution, transient failure, and eventual completion; verify queue depth and failures are observable.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A worker may stop or receive a task more than once; do not assume exactly-once execution.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#37-background-workers) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
