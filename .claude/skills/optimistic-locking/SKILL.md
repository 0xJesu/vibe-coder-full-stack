---
name: optimistic-locking
description: Use when concurrent edits are possible but conflicts are expected to be uncommon and stale writes must be detected.
---

# Optimistic Locking

Use only when code and evidence warrant it: Add or reuse a version token; update conditionally on the version read, and define a clear conflict response or bounded re-read/retry policy. Keep side effects after successful commit.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Make two writers load the same version; verify only one update succeeds and the other receives a conflict without losing data.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Do not silently overwrite or retry forever; high conflict rates may make this approach unsuitable.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#6-optimistic-locking) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
