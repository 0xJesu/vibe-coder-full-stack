---
name: race-conditions
description: Use when diagnosing or preventing bugs whose outcome depends on overlapping operations, stale reads, or timing-sensitive updates.
---

# Race Conditions

Use only when code and evidence warrant it: Identify the shared state and invariant first; prefer atomic database operations or constraints when they suffice, and coordinate only the conflicting region. Make conflict outcomes explicit to callers.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Run concurrent tests that synchronize competing operations at the critical point; assert the invariant, not an assumed execution order.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Timing-only tests are weak evidence; avoid a process-wide lock when a database invariant can solve the problem.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#1-race-conditions) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
