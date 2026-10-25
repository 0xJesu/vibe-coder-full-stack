---
name: retry-mechanisms
description: Use when a temporary failure may recover and repeating the operation is safe within a defined deadline.
---

# Retry Mechanisms

Use only when code and evidence warrant it: Classify transient versus permanent failures; set attempt and time limits, preserve idempotency for side effects, and avoid retrying at multiple layers without a budget.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Inject transient and permanent failures; verify bounded attempts, deadline handling, and no duplicate side effects.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Retries amplify load during outages and can worsen overload; expose attempt counts and final failures.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#26-retry-mechanisms) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
