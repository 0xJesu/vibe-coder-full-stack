---
name: api-integrator
description: Integrate an application with an external or internal API using explicit contracts, boundary validation, safe authentication, timeout configuration, and resilient tests. Use when adding, changing, or troubleshooting an API client or endpoint.
---

# API Integrator

1. **Inspect.** Read instructions, clients, configuration, tests, and API docs. Confirm operation, data, environment, and permissions.
2. **Define the contract.** Record endpoint, schemas, status/error codes, pagination, and limits. Pin an API version; do not infer undocumented behavior.
3. **Validate boundaries.** Validate request and response boundaries, types, and sizes. Return safe errors; never log tokens or sensitive payloads.
4. **Handle access safely.** Use least privilege, environment/managed secrets, TLS, and redacted logs.
5. **Bound failure.** Set timeouts. Retry transient safe calls with bounded backoff; use idempotency for writes and never blindly repeat unsafe operations.
6. **Test in layers.** Test mocks for success, invalid data, auth, timeout, limits, and retries. Use approved sandbox integration tests only; never use customer data.
7. **Review.** Ask an agent to probe malformed responses, replay, permissions, and outages; fix and retest.

## Verification

Verify docs, secrets, failure bounds, and actual tests. Disclose risks; require human review before production. Tests are not proof.
