---
name: event-sourcing
description: Use when the event history itself is a required source of truth for reconstruction, audit, or temporal business behavior.
---

# Event Sourcing

Use only when code and evidence warrant it: Confirm event history is a real requirement; define event schema evolution, correction, replay, privacy/retention, snapshots, and projection strategy before changing storage.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Replay representative event streams and verify deterministic state, schema upgrades, corrections, and recovery from partial projection failure.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Event sourcing is not merely an audit log; immutable histories complicate deletion, privacy, and changing business meaning.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#46-event-sourcing) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
