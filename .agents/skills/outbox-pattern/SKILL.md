---
name: outbox-pattern
description: Use when a committed database change must reliably result in an asynchronous event or message.
---

# Outbox Pattern

Use only when code and evidence warrant it: Write the business change and outbox record in one local transaction; implement bounded publication, acknowledgement, cleanup, and duplicate-safe consumers using existing infrastructure.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Crash between commit and publish, after publish and before marking sent, and during replay; verify eventual delivery without lost business state.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Outbox publication can duplicate events; it does not provide exactly-once delivery and requires monitoring and retention policy.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#44-outbox-pattern) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
