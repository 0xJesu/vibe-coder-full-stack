---
name: deadlocks
description: Use when database or resource operations can wait on one another, deadlock errors occur, or lock ordering is being designed.
---

# Deadlocks

Use only when code and evidence warrant it: Map resources acquired by each path and impose one consistent acquisition order. Keep transactions short and treat the database-selected victim as a retryable failure only when retrying the whole operation is safe.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Exercise opposing operations concurrently with bounded timeouts; verify deadlock errors are surfaced or safely retried and invariants remain intact.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Never retry blindly or hold locks across network calls; lock behavior differs among systems.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#2-deadlocks) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
