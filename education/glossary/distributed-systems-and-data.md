# Distributed Systems and Data: A Beginner-First Glossary

This glossary builds intuition for common database, caching, reliability, and distributed-systems concepts. It is awareness-level guidance, not a recommendation to add every pattern or tool to every project. Production choices depend on workload, failure modes, data guarantees, operational capacity, and design review.

> **Note:** This glossary teaches intuition, not a substitute for design review.

## Concurrency and database fundamentals

### 1. Race Conditions
- **Meaning:** A race condition happens when a result depends on the unpredictable order in which overlapping operations run.
- **Why it matters:** Concurrent requests can overwrite or act on stale data, producing incorrect outcomes.
- **Example:** Two shoppers see one item in stock and both attempt to buy it before either update is saved.
- **Caution:** Timing-based tests may miss races; use appropriate atomic operations, constraints, or coordination rather than assuming requests arrive one at a time.

### 2. Deadlocks
- **Meaning:** A deadlock occurs when two or more operations each hold a resource the others need, so none can proceed.
- **Why it matters:** Database work may stall or fail until the system detects and breaks the deadlock.
- **Example:** Transaction A locks account 1 then requests account 2, while transaction B locks account 2 then requests account 1.
- **Caution:** Databases commonly detect deadlocks and abort a transaction, but applications still need safe handling; consistent lock ordering can reduce risk.

### 3. Database Transactions
- **Meaning:** A transaction groups database operations so they are treated as one logical unit.
- **Why it matters:** It helps prevent partially applied changes when a multi-step operation fails.
- **Example:** A bank transfer deducts money from one account and adds it to another within one transaction.
- **Caution:** Transactions do not automatically cover external services such as email or payment providers, and long transactions can hold resources.

### 4. ACID Properties
- **Meaning:** ACID describes transaction qualities: atomicity (all or none), consistency (rules remain satisfied), isolation (concurrent work is controlled), and durability (committed changes persist).
- **Why it matters:** It gives a useful framework for reasoning about what a database transaction guarantees.
- **Example:** An order transaction can save the order and its line items together, preserving required constraints.
- **Caution:** The exact guarantees depend on the database and configuration; ACID is not a promise that every system-wide workflow is atomic.

### 5. Isolation Levels
- **Meaning:** An isolation level sets how much one transaction is shielded from changes made by other concurrent transactions.
- **Why it matters:** It balances correctness guarantees against concurrency and performance needs.
- **Example:** A report may tolerate seeing a recent committed value, while a balance update may require stronger coordination.
- **Caution:** Names and behavior can vary by database; choose based on the anomalies the application can tolerate, not just the label.

### 6. Optimistic Locking
- **Meaning:** Optimistic locking lets work proceed without an upfront lock, then checks at save time that the data has not changed unexpectedly.
- **Why it matters:** It can avoid blocking when conflicting edits are relatively uncommon.
- **Example:** An update includes the record's version number and succeeds only if that version is still current.
- **Caution:** Conflicts still need a retry or user-visible resolution; repeated contention can make this approach a poor fit.

### 7. Pessimistic Locking
- **Meaning:** Pessimistic locking reserves or locks data before changing it to prevent conflicting operations from proceeding at the same time.
- **Why it matters:** It can protect critical updates when simultaneous conflicts are likely or costly.
- **Example:** A transaction locks an inventory row while allocating the last unit.
- **Caution:** Locks can reduce throughput or contribute to deadlocks; keep the locked work brief and understand database-specific behavior.

### 8. Connection Pooling
- **Meaning:** Connection pooling reuses a managed set of database connections instead of opening a new connection for every operation.
- **Why it matters:** Establishing connections has cost, and databases have finite connection capacity.
- **Example:** A web service borrows a connection from a pool for a query and returns it afterward.
- **Caution:** A pool that is too large can overwhelm the database; one that is too small can make requests wait. Pool sizing is a deployment decision.

### 9. N+1 Queries
- **Meaning:** The N+1 query problem occurs when code fetches a list with one query and then issues an additional query for each item.
- **Why it matters:** Query count and latency can grow with the number of returned records.
- **Example:** One query loads 50 posts, followed by 50 separate queries to fetch each author's name.
- **Caution:** Eager loading or batching can help, but fetching every related field at once may waste work; measure the actual workload.

### 10. Database Indexes
- **Meaning:** An index is an auxiliary data structure that helps a database locate rows without scanning the whole table in some queries.
- **Why it matters:** It can speed up suitable lookups, joins, or ordering operations.
- **Example:** An index on a user's email can help find the account matching a login address.
- **Caution:** Indexes consume storage and can slow writes because they must be maintained; an index is useful only when it matches real query patterns.

### 11. Query Optimization
- **Meaning:** Query optimization is the process of making database queries do less unnecessary work or use a more suitable execution strategy.
- **Why it matters:** Efficient queries can reduce response time and database resource use.
- **Example:** Selecting only needed columns and filtering in the database can avoid loading an entire table into application memory.
- **Caution:** Do not guess from query appearance alone; inspect representative workloads and confirm that a change improves the relevant measure.

### 12. EXPLAIN ANALYZE
- **Meaning:** `EXPLAIN ANALYZE` is a database command that runs a query and reports its execution plan along with observed execution details.
- **Why it matters:** It can reveal where a query spends effort and whether the plan differs from expectations.
- **Example:** A developer checks whether a filtered lookup uses an index or scans many rows.
- **Caution:** It actually executes the query in many databases, so use care with expensive queries and statements that change data; output and behavior vary by database.

### 13. Foreign Key Constraints
- **Meaning:** A foreign key constraint enforces a relationship by requiring a referenced value to exist in another table (or an allowed null value).
- **Why it matters:** It helps prevent dangling references and inconsistent relational data.
- **Example:** Each order's `customer_id` must refer to an existing customer.
- **Caution:** Deletion and update rules need deliberate choices; constraints can affect bulk operations and migrations.

### 14. Unique Constraints
- **Meaning:** A unique constraint prevents two rows from having the same value or combination of values in specified columns.
- **Why it matters:** It enforces important identity rules even when multiple application requests race.
- **Example:** A database constraint ensures that no two accounts share the same normalized username.
- **Caution:** Define how nulls, case, whitespace, and normalization should behave for the chosen database; application-only checks can be bypassed by concurrent writes.

## Schema evolution and data distribution

### 15. Database Migrations
- **Meaning:** A database migration is a tracked change to a database schema or sometimes its data.
- **Why it matters:** Migrations let teams apply and review database changes consistently across environments.
- **Example:** A migration adds a nullable `preferred_name` column to the users table.
- **Caution:** A migration that works on a small development database may be slow or disruptive on production-sized data; plan and test operational effects.

### 16. Zero-Downtime Migrations
- **Meaning:** A zero-downtime migration changes a database while aiming to keep the application available throughout the transition.
- **Why it matters:** It can avoid planned outages for systems that need continuous service.
- **Example:** Add a new column, deploy code that can read old and new fields, backfill data, then remove the old field in a later release.
- **Caution:** It usually requires staged, backward-compatible releases and careful sequencing; “zero downtime” is an objective, not an automatic guarantee.

### 17. Read Replicas
- **Meaning:** A read replica is a database copy used to serve read queries while another database handles writes.
- **Why it matters:** Replicas can provide additional read capacity or separate some read workloads from writes.
- **Example:** A dashboard sends report queries to a replica while account updates go to the primary database.
- **Caution:** A replica may not yet contain the latest write; do not route freshness-sensitive reads there without accounting for that possibility.

### 18. Replication Lag
- **Meaning:** Replication lag is the delay between a change being committed on a source database and becoming visible on a replica.
- **Why it matters:** A user can make a change and then read an older version from a lagging replica.
- **Example:** Immediately after changing a profile photo, a page served from a replica briefly displays the previous photo.
- **Caution:** Lag varies with system conditions; define how the application handles read-after-write expectations rather than assuming replicas are current.

### 19. Database Sharding
- **Meaning:** Database sharding splits data across multiple database instances, commonly by assigning each record to a shard using a key.
- **Why it matters:** It can spread data and workload when one database no longer fits the needs of the system.
- **Example:** A service assigns each customer to a shard based on a customer identifier.
- **Caution:** Sharding adds routing, operational, and cross-shard query complexity; it is a major design choice, not a routine first scaling step.

### 20. Partitioning
- **Meaning:** Partitioning divides a table or dataset into smaller logical pieces according to a rule, sometimes within one database system.
- **Why it matters:** It can help manage large datasets and make some queries or maintenance tasks more targeted.
- **Example:** A database partitions event records by month so queries for one month can focus on that partition.
- **Caution:** Partitioning does not automatically speed every query; partition keys and database implementation must fit the access patterns.

## Caching

### 21. Cache Invalidation
- **Meaning:** Cache invalidation is the process of expiring, removing, or refreshing cached data when its source changes.
- **Why it matters:** Without it, users may see stale information even after the database has been updated.
- **Example:** After a product's price changes, the application removes or refreshes its cached product page.
- **Caution:** Keeping multiple cache entries in sync can be hard; simple expiration may be sufficient when a brief stale window is acceptable.

### 22. Redis Eviction
- **Meaning:** Redis eviction is Redis removing keys according to its configured policy when memory limits are reached.
- **Why it matters:** An eviction policy affects which cached values may disappear and how the system behaves under memory pressure.
- **Example:** With an appropriate least-recently-used-style policy, Redis may remove an older cache entry to make room for new data.
- **Caution:** Eviction behavior depends on configuration and key types; do not assume Redis will retain every key or treat an evictable cache as durable storage.

### 23. Cache Stampedes
- **Meaning:** A cache stampede happens when many requests try to rebuild the same expired or missing cached value at once.
- **Why it matters:** The burst can overload the underlying database or service just when it is already under pressure.
- **Example:** A popular homepage cache expires and hundreds of requests all run the same expensive query.
- **Caution:** Request coalescing, staggered expiration, or stale-while-refresh approaches may help, but each adds behavior to test; use only when the workload warrants it.

### 24. Distributed Caching
- **Meaning:** Distributed caching stores reusable data in a cache service shared by multiple application instances.
- **Why it matters:** It can provide a common cache across servers that do not share local memory.
- **Example:** Several web servers read a shared cached copy of a public configuration object.
- **Caution:** Network failures, stale values, key design, and cache availability become system concerns; a cache is not automatically the source of truth.

## Resilience and traffic management

### 25. Idempotency
- **Meaning:** An operation is idempotent when repeating it with the same intended input has the same effect as doing it once.
- **Why it matters:** It makes retries safer when a caller cannot tell whether the first attempt succeeded.
- **Example:** A payment endpoint uses an idempotency key so a repeated request does not create a second charge.
- **Caution:** The key's scope, retention, and behavior for changed request bodies must be defined; idempotency does not mean every side effect is automatically deduplicated.

### 26. Retry Mechanisms
- **Meaning:** A retry mechanism attempts an operation again after a failure that may be temporary.
- **Why it matters:** Short network interruptions or temporary service failures need not immediately become user-visible failures.
- **Example:** A worker retries a request after a temporary connection timeout.
- **Caution:** Retrying permanent errors or non-idempotent actions can make things worse; cap attempts and classify errors.

### 27. Exponential Backoff
- **Meaning:** Exponential backoff increases the wait between successive retry attempts, often by multiplying the delay each time.
- **Why it matters:** It can reduce repeated pressure on a service that is temporarily unavailable.
- **Example:** A client waits about 1 second, then 2, then 4 before later attempts, subject to a configured maximum.
- **Caution:** Choose sensible caps and deadlines; a retry schedule should not outlive the request's usefulness or user-facing time budget.

### 28. Jitter
- **Meaning:** Jitter adds randomness to retry delays so many clients do not retry at exactly the same moment.
- **Why it matters:** It can spread retry traffic and reduce synchronized bursts.
- **Example:** Instead of every worker waiting exactly two seconds, each waits a randomly varied interval near that delay.
- **Caution:** Randomized delays complicate exact timing; combine with clear retry limits and observability.

### 29. Circuit Breakers
- **Meaning:** A circuit breaker temporarily stops calls to a failing dependency, then allows limited checks to see whether it has recovered.
- **Why it matters:** It can prevent a failing service from consuming resources through repeated calls and cascading failures.
- **Example:** An application briefly returns a fallback response instead of repeatedly waiting on an unavailable recommendation service.
- **Caution:** Thresholds, open duration, and fallback behavior need tuning; a breaker can hide failures if it is not monitored.

### 30. Rate Limiting
- **Meaning:** Rate limiting restricts how many requests a client or group can make within a chosen period or capacity rule.
- **Why it matters:** It can help protect services from overload, accidental request loops, or unfair resource use.
- **Example:** An API allows a client a defined number of requests per minute and returns a limit response when exceeded.
- **Caution:** Limits should account for legitimate usage patterns and shared identities; distributed enforcement and burst handling require deliberate design.

### 31. Load Balancing
- **Meaning:** Load balancing distributes incoming work among multiple servers or service instances.
- **Why it matters:** It can spread demand and direct traffic away from unavailable instances, depending on configuration.
- **Example:** A load balancer sends web requests across three application servers.
- **Caution:** It does not make a service resilient by itself; health detection, state handling, capacity, and failure modes still matter.

### 32. Horizontal Scaling
- **Meaning:** Horizontal scaling adds more machines or service instances to handle work in parallel.
- **Why it matters:** It can increase capacity when an application can divide work among instances.
- **Example:** A web service adds more application containers behind a load balancer during a period of higher demand.
- **Caution:** Shared state, database capacity, coordination, and operational cost can become bottlenecks; scaling out is not always linear.

### 33. Vertical Scaling
- **Meaning:** Vertical scaling gives one machine or instance more resources, such as memory or CPU.
- **Why it matters:** It can be a straightforward way to handle more work without introducing multiple application instances.
- **Example:** A database server is moved to a machine with more memory for its working data.
- **Caution:** There are practical limits and possible cost or availability trade-offs; it does not eliminate a single-instance failure point.

### 34. Reverse Proxies
- **Meaning:** A reverse proxy receives client requests and forwards them to one or more backend services.
- **Why it matters:** It can centralize routing and may handle concerns such as TLS termination, request filtering, or load distribution.
- **Example:** A proxy routes `/api` requests to an application service and `/images` requests to a static asset service.
- **Caution:** It becomes part of the request path and must be configured and monitored; proxy settings can affect security and client IP information.

## Asynchronous work and webhooks

### 35. Message Queues
- **Meaning:** A message queue holds messages so producers and consumers can exchange work asynchronously.
- **Why it matters:** It can separate a request that creates work from the process that performs it.
- **Example:** A web request queues an image-resizing task for a worker to handle later.
- **Caution:** Queues add delivery, ordering, duplication, and operations concerns; do not use one unless asynchronous buffering or decoupling is useful.

### 36. Dead Letter Queues
- **Meaning:** A dead letter queue stores messages that could not be processed successfully after configured handling attempts.
- **Why it matters:** It preserves failed work for inspection or controlled recovery instead of retrying it forever.
- **Example:** A malformed invoice message is moved aside after repeated processing failures.
- **Caution:** Messages in the queue still need monitoring and a recovery or deletion policy; a dead letter queue is not a fix by itself.

### 37. Background Workers
- **Meaning:** Background workers are processes that perform queued or deferred tasks outside the immediate user request.
- **Why it matters:** They let slow or retryable work happen without keeping a user request open for the full duration.
- **Example:** A worker sends a receipt email after an order is saved.
- **Caution:** Workers can stop or process a task more than once; design task handling, monitoring, and failure recovery accordingly.

### 38. Job Scheduling
- **Meaning:** Job scheduling runs a task at a planned time or on a recurring schedule.
- **Why it matters:** It automates routine work that does not need to happen in response to each user request.
- **Example:** A nightly job archives records older than a retention threshold.
- **Caution:** Define behavior for missed, overlapping, or delayed runs and use safeguards against duplicate effects; scheduling infrastructure is not needed for every task.

### 39. Event-Driven Architecture
- **Meaning:** Event-driven architecture organizes parts of a system around producing and responding to events that describe something that happened.
- **Why it matters:** It can let components react to changes without requiring every component to call every other component directly.
- **Example:** An `OrderPlaced` event triggers separate inventory and notification handlers.
- **Caution:** It can make flow, ordering, retries, and debugging less direct; use it when decoupling or asynchronous reactions justify the extra complexity.

### 40. Webhook Verification
- **Meaning:** Webhook verification checks that an incoming webhook really came from the expected sender and has not been altered in transit, often using a signature.
- **Why it matters:** Without verification, an attacker may be able to forge requests that trigger application actions.
- **Example:** A service validates a provider's HMAC signature against the raw request body before accepting a payment notification.
- **Caution:** Follow the provider's exact signing and timestamp rules, protect secrets, and compare signatures safely; checking only an untrusted field is not verification.

### 41. Webhook Retries
- **Meaning:** Webhook retries are repeated delivery attempts when the sender does not receive an accepted response or encounters a delivery failure.
- **Why it matters:** They help events reach a receiver despite temporary outages or network problems.
- **Example:** A payment provider resends a notification after the receiver times out.
- **Caution:** The same event may arrive more than once or out of order; verify each request and make handling duplicate-safe.

## Consistency and system design patterns

### 42. Eventual Consistency
- **Meaning:** Eventual consistency means replicas or derived views may temporarily disagree but are expected to converge if updates stop and processing succeeds.
- **Why it matters:** It explains why some distributed systems show a short delay before every part reflects a change.
- **Example:** A newly published item appears in the main catalog immediately but takes a little time to appear in search results.
- **Caution:** It is not an excuse for undefined behavior; specify which reads may be stale and for how long when those details matter.

### 43. Distributed Transactions
- **Meaning:** A distributed transaction coordinates a single logical operation that changes data across multiple independent services or databases.
- **Why it matters:** It highlights the challenge of keeping separate systems consistent when an operation spans them.
- **Example:** Booking a trip may need to coordinate a room reservation and a payment service.
- **Caution:** Coordination can increase latency and failure complexity; many systems instead use explicit workflows and compensating actions, depending on their guarantees.

### 44. Outbox Pattern
- **Meaning:** The outbox pattern saves an event in the same database transaction as a business change, then publishes it asynchronously from an outbox table or log.
- **Why it matters:** It reduces the chance that a database change succeeds but the corresponding event is lost between separate operations.
- **Example:** Saving an order and an `OrderPlaced` outbox record together lets a publisher send the event later.
- **Caution:** Publishing can happen more than once, so consumers usually need duplicate-safe handling; the publisher and cleanup process need monitoring.

### 45. CQRS
- **Meaning:** CQRS (Command Query Responsibility Segregation) separates the model or path used to change data from the model or path used to read it.
- **Why it matters:** It can let read and write needs be shaped differently when they genuinely differ.
- **Example:** Commands update order records while a separate read model supports a fast order-history screen.
- **Caution:** Separate models can introduce synchronization delays and more code to operate; a conventional shared model is often simpler and sufficient.

### 46. Event Sourcing
- **Meaning:** Event sourcing stores a sequence of events describing changes as the primary record, and derives current state by replaying or folding those events.
- **Why it matters:** It can preserve a history of changes and support reconstructing state at different points, when designed for that need.
- **Example:** An account balance is derived from recorded deposit and withdrawal events.
- **Caution:** Event schemas, corrections, replay, privacy, and storage retention require careful design; it is not simply “adding an audit log.”

## Capacity, lifecycle, and observability

### 47. Backpressure
- **Meaning:** Backpressure is a way for a busy consumer or service to signal that producers should slow down or limit incoming work.
- **Why it matters:** It can prevent overload from turning into growing queues, timeouts, or resource exhaustion.
- **Example:** A worker pool temporarily reduces message intake when its processing queue is near capacity.
- **Caution:** Decide whether excess work should wait, be rejected, or be shed; silently accumulating unlimited work only moves the overload problem.

### 48. Graceful Shutdown
- **Meaning:** Graceful shutdown lets a service stop accepting new work and finish or safely release work already in progress before exiting.
- **Why it matters:** It reduces interrupted requests and abandoned tasks during deployments or restarts.
- **Example:** A worker stops taking new jobs, finishes its current job, then closes its database connection.
- **Caution:** Shutdown deadlines and forced termination still exist; tasks need safe interruption or retry behavior if they cannot finish in time.

### 49. Health Checks
- **Meaning:** Health checks are signals used to assess whether a service or one of its components is functioning or ready for work.
- **Why it matters:** Orchestrators and operators can use them to detect problems and decide whether to route traffic or restart a process.
- **Example:** A readiness check reports that the service has loaded configuration and can accept requests.
- **Caution:** A check that tests too many dependencies can create cascading removals during a partial outage; distinguish “process is alive” from “ready to serve.”

### 50. Distributed Tracing
- **Meaning:** Distributed tracing links timing and activity records for one request as it passes through multiple services.
- **Why it matters:** It helps locate where time is spent or where a request failed across service boundaries.
- **Example:** A trace shows that a checkout request spent most of its time waiting for an inventory service.
- **Caution:** Traces can expose sensitive metadata and add collection or storage cost; control what is recorded and how long it is retained.
