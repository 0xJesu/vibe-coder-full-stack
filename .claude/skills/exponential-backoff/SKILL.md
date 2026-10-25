---
name: exponential-backoff
description: Use when retry delays should grow after repeated transient failures to reduce pressure on an unavailable dependency.
---

# Exponential Backoff

Use only when code and evidence warrant it: Set a base delay, multiplier, cap, total deadline, and retryable error set based on the caller’s latency budget; combine with jitter when clients may synchronize.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Use a controllable clock to verify the delay sequence is capped and attempts stop at the deadline.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Large delays can strand useful work, while uncapped growth can exceed deadlines; avoid retrying permanent errors.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#27-exponential-backoff) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
