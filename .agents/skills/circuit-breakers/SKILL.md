---
name: circuit-breakers
description: Use when repeated calls to a failing dependency consume resources or contribute to cascading failures.
---

# Circuit Breakers

Use only when code and evidence warrant it: Measure dependency failure and latency patterns; define closed/open/half-open behavior, thresholds, reset interval, timeout, and safe fallback before implementation.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Simulate sustained failures and recovery; verify calls are curtailed, limited probes resume, and fallback is visible and safe.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A breaker can mask an outage or reject healthy calls if misconfigured; monitor state transitions and keep fallbacks truthful.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#29-circuit-breakers) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
