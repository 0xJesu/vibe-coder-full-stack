# ADR 0001: Start simple

- **Status:** Accepted as the course default
- **Date:** 2026-10-25
- **Decision owners:** Project maintainer / human reviewer (confirm for a real project)

## Context

This kit teaches software concepts in three one-hour sessions to beginners. It includes a tiny local task-list example, simulated/local exercises, and broad awareness of architectural topics. The sample has no demonstrated need for multiple deployable services, external infrastructure, or production scale. Premature complexity would make the work harder to learn, test, and operate without improving the stated user outcome.

## Decision

Begin with the smallest architecture that meets an agreed requirement. For the Tiny Tasks teaching capstone, use a local browser implementation; add only modest internal separation where it improves clarity. If a different product needs a server, start with one modular application and, only if required, one primary data store. Do not add a queue, distributed cache, replica, service split, or other distributed pattern without a concrete need and a documented review.

This decision does not require any particular language, framework, database, host, or deployment model. The one-hour course is for understanding concepts and completing a small sensible exercise, not implementing every topic introduced.

## Consequences

The design is easier to explain and the number of moving pieces, credentials, failure modes, and operational tasks stays small. Some future requirements may require changes, and the initial version may not meet production needs; that is acceptable when limitations are explicit. A later architecture change will need tests, migration/recovery thought where data is involved, and human review.

## Revisit when

Reopen this decision when a specific requirement or observed constraint cannot reasonably be met by the current design—for example, measured performance or availability targets are missed under representative testing, a durable background-work need is established, data/recovery requirements exceed the current store, or a genuinely independent security/ownership boundary is required. Compare the simplest viable alternatives, document evidence and operating cost, and obtain human approval before production-impacting changes.

## Not decided here

This ADR does not select a framework, provider, database, authentication scheme, hosting service, or production topology. Those choices require product-specific evidence and approval.