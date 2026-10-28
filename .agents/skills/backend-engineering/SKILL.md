---
name: backend-engineering
description: Implement or review server-side application behavior, routes, business logic, authentication, authorization, data access, integrations, CORS/preflight, and server resource lifecycle or memory leaks. Use when a requirement truly needs server-side code; pair with api-integrator for external API contracts.
---

# Backend Engineering

Do not add a backend, database, queue, or serverless function unless an agreed requirement needs it. Start from the application's existing framework and hosting model; use current official docs for version-specific behavior.

1. **Inspect the real boundary.** Read repository instructions, requirements, architecture/API/security notes, existing routes/services/data access, tests, package scripts, and deployment configuration. Identify which data and actions are trusted, public, user-specific, or privileged.
2. **Specify the operation.** Record caller, input/output, authorization rule, side effects, expected errors, data owner, and acceptance tests. Ask about ambiguous identity, permissions, retention, or destructive behavior before coding.
3. **Validate and authorize on the server.** Treat request parameters, body, headers, uploaded content, and third-party responses as untrusted. Parse and validate at the boundary. Enforce access control on every protected operation on the server; hiding a button or route in the client is not authorization.
4. **Keep responsibilities understandable.** Separate transport handling, validation, domain behavior, and persistence where doing so clarifies the code. Reuse existing patterns; avoid generic frameworks or layers that do not solve a demonstrated problem.
5. **Handle data deliberately.** Use the smallest suitable storage and model. Preserve consistency for multi-write operations; use transactions and constraints when they protect a stated invariant. Plan schema migrations, backups, and rollback before persistent changes. Never copy production records into tests.
6. **Handle failures safely.** Return stable, useful error responses without stack traces, credentials, or internal identifiers. Set timeouts for network calls and bound payload sizes. Add retries only for transient errors when repeating the operation is safe; use idempotency where duplicate side effects are a realistic risk.
7. **Protect configuration and secrets.** Keep privileged credentials server-side and in an approved secret store. Use least privilege, separate environments, redact logs, and ensure secrets are absent from source, examples, CI output, and browser bundles.
8. **Test the boundaries.** Test valid and invalid input, unauthenticated and unauthorized calls, not-found/conflict cases, dependency failures, and persistence behavior. Use isolated synthetic fixtures; never point a test or load script at production without explicit authorization.
9. **Review and teach.** Run relevant tests and type/build checks; inspect response codes and data returned to clients. Explain the data flow, permission checks, persistence choices, and remaining risks in plain language.

## Cross-origin and resource lifecycle checks

- **CORS:** Configure only required trusted origins, methods, and headers. For credentialed requests, return a specific allowed origin rather than `*`; handle `OPTIONS` preflight intentionally. CORS controls browser access to responses, not authentication or authorization. Test allowed and rejected origins, credentialed requests, and preflight responses.
- **Memory leaks:** For suspected memory leaks or sustained heap growth, inspect ownership and cleanup of listeners, timers, observers, streams, sockets, buffers, and task references. Reproduce repeated work with bounded synthetic input, then compare retained heap and resource counts after cleanup; bound long-lived caches and queues.

## Verification checklist

- [ ] The server-side requirement is explicit; unnecessary infrastructure was not added.
- [ ] Input is validated and authorization is enforced at the trusted boundary.
- [ ] Errors and logs reveal no secrets or unnecessary personal data.
- [ ] Data consistency, migration, backup, and recovery needs are addressed.
- [ ] Relevant positive, negative, permission, and dependency-failure tests ran.
- [ ] No production credentials or user data were used during verification.
