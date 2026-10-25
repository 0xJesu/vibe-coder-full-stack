---
name: database-design
description: Choose or review an application's persistent data model, schema, relationships, constraints, migrations, and indexes. Use only when product requirements call for persistence; do not add a database to a local or static app that does not need one.
---

# Database Design

Database decisions are driven by data lifecycle, correctness, access, and measured query needs—not by a desire to add infrastructure. Pair this skill with `system-architecture`, `backend-engineering`, `database-migrations`, and `security-and-secrets` when their concerns apply.

1. **Confirm persistence is needed.** Read the requirements and inspect current storage. Establish which data must survive reloads/devices, who owns it, expected retention, access patterns, and what happens if data is lost. If browser-local or in-memory storage meets the stated need, do not introduce a server database.
2. **Record data facts.** Identify entities, fields, relationships, lifecycle states, sensitive fields, source of truth, and deletion/retention rules. Distinguish confirmed facts from assumptions. Ask the owner about ambiguous identity, sharing, or recovery needs.
3. **Select the simplest suitable store.** Use the stack's supported and already configured data store where possible. Explain trade-offs such as relational integrity, document flexibility, access model, operational burden, backups, geographic/data-residency constraints, and cost. Do not choose distributed storage, replicas, or sharding without measured requirements.
4. **Model invariants explicitly.** Define primary identifiers, required/optional fields, relationships, unique values, and allowed states. Use database constraints for invariants that must remain true across clients and concurrent requests. Document how invalid or orphaned records are prevented.
5. **Design read/write patterns.** Map the main user journeys to queries and writes. Avoid loading excessive data or per-record query loops. Add indexes only for known query patterns, using explain/measurement when available; each index adds write and storage cost.
6. **Plan changes to existing data.** Use the repository's migration mechanism. Make changes compatible with currently running code where needed; describe backup, migration, validation, rollback, and data-loss risk. Never delete or rewrite production data to simplify a test.
7. **Protect data.** Apply least privilege and server-side access control. Minimize sensitive fields, logs, and retention. Use encrypted connections and platform-managed secrets where relevant. Test access across users/tenants, not only the happy path.
8. **Test the model.** Cover constraints, relationships, transaction boundaries, duplicate creation, concurrent updates where relevant, migration behavior, and backup/restore assumptions in an isolated environment with synthetic fixtures.
9. **Document and review.** Update `docs/architecture.md`, `docs/api.md`, `docs/security.md`, `docs/testing.md`, and `docs/devops.md` where relevant. Explain why the chosen store is sufficient, what it does not solve, and what evidence would justify a more complex design.

## Verification checklist

- [ ] A concrete persistence need and data lifecycle are written down.
- [ ] The smallest suitable model/store is selected; unnecessary distributed patterns are excluded.
- [ ] Important invariants and authorization boundaries are enforced at the data/server boundary.
- [ ] Migrations, backups, rollback, retention, and deletion impacts are understood.
- [ ] Queries match known app journeys; indexes are evidence-led.
- [ ] Tests use synthetic data in an isolated environment and cover meaningful failure cases.
