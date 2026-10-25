---
name: security-and-secrets
description: Reduce common security and credential-handling risks in application changes, integrations, and reviews. Use when touching authentication, authorization, input/output, personal data, dependencies, configuration, logs, or deployment secrets.
---

# Security and Secrets

1. **Inspect.** Read rules, code, dependencies, and tests. Identify assets, trust boundaries, and consequential unknowns.
2. **Minimize access and data.** Use least privilege, minimize data, and deny by default.
3. **Handle secrets safely.** Load secrets from environment/approved stores; never put real credentials in source, tests, examples, or logs. If exposed, notify the owner and revoke or rotate promptly.
4. **Validate both directions.** Validate inputs, authorize server-side, encode outputs, and avoid unsafe parsing or sensitive errors.
5. **Manage dependencies carefully.** Prefer necessary maintained packages; check advisories and lockfile changes. Review unknown packages and scripts before use.
6. **Test and challenge.** Use synthetic security tests; have an agent probe the change and inspect permissions, secrets, and dependencies.
7. **Report honestly.** Rerun checks and report gaps. Never claim perfect security or risk-free tests.

## Verification

Verify permissions, secret handling, validation, data minimization, and tests. Disclose risks; require human review before release.
