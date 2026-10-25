---
name: database-migrations
description: Use when changing a database schema or performing a tracked data transformation across environments.
---

# Database Migrations

Use only when code and evidence warrant it: Inspect schema, data volume, application compatibility, migration tooling, and deployment sequence. Prefer small reversible steps and validate constraints and backfills against representative data.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Apply migration from the previous schema in an isolated environment, test rollback or forward recovery, and run application tests against the result.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A migration fast on local data may block or time out in production; never run an unreviewed destructive migration blindly.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#15-database-migrations) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
