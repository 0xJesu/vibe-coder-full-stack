---
name: distributed-tracing
description: Use when one request crosses service boundaries and logs/metrics alone cannot locate latency or failure.
---

# Distributed Tracing

Use only when code and evidence warrant it: Trace only relevant boundaries and propagate context using existing instrumentation conventions. Define sampling, sensitive-data filtering, retention, and correlation with logs/metrics.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Exercise a representative cross-service request and confirm spans correlate, failures/latency are visible, and untrusted or sensitive fields are excluded.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Tracing adds storage and can expose data; do not record secrets or assume one tracing vendor/API.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#50-distributed-tracing) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
