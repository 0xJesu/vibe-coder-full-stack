---
name: webhook-retries
description: Use when implementing or diagnosing repeated webhook delivery after timeouts, negative responses, or transient failures.
---

# Webhook Retries

Use only when code and evidence warrant it: Establish actual sender retry behavior from primary documentation. Acknowledge only after durable acceptance, store a stable event identity, and process duplicates safely.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Replay identical events and simulate timeout after commit; verify one business effect, correct acknowledgement, and recoverable failures.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Delivery may be duplicated or reordered; do not assume retry schedule or exact semantics without provider evidence.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#41-webhook-retries) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
