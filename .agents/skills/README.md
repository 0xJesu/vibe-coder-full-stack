# Skill catalog

Each skill is a repository-local Agent Skills package: a directory containing a standard `SKILL.md` with concise instructions. Skills are agent guidance, not executable software. If your coding tool does not discover `.agents/skills/` automatically, open the specific skill file explicitly. Tool-specific setup and the full-kit installer are described in [agent onboarding](../../docs/agent-onboarding.md).

## Project workflow and software delivery

- [`api-integrator`](api-integrator/SKILL.md) — Integrate an application with an external or internal API using explicit contracts, boundary validation, safe authentication, timeout configuration, and resilient tests. Use when adding, changing, or troubleshooting an API client or endpoint.
- [`backend-engineering`](backend-engineering/SKILL.md) — Implement or review server-side application behavior, routes, business logic, authentication, authorization, data access, integrations, CORS/preflight, and server resource lifecycle or memory leaks. Use when a requirement truly needs server-side code; pair with api-integrator for external API contracts.
- [`cloudflare-deployment`](cloudflare-deployment/SKILL.md) — Prepare or deploy an existing web app to Cloudflare Workers or Pages. Use when choosing a Cloudflare target, configuring Wrangler, validating a preview, managing bindings or secrets, or planning a deployment and rollback.
- [`database-design`](database-design/SKILL.md) — Choose or review an application's persistent data model, schema, relationships, constraints, migrations, and indexes. Use only when product requirements call for persistence; do not add a database to a local or static app that does not need one.
- [`devops-delivery`](devops-delivery/SKILL.md) — Prepare a safe, observable software delivery path covering configuration, CI, artifacts, deployment readiness, health checks, and rollback. Use when changing build/release workflows or preparing an application for a deployment.
- [`discord-bot-builder`](discord-bot-builder/SKILL.md) — Build or change a Discord app or bot using current official platform guidance, least privilege, secure interaction handling, and isolated testing. Use for slash commands, components, bot events, installation, or Discord integration work.
- [`frontend-engineering`](frontend-engineering/SKILL.md) — Implement or refactor a web application's frontend code, components, routing, forms, client state, browser behavior, and client-side memory leaks. Use alongside ui-ux-quality when building or changing an interface; follow the app's existing framework and design system.
- [`mcp-server-builder`](mcp-server-builder/SKILL.md) — Build or review an MCP server with current SDK and transport guidance, deliberate tools/resources/prompts, safe approvals, and local Inspector testing. Use when exposing application capabilities to an MCP host or debugging an MCP server.
- [`requirements-planner`](requirements-planner/SKILL.md) — Turn an unclear software request into a reviewable, testable scope with user stories, acceptance criteria, assumptions, and edge cases. Use before designing or implementing a feature when requirements need clarification or documentation.
- [`security-and-secrets`](security-and-secrets/SKILL.md) — Reduce common security and credential-handling risks in application changes, integrations, and reviews. Use when touching authentication, authorization, input/output, personal data, dependencies, configuration, logs, or deployment secrets.
- [`system-architecture`](system-architecture/SKILL.md) — Design or review a software feature’s components, boundaries, data flow, and key trade-offs without overengineering. Use when planning a new system, changing major behavior, or comparing implementation approaches.
- [`test-and-adversary`](test-and-adversary/SKILL.md) — Select useful unit, integration, and end-to-end tests, then probe changes for realistic failure and abuse cases. Use when implementing or reviewing behavior, boundaries, permissions, or reliability-sensitive code.
- [`ui-ux-quality`](ui-ux-quality/SKILL.md) — Plan, build, or review usable and accessible interfaces, including flows, responsive layouts, feedback states, and interaction details. Use for web, mobile, or chatbot UI changes and visual/keyboard quality checks.
- [`vibe-project-builder`](vibe-project-builder/SKILL.md) — Guide an AI coding agent through a small full-stack project task from repository inspection to tested implementation and human review. Use when starting or advancing a project feature, prototype, or scoped change.

## Engineering term skills

- [`acid-properties`](acid-properties/SKILL.md) — Use when reviewing transaction guarantees, data integrity requirements, or claims about database consistency and durability.
- [`background-workers`](background-workers/SKILL.md) — Use when slow, deferred, or retryable tasks should run outside the user-facing request path.
- [`backpressure`](backpressure/SKILL.md) — Use when producers can outpace consumers and queues, memory, or latency grow under sustained load.
- [`cache-invalidation`](cache-invalidation/SKILL.md) — Use when cached values become stale after writes or when choosing expiration, refresh, or invalidation behavior.
- [`cache-stampedes`](cache-stampedes/SKILL.md) — Use when expiry or cache misses cause many concurrent requests to recompute the same expensive value.
- [`circuit-breakers`](circuit-breakers/SKILL.md) — Use when repeated calls to a failing dependency consume resources or contribute to cascading failures.
- [`connection-pooling`](connection-pooling/SKILL.md) — Use when configuring or diagnosing reuse and capacity of database connections in an application or worker fleet.
- [`cqrs`](cqrs/SKILL.md) — Use when read and write needs are materially different and a separate model could address a demonstrated complexity or performance need.
- [`database-indexes`](database-indexes/SKILL.md) — Use when a measured query is slow and an index or index change is being considered.
- [`database-migrations`](database-migrations/SKILL.md) — Use when changing a database schema or performing a tracked data transformation across environments.
- [`database-sharding`](database-sharding/SKILL.md) — Use when a single database’s measured capacity or isolation limits prompt evaluation of splitting data across instances.
- [`database-transactions`](database-transactions/SKILL.md) — Use when a logical database operation spans multiple writes that must succeed or fail together.
- [`dead-letter-queues`](dead-letter-queues/SKILL.md) — Use when repeatedly failing queued messages must be retained for diagnosis or controlled recovery instead of looping forever.
- [`deadlocks`](deadlocks/SKILL.md) — Use when database or resource operations can wait on one another, deadlock errors occur, or lock ordering is being designed.
- [`distributed-caching`](distributed-caching/SKILL.md) — Use when selecting caching strategies, when multiple application instances need a shared cache, or when local caches cause measurable duplication or inconsistency.
- [`distributed-tracing`](distributed-tracing/SKILL.md) — Use when one request crosses service boundaries and logs/metrics alone cannot locate latency or failure.
- [`distributed-transactions`](distributed-transactions/SKILL.md) — Use when one logical business operation spans independent services or databases and consistency guarantees are under review.
- [`event-driven-architecture`](event-driven-architecture/SKILL.md) — Use when components need to react to facts asynchronously or decouple producers from multiple consumers.
- [`event-sourcing`](event-sourcing/SKILL.md) — Use when the event history itself is a required source of truth for reconstruction, audit, or temporal business behavior.
- [`eventual-consistency`](eventual-consistency/SKILL.md) — Use when replicas, caches, or derived views update asynchronously and temporary disagreement is possible.
- [`explain-analyze`](explain-analyze/SKILL.md) — Use when inspecting actual database execution behavior to understand a query’s cost or plan.
- [`exponential-backoff`](exponential-backoff/SKILL.md) — Use when retry delays should grow after repeated transient failures to reduce pressure on an unavailable dependency.
- [`foreign-key-constraints`](foreign-key-constraints/SKILL.md) — Use when modeling or validating references between relational records, or removing dangling references safely.
- [`graceful-shutdown`](graceful-shutdown/SKILL.md) — Use when services or workers must stop during deployment, scaling, or restart without abandoning active requests or tasks.
- [`health-checks`](health-checks/SKILL.md) — Use when readiness or liveness signals determine whether a process should receive traffic or be restarted.
- [`horizontal-scaling`](horizontal-scaling/SKILL.md) — Use when measured workload requires more parallel service instances and the application can safely run more than one.
- [`idempotency`](idempotency/SKILL.md) — Use when requests, jobs, or callbacks may be delivered more than once and duplicate effects would be harmful; design idempotency keys, including an Idempotency-Key header where appropriate.
- [`isolation-levels`](isolation-levels/SKILL.md) — Use when concurrent transactions expose inconsistent reads, lost updates, serialization failures, or when changing transaction isolation.
- [`jitter`](jitter/SKILL.md) — Use when many clients or workers could retry in synchrony and produce bursts against a recovering service.
- [`job-scheduling`](job-scheduling/SKILL.md) — Use when a task must run once at a specified time or recur on a defined schedule.
- [`load-balancing`](load-balancing/SKILL.md) — Use when distributing requests among multiple service instances or improving traffic handling across available backends.
- [`message-queues`](message-queues/SKILL.md) — Use when work benefits from asynchronous buffering or producer-consumer decoupling beyond what a direct call can safely provide.
- [`n-plus-one-queries`](n-plus-one-queries/SKILL.md) — Use when a page, endpoint, or job issues repeated per-record database queries or latency grows with result count.
- [`optimistic-locking`](optimistic-locking/SKILL.md) — Use when concurrent edits are possible but conflicts are expected to be uncommon and stale writes must be detected.
- [`outbox-pattern`](outbox-pattern/SKILL.md) — Use when a committed database change must reliably result in an asynchronous event or message.
- [`partitioning`](partitioning/SKILL.md) — Use when managing a large table or dataset and access/retention patterns may benefit from dividing it into partitions.
- [`pessimistic-locking`](pessimistic-locking/SKILL.md) — Use when conflicting concurrent operations must serialize and the database can protect the relevant rows or resources.
- [`query-optimization`](query-optimization/SKILL.md) — Use when a database query is a measured performance or resource bottleneck and its shape can be improved.
- [`race-conditions`](race-conditions/SKILL.md) — Use when diagnosing or preventing bugs whose outcome depends on overlapping operations, stale reads, or timing-sensitive updates.
- [`rate-limiting`](rate-limiting/SKILL.md) — Use when protecting an endpoint or shared resource from excessive request rates or enforcing a fair usage policy.
- [`read-replicas`](read-replicas/SKILL.md) — Use when considering read scaling or routing queries to database copies separate from the write primary.
- [`redis-eviction`](redis-eviction/SKILL.md) — Use when Redis memory limits, eviction policy, or disappearing keys affect cache correctness or capacity.
- [`replication-lag`](replication-lag/SKILL.md) — Use when replica-backed reads may be stale or when a user observes delayed visibility after a write.
- [`retry-mechanisms`](retry-mechanisms/SKILL.md) — Use when a temporary failure may recover and repeating the operation is safe within a defined deadline.
- [`reverse-proxies`](reverse-proxies/SKILL.md) — Use when routing client traffic through reverse proxies or API gateways for backend selection, TLS handling, filtering, or request controls.
- [`unique-constraints`](unique-constraints/SKILL.md) — Use when a value or combination of values must not be duplicated, especially under concurrent creation.
- [`vertical-scaling`](vertical-scaling/SKILL.md) — Use when one instance’s measured CPU, memory, or I/O limits suggest that a larger resource allocation may help.
- [`webhook-retries`](webhook-retries/SKILL.md) — Use when implementing or diagnosing repeated webhook delivery after timeouts, negative responses, or transient failures.
- [`webhook-verification`](webhook-verification/SKILL.md) — Use when accepting external webhook requests that can trigger state changes or privileged actions.
- [`zero-downtime-migrations`](zero-downtime-migrations/SKILL.md) — Use when schema changes must coexist with running application versions and service availability matters.

## Checklist coverage

- **Idempotency Keys** — [`idempotency`](idempotency/SKILL.md)
- **Rate Limiting** — [`rate-limiting`](rate-limiting/SKILL.md)
- **Reverse Proxies** — [`reverse-proxies`](reverse-proxies/SKILL.md)
- **Connection Pooling** — [`connection-pooling`](connection-pooling/SKILL.md)
- **N+1 Queries** — [`n-plus-one-queries`](n-plus-one-queries/SKILL.md)
- **Caching Strategies** — [`distributed-caching`](distributed-caching/SKILL.md), [`cache-invalidation`](cache-invalidation/SKILL.md), [`cache-stampedes`](cache-stampedes/SKILL.md)
- **Cache Invalidation** — [`cache-invalidation`](cache-invalidation/SKILL.md)
- **Load Balancing** — [`load-balancing`](load-balancing/SKILL.md)
- **API Gateways** — [`reverse-proxies`](reverse-proxies/SKILL.md), [`rate-limiting`](rate-limiting/SKILL.md)
- **Timeouts** — [`api-integrator`](api-integrator/SKILL.md), [`backend-engineering`](backend-engineering/SKILL.md)
- **Retries** — [`retry-mechanisms`](retry-mechanisms/SKILL.md), [`webhook-retries`](webhook-retries/SKILL.md)
- **Exponential Backoff** — [`exponential-backoff`](exponential-backoff/SKILL.md), [`jitter`](jitter/SKILL.md)
- **Circuit Breakers** — [`circuit-breakers`](circuit-breakers/SKILL.md)
- **Race Conditions** — [`race-conditions`](race-conditions/SKILL.md), [`optimistic-locking`](optimistic-locking/SKILL.md), [`pessimistic-locking`](pessimistic-locking/SKILL.md), [`isolation-levels`](isolation-levels/SKILL.md)
- **Deadlocks** — [`deadlocks`](deadlocks/SKILL.md)
- **Memory Leaks** — [`frontend-engineering`](frontend-engineering/SKILL.md), [`backend-engineering`](backend-engineering/SKILL.md)
- **Webhooks** — [`webhook-verification`](webhook-verification/SKILL.md), [`webhook-retries`](webhook-retries/SKILL.md)
- **CORS** — [`backend-engineering`](backend-engineering/SKILL.md), [`frontend-engineering`](frontend-engineering/SKILL.md)
- **Secrets Management** — [`security-and-secrets`](security-and-secrets/SKILL.md), [`api-integrator`](api-integrator/SKILL.md), [`devops-delivery`](devops-delivery/SKILL.md)

## Install and discovery

The canonical source is `.agents/skills/`; the generated `.claude/skills/` mirror is included for compatible tools. Use `python3 scripts/install_kit.py --target /path/to/app --dry-run` to preview copying the full library and project-doc starter files into an app. Run without `--dry-run` to copy only missing files. See [agent onboarding](../../docs/agent-onboarding.md) for per-tool setup, private-repository access, and Lovable's ZIP workflow. Discovery conventions can change; check the current official docs for the tool and explicitly open a `SKILL.md` when automatic discovery is uncertain.
