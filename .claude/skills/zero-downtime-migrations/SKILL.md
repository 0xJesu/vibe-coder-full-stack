---
name: zero-downtime-migrations
description: Use when schema changes must coexist with running application versions and service availability matters.
---

# Zero-Downtime Migrations

Use only when code and evidence warrant it: Plan an expand-migrate-contract sequence: add compatible schema, deploy dual-compatible code, backfill safely, switch reads/writes, then remove obsolete schema in a later release.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test old and new application versions against each intermediate schema; simulate interrupted backfill and rollback boundaries.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Availability is an objective, not a guarantee; destructive steps and database locking require production-specific review.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#16-zero-downtime-migrations) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
