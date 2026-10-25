---
name: pessimistic-locking
description: Use when conflicting concurrent operations must serialize and the database can protect the relevant rows or resources.
---

# Pessimistic Locking

Use only when code and evidence warrant it: Confirm the invariant cannot be met more simply with a conditional update or constraint. Lock the smallest resource set, acquire locks in a consistent order, and release them quickly.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Run competing transactions against the same resource; verify serialization, timeout handling, and correctness under rollback.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Locks can reduce throughput and cause deadlocks; never assume lock syntax or behavior is portable.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#7-pessimistic-locking) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
