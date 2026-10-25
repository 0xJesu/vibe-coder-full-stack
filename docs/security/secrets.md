# Security and secrets

This is introductory safety guidance, not a security certification. Security depends on the actual product, tools, hosting, and data. Ask an experienced reviewer when a design handles sensitive data, real accounts, public access, money, or irreversible actions.

## Course baseline

The course exercises and Tiny Tasks sample require no credentials and should make no network calls. Keep them local, use synthetic data, and do not connect a live Discord account, MCP service, or production system. Do not add authentication or secret-management complexity to the sample without a real requirement.

## Least privilege

Give each person, application, bot, and test only the permissions needed for its specific task, for only as long as needed. Prefer read-only access when changes are unnecessary. Separate development/test access from production access. Review permissions when a task ends or ownership changes. Never disable authentication, request verification, or transport protections merely to make a demo work.

## Secret handling

Secrets include passwords, access tokens, API keys, private keys, signing keys, and OAuth credentials. Keep values out of source code, prompts, chat transcripts, screenshots, logs, test fixtures, commits, and public issue reports. If a future task genuinely requires a secret, use the project's approved secret store or a local environment file that is explicitly ignored by version control; commit only a clearly fake placeholder example. Confirm the destination is appropriate before entering any secret.

If a real secret is exposed, stop using it and tell the owner. Revoke or rotate it with the responsible provider, check for misuse, and remove it from future use. Removing text from the latest file may not remove it from history. Do not reproduce an exposed value in a report.

## Data minimization

Collect and retain only the data needed for an agreed user outcome. Prefer synthetic records for learning and testing. Decide who can read, change, export, and delete real data, and how long it is kept, before building storage or integrations. Do not place personal, confidential, or production data in an AI prompt or course artifact unless an explicitly approved workflow permits it.

## Input boundaries

Treat form text, URLs, files, stored values, tool arguments, and responses from other systems as untrusted. Validate at the boundary: type, size, structure, and allowed values. Use safe output handling appropriate to the technology; never assume a value is safe because it came from an earlier UI check. Keep permissions and ownership checks on the trusted side of the boundary, not in a client-controlled value.

## Human approvals and safe operation

A person must make decisions with material security or product impact: granting access, connecting a live account, sharing data, sending messages, spending money, deleting or migrating real data, and deploying. Review what will change and who may be affected before approval. Course documents do not authorize these actions. Deployment requires explicit human approval; no production action is part of the course.

## Quick review

- [ ] No real secret is present in tracked files, examples, output, logs, or screenshots.
- [ ] Access is limited by purpose and environment; unnecessary permissions are removed.
- [ ] Data collected and retained is limited to the product need.
- [ ] Inputs and external responses are validated at their boundary.
- [ ] Errors do not reveal secrets or internal details.
- [ ] Live integrations, real-data changes, and deployment have explicit human approval.
- [ ] Tests use synthetic data in an isolated local/test environment.
