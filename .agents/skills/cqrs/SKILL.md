---
name: cqrs
description: Use when read and write needs are materially different and a separate model could address a demonstrated complexity or performance need.
---

# CQRS

Use only when code and evidence warrant it: Measure current bottleneck and compare simpler query/index improvements first. Define command validation, read-model ownership, projection lag, and consistency expectations before separating paths.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test command invariants and projection updates, including delayed or failed projection processing and user read-after-write expectations.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Separate models increase synchronization and operational burden; do not adopt CQRS as a default architecture.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#45-cqrs) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
