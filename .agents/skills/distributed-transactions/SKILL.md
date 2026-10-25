---
name: distributed-transactions
description: Use when one logical business operation spans independent services or databases and consistency guarantees are under review.
---

# Distributed Transactions

Use only when code and evidence warrant it: Map each participant, failure point, and required invariant. Compare coordination with a workflow/saga and compensating actions; choose the least complex guarantee that meets requirements.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Inject failures before and after each participant’s commit and verify recovery, compensation, duplicate safety, and user-visible status.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A local database transaction cannot cover remote services; coordinated commits add availability and recovery complexity.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#43-distributed-transactions) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
