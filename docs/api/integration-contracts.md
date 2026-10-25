# API and integration contracts

A contract is an explicit agreement about what one part of a system may send and what it can expect back. Write the contract before connecting components so both sides handle valid input and failure consistently. This document is provider-neutral; consult the selected product's official documentation for exact behavior rather than guessing endpoint details.

## Scope for the sample

Tiny Tasks as taught is a local browser-only sample with no public API and no external service. The following is reusable guidance for a future project, not a requirement to add an API to the capstone.

## Describe every boundary

For each endpoint, tool, webhook, or service call, record its purpose, owner, caller, request fields and types, response fields and types, permitted values and size limits, authentication and authorization requirements, expected failure cases, timeout/retry behavior, and whether it changes state. Keep examples synthetic and avoid real credentials or personal data.

### Illustrative task operation

A future implementation might expose an operation equivalent to “create task” with a required short text title and a response containing an opaque task identifier, the normalized title, and active status. This is a conceptual shape only: it does not specify an HTTP route, payload format, or framework. Decide and document exact names, length limits, identifier format, and duplicate behavior for the actual product.

## Validation and authorization

- Validate untrusted input at the boundary, even if a user interface also validates it. Check type, required fields, length, allowed range, and structure; reject unexpected fields when appropriate.
- Normalize only where the product rules say to do so. Do not silently change meaningful user data.
- Authenticate the caller when the resource is not intentionally public. Authorization is separate: check that this authenticated caller may perform this action on this specific data.
- Never treat a browser-supplied user ID, role, or ownership claim as proof of permission. For the single-person local sample, do not invent sign-in or identity handling.

## Error behavior

Return or show predictable, documented error categories. A simple contract can distinguish invalid input, unauthenticated or unauthorized access, missing resource, conflict/duplicate, rate limiting, and unexpected service failure where those cases apply. Include a stable machine-readable category and a safe human-readable explanation when an API is involved. Do not expose stack traces, secrets, internal hostnames, or private data. The caller should not display an error as success.

Document whether a failed request may have partially changed state. If the caller cannot know whether an operation completed (for example, the reply timed out), do not blindly repeat a non-idempotent action.

## Timeouts, retries, and idempotency

Choose a timeout appropriate to the user-facing operation and the dependency's documented behavior; write down the chosen value and why. There is no single safe timeout for every service. A user interface should remain understandable while waiting and recover clearly after timeout. Retry only when the operation and provider contract make it safe; use bounded retries with appropriate delay rather than an unbounded retry loop.

An idempotent operation can be repeated without accidentally applying the same effect twice. For create/payment/message-like operations, decide how duplicates are identified and handled before adding automatic retries. If an idempotency key is supported, document its scope, lifetime, and behavior using the actual provider's official specification. Do not assume an endpoint supports such a key.

## Versioning and change

Treat changes to required fields, meanings, permissions, or response behavior as contract changes. Prefer changes that preserve existing callers when practical. Version only when compatibility needs justify it; do not add a version scheme as ceremony. Document the compatibility window, migration approach, and removal plan with the people who own affected clients. Verify exact provider versioning rules from official documentation.

## Integration checklist

- [ ] The caller, owner, data crossing the boundary, and purpose are clear.
- [ ] Input and output shape, constraints, and validation are written down.
- [ ] Authentication and per-resource authorization are distinct and understood.
- [ ] Expected errors, partial outcomes, timeout, and retry behavior are documented.
- [ ] Duplicate requests cannot create unintended repeated effects.
- [ ] Version changes have an agreed compatibility and migration approach.
- [ ] Contract tests use synthetic fixtures and do not call live services by default.
- [ ] No secret values or personal/customer data appear in examples, logs, tests, or prompts.
