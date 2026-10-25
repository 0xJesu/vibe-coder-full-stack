---
name: explain-analyze
description: Use when inspecting actual database execution behavior to understand a query’s cost or plan.
---

# EXPLAIN ANALYZE

Use only when code and evidence warrant it: Check database documentation and use the least risky supported plan-inspection mode first. Run on representative parameters/data, then compare estimated and observed row counts and expensive plan nodes.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Reproduce the plan in a safe environment and verify the proposed query or index change with before/after measurements.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** EXPLAIN ANALYZE executes the statement in many systems; avoid unsafe writes and unexpectedly expensive production queries.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#12-explain-analyze) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
