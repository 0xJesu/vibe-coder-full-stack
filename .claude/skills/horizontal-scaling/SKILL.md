---
name: horizontal-scaling
description: Use when measured workload requires more parallel service instances and the application can safely run more than one.
---

# Horizontal Scaling

Use only when code and evidence warrant it: Find the actual bottleneck first, including database and shared dependencies. Check statelessness, session storage, job duplication, and capacity limits before adding instances.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Load-test with multiple instances and verify throughput, shared-state correctness, autoscaling signals, and dependency headroom.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Scaling can move rather than remove a bottleneck and increases operational cost; avoid scaling on CPU alone without service goals.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#32-horizontal-scaling) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
