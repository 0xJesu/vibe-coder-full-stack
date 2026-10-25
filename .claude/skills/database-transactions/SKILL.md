---
name: database-transactions
description: Use when a logical database operation spans multiple writes that must succeed or fail together.
---

# Database Transactions

Use only when code and evidence warrant it: Group only the database steps required by the invariant; define commit and rollback behavior and keep the transaction short. Handle external effects separately through an explicit workflow when needed.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Inject failure after each write and verify no partial database state commits; include a successful end-to-end case.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A transaction does not make an external email, payment, or API call atomic with the database.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#3-database-transactions) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
