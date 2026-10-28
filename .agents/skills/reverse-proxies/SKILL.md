---
name: reverse-proxies
description: Use when routing client traffic through reverse proxies or API gateways for backend selection, TLS handling, filtering, or request controls.
---

# Reverse Proxies

Use only when code and evidence warrant it: Inspect current network path, trust boundaries, headers, TLS ownership, timeouts, body limits, and client-IP handling. Add only functions required by the system.

For API gateways, identify required per-route policies such as authentication integration, quotas/rate limits, version routing, or request/response transformations. Assign enforcement deliberately between gateway and application; keep business authorization enforced by the application and avoid duplicating policy without a clear boundary.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Test routing, malformed input, large/slow requests, backend failure, and trusted header handling in a safe environment.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** A proxy is security-sensitive and becomes part of the request path; never trust forwarded headers from arbitrary clients.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#34-reverse-proxies) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
