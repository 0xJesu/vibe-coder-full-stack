---
name: idempotency
description: Use when requests, jobs, or callbacks may be delivered more than once and duplicate effects would be harmful; design idempotency keys, including an Idempotency-Key header where appropriate.
---

# Idempotency

Use only when code and evidence warrant it: Define operation scope, identity key, payload equivalence, retention, and response replay. Persist the deduplication decision atomically with the business effect where feasible.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Replay the same request concurrently and after timeout; verify one effect and a stable response, then test key reuse with changed input.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A request key alone is not enough if recording it and applying the effect can split; define expiry and collision behavior.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#25-idempotency) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
