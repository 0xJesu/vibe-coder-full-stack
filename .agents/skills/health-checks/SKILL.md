---
name: health-checks
description: Use when readiness or liveness signals determine whether a process should receive traffic or be restarted.
---

# Health Checks

Use only when code and evidence warrant it: Separate process liveness from readiness to serve. Keep checks bounded and diagnostic; include dependencies only when their state should truly affect routing.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test startup, dependency slowdown, partial outage, and recovery; verify checks do not cause cascading removal or restart loops.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Overly broad checks can take healthy instances out during dependency outages; do not use a liveness probe as a full system test.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#49-health-checks) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
