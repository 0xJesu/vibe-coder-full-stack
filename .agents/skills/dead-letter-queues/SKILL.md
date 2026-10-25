---
name: dead-letter-queues
description: Use when repeatedly failing queued messages must be retained for diagnosis or controlled recovery instead of looping forever.
---

# Dead Letter Queues

Use only when code and evidence warrant it: Define retry count, failure classification, message context, alerting, retention, safe replay, and deletion policy. Preserve enough information without leaking secrets.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Force permanent and transient failures; verify only exhausted items are diverted and replay is controlled and duplicate-safe.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A dead-letter queue is not self-healing; unmonitored backlog and unsafe replay can lose or repeat business effects.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#36-dead-letter-queues) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
