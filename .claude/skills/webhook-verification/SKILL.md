---
name: webhook-verification
description: Use when accepting external webhook requests that can trigger state changes or privileged actions.
---

# Webhook Verification

Use only when code and evidence warrant it: Read the sender’s primary signing documentation and current implementation; preserve the exact raw body where required, verify signature/timestamp with constant-time comparison, and protect secrets.

## Safe workflow

1. Inspect existing code, tests, data flow, and operational evidence; state the invariant.
2. Decide if this pattern is needed; prefer the smallest fix over added infrastructure.
3. Implement one compatible change using existing abstractions and documented behavior.
4. Test normal, boundary, and relevant failure or concurrency cases.
5. Adversarially try to break it: Use official test vectors or locally generated signatures; reject tampering, stale timestamps, malformed headers, and unsigned requests.
6. Review the diff, observability, rollout, and rollback or recovery plan.

**Verification:** Assert the intended invariant in tests. **Caution:** Do not invent provider-specific verification steps or trust payload fields alone; verification must follow the actual provider’s protocol.

## References

- [Distributed systems and data glossary](../../../education/glossary/distributed-systems-and-data.md#40-webhook-verification) — term definition and limitations.
- [X source context](https://x.com/LoopandPixels/status/2113866553770840064) — context, not authority; verify claims against project behavior and primary documentation.
