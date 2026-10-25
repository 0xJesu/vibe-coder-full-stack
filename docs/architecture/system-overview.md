# System overview

## Why this document exists

This is a teaching baseline, not a framework or hosting prescription. It explains the pieces of a small application and the path a user's action takes through them. The course covers architectural ideas broadly; the capstone should implement only what it needs.

## Start with the smallest useful shape

For the Tiny Tasks sample, a browser-only page with a small task-list module is enough. It can keep state in memory; browser-local persistence is an optional extension. There is no need to invent a server, database, login system, queue, or external integration just to demonstrate adding and completing a task.

For a product that genuinely needs a server, the default is a **modular monolith**: one deployable application, organized into clear internal modules, with one primary data store if persistence is needed. “Monolith” describes the deployment shape, not a requirement to put every concern in one tangled file. Keep UI/transport, validation, business rules, and storage responsibilities understandable and separated at a scale appropriate to the project.

## Context flow

The context view shows who uses the product and what sits outside its boundary. Optional integrations are absent from the sample unless a real requirement calls for them.

```mermaid
flowchart LR
  Person[One person] -->|uses| Product[Tiny Tasks]
  Product -->|optional local-only persistence| BrowserStore[(This browser's storage)]
  Product -. not part of course sample .-> External[External services]
```

## Container flow when a server is actually needed

A container here means a separately understandable runtime part, not necessarily a container image. Start with one application process and one primary store. The UI may be served by that application or delivered separately when there is a demonstrated reason; do not assume a particular framework or provider.

```mermaid
flowchart LR
  User[Person] --> Browser[Browser UI]
  Browser -->|request with validated input| App[One application: routes, validation, business rules]
  App -->|read or write| Store[(One primary data store)]
  App -. only if a real need is shown .-> External[External service]
  App -. only for useful deferred work .-> Queue[Optional queue]
  Queue -.-> Worker[Optional worker]
  Worker --> External
```

For Tiny Tasks in its course form, omit the server, store, queue, worker, and external service unless the selected exercise explicitly needs them. The diagram is an architectural vocabulary aid, not a build checklist.

## Simple module boundaries

A small app can use four conceptual responsibilities without creating four deployed services:

| Responsibility | Plain-language job | Example for Tiny Tasks |
|---|---|---|
| Interface | Shows state and collects the user's action | Task form and task list |
| Application logic | Applies the agreed behavior | Add, complete, and remove a task |
| Validation | Rejects data that is missing or outside agreed limits | Trim and validate a title at the boundary |
| Storage adapter | Loads and saves state when persistence is needed | Browser-local storage, or one server-side store in a different product |

These are ideas, not mandatory folders or classes. Use names and separations that make the code easier to understand and test.

## Data and trust boundaries

Treat text from a user, browser storage, or an external system as untrusted input. Validate it where it enters the application. Keep secrets out of browser code: anything shipped to a browser can be inspected by its user. The Tiny Tasks sample has no credentials and should make no network calls. If a future feature needs an external system, document what data crosses the boundary, which permissions are needed, and how failure is handled before connecting it.

## When to consider more complexity

Do not add distributed patterns because they are fashionable or appear in a glossary. First identify a concrete problem and gather evidence. Consider an added component only when a measured constraint or required capability cannot be met well by the simpler shape, and record alternatives, operational cost, failure modes, and a way to reverse the choice.

Examples of useful evidence include sustained response-time or availability misses under representative, permitted test conditions; a workload that blocks interactive requests and has a clear need for durable deferred processing; a storage limit or recovery requirement that one store cannot meet; or a security boundary that requires independent ownership and access controls. A growing codebase alone may justify clearer modules, not separate services.

Queues, caches, replicas, sharding, CQRS, event sourcing, distributed transactions, and microservices add failure cases and operational work. Before adopting any of them, ask: what specific requirement is unmet, what measurement shows it, what is the simplest alternative, who will operate it, how will failures be detected, and how can the change be rolled back? For a one-hour course, the right answer is usually to explain the trade-off and defer implementation.

## Related decisions

See [ADR 0001: Start simple](decisions/0001-start-simple.md), the [sample PRD](../PRD.md), and the [testing strategy](../testing/strategy.md).