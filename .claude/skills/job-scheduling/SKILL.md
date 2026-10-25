---
name: job-scheduling
description: Use when a task must run once at a specified time or recur on a defined schedule.
---

# Job Scheduling

Use only when code and evidence warrant it: Define timezone, missed-run behavior, overlap policy, duration, retry, and duplicate protection. Reuse existing scheduler mechanisms unless a concrete gap requires change.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test time boundaries, daylight-saving changes where relevant, overlapping runs, missed execution, and retry behavior using controllable time.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Scheduling is not a guarantee of exact execution time; avoid destructive jobs without dry-run, audit, and recovery controls.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#38-job-scheduling) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
