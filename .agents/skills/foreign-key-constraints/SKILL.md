---
name: foreign-key-constraints
description: Use when modeling or validating references between relational records, or removing dangling references safely.
---

# Foreign Key Constraints

Use only when code and evidence warrant it: Identify parent/child lifecycle, nullability, delete/update behavior, existing orphan rows, and migration impact. Add a database constraint when relational integrity is a required invariant.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test valid references, missing parents, null cases, and configured delete behavior through the real database engine.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Constraint validation and locking may affect large tables; do not assume cascade deletion is appropriate.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#13-foreign-key-constraints) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
