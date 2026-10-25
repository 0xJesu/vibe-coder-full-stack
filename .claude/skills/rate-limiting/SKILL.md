---
name: rate-limiting
description: Use when protecting an endpoint or shared resource from excessive request rates or enforcing a fair usage policy.
---

# Rate Limiting

Use only when code and evidence warrant it: Define identity, limit window/burst, costs per request, trusted client identity, and user-facing rejection semantics. Choose enforcement scope based on existing deployment, not assumed distribution.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test boundary rates, bursts, identity spoofing, shared clients, and clock/concurrency behavior; verify legitimate traffic remains usable.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Limits can be evaded or unfair if identity is wrong; distributed enforcement and response codes are implementation-specific.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#30-rate-limiting) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
