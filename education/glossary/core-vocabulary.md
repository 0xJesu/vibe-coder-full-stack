# Core Software-Delivery Vocabulary

Plain-language terms for understanding how software is planned, built, tested, and operated.

## Planning and requirements

**Software Development Life Cycle (SDLC)** — The usual stages of making and supporting software, from planning through release and maintenance. *Like building a house: plan, build, inspect, and maintain.* The stages can overlap; they are not always a strict sequence.

**Product requirement** — A description of what a product should do or what outcome it should achieve. *Example: customers can reset a forgotten password.*

**User story** — A short requirement written from a user's point of view, often “As a [user], I want [goal], so that [benefit].” *Example: As a shopper, I want to save an address so checkout is faster.* A story is a useful prompt for discussion, not a complete design by itself.

**Acceptance criteria** — Specific checks that show whether a requirement is satisfied. *Example: a reset link expires after 30 minutes.* Keep them observable and testable.

**Scope** — What work is included in a project or change, and what is not. *Like drawing the fence around a garden project.* Unclear scope often leads to surprise work.

**Non-functional requirement** — A quality or constraint on how a system works, rather than a feature it provides. *Example: pages should load within two seconds for most users.*

**Assumption** — Something treated as true for planning, though it has not yet been confirmed. *Example: users have an internet connection.* Record important assumptions and check them.

**Risk** — Something uncertain that could cause harm, delay, or extra work. *Example: a payment provider may be unavailable during launch.* A risk is a possibility, not a certainty.

## Design and system structure

**System architecture** — The high-level plan for a system's parts and how they communicate. *Like a map showing rooms, pipes, and wires in a building.* Architecture is a guide, not a guarantee that the design is good.

**Component** — A distinct part of a system that does a particular job. *Example: a shopping cart component tracks selected items.*

**Client/server** — A pattern where a client asks for something and a server handles the request or provides data. *A phone app asks a restaurant server for the menu.* A server can be software, not a physical machine you see.

**Database** — Organized storage that software can read and update. *Like a carefully indexed filing cabinet.* Backups and access controls matter.

**Modular monolith** — One deployable application organized into well-separated modules. *Like one apartment building with distinct, well-marked units.* It can be simpler to operate than distributed services; modules still need clear boundaries.

**Microservice** — A small independently deployable service responsible for a focused capability and communicating with other services. *Like separate shops coordinating in a market.* This adds network, deployment, and monitoring complexity.

**Distributed systems patterns are optional.** A modular monolith is often a sensible starting point; microservices are not automatically better or required.

## Web and data basics

**API (Application Programming Interface)** — A defined way for software to request or offer information and actions. *Like a menu that lists what a service can provide.*

**Endpoint** — A specific address and operation in an API. *Example: `GET /products` asks for a product list.* An endpoint is more than just a website page.

**Request/response** — The message a client sends (request) and the reply it receives (response). *Like asking a librarian for a book and getting an answer.* A response can report an error as well as success.

**JSON** — A text format for structured data, using named fields and values. *Example: `{"name":"Mina","active":true}`.* JSON is a data format, not a programming language.

**REST** — A common style for web APIs that uses resources, standard HTTP methods, and consistent behavior. *For example, `GET /products/7` reads product 7.* Not every HTTP API follows REST, and REST does not mean “any API using HTTP.”

**Integration** — Connecting two systems so they exchange data or coordinate work. *Example: a store sends orders to a shipping service.* Integrations can fail when either system changes or is unavailable.

**Webhook** — An automated HTTP message one system sends to another when an event happens. *Example: a payment service notifies a store that a charge succeeded.* Verify who sent it and handle repeated deliveries safely.

## Identity and access

**Authentication** — Checking who or what is making a request. *Like showing an ID card at a building entrance.* Authentication does not decide what the identity is allowed to do.

**Authorization** — Deciding what an authenticated person or system may do. *The receptionist checks which rooms your badge can open.*

**Permission / least privilege** — A permission grants a particular access; least privilege means granting only the access needed for the job. *A guest key opens the lobby, not every room.* Review access when roles change.

## User experience and interface

**UI (User Interface)** — The visible and interactive parts people use, such as screens, buttons, and menus. *The controls on a car dashboard.*

**UX (User Experience)** — The overall experience of using a product, including how easy, clear, and satisfying it is. *Not just the dashboard, but how easy the whole trip feels.* A polished UI alone does not guarantee good UX.

**Wireframe** — A simple sketch of a screen's layout and content. *Like a floor plan before choosing paint and furniture.* It usually focuses on structure, not final visual styling.

**Responsive design** — Designing a page to adapt to different screen sizes and input methods. *Like a map that remains readable when folded to different sizes.* Check real devices and zoom, not just one desktop view.

**Accessibility** — Designing and building so people with different abilities can use the product. *For example, a form that works with a keyboard and screen reader.* Accessibility is an ongoing practice, not a single checkbox.

**Empty state** — What the interface shows when there is no content yet. *Example: “No saved addresses—add one.”*

**Loading state** — What the interface shows while work is in progress. *Example: a spinner with “Loading your orders.”* Avoid leaving people unsure whether anything is happening.

**Error state** — What the interface shows when an action or request fails. *Example: “We couldn't save that. Try again.”* Explain what happened and, when possible, how to recover.

**Success state** — What the interface shows after an action completes successfully. *Example: “Address saved.”* Make important outcomes clear without implying more than actually happened.

## Version control and collaboration

**Git** — A version-control tool that records changes to files over time. *Like checkpoints you can compare or return to.* Git records history; it does not automatically back up your work to the internet.

**Repository (repo)** — A project's files and their Git history. *Like a shared project folder with a change log.*

**Branch** — A separate line of work in a repository. *Like drafting a change on a copy before adding it to the main document.* Branches can drift if they stay separate for too long.

**Commit** — A recorded set of changes with a message describing them. *Like saving a labeled checkpoint.* A commit is not necessarily published or deployed.

**Pull request (PR)** — A proposal to merge changes from one branch into another, usually with discussion and checks. *Like asking teammates to review a draft before it joins the handbook.* Opening a PR does not itself mean the change is approved.

**Code review** — Examining proposed code changes to find problems, improve clarity, and share understanding. *Like proofreading a teammate's draft.* Review helps, but cannot guarantee the code is bug-free.

## AI-assisted development and MCP

**Skill file** — A text file of instructions that helps an AI agent perform a type of task consistently. *Like a checklist or recipe the agent reads.* A skill is instructions, not an executable script; it does not run code merely by existing.

**Agent Skills specification** — A documented convention for packaging and describing skills so compatible AI agents can discover and use them. *Like a shared format for recipe cards.* It describes instructions and supporting materials; it is not itself an agent or a program that executes the skill.

**AI coding agent** — An AI system that can interpret a coding task and, when given tools, inspect or change project files and run commands. *Like a coding helper who can use a computer under granted access.* Review its changes and limit its permissions; it can make mistakes.

**MCP (Model Context Protocol)** — A standard way for AI applications to connect with external tools and context providers. *Like a common plug shape for connecting an assistant to services.* A connection does not mean every tool is safe or authorized for every action.

**MCP host** — The AI application that coordinates an MCP connection. *Like the control desk managing connected devices.*

**MCP client** — The part of the host that connects to an MCP server and exchanges protocol messages. *Like an adapter that speaks the shared plug standard.*

**MCP server** — A program that offers capabilities or context to an MCP client. *Like a service desk offering a defined set of services.* An MCP server may run locally or remotely; it is not necessarily a public web server.

**MCP tool** — An action an MCP server makes available for a client to call. *Example: search a project issue tracker.* Calling tools can have real effects, so permissions and confirmation matter.

**MCP resource** — Context or data an MCP server exposes for a client to read. *Example: a project document.* Access may still be sensitive.

**MCP prompt** — A reusable prompt template an MCP server offers to a client. *Like a fill-in form for a common request.* A prompt guides a request; it is not a tool action by itself.

## Testing and delivery

**Unit test** — A test of a small piece of code in isolation. *Like checking one light switch before inspecting the whole house.*

**Integration test** — A test that checks whether multiple parts work together. *Like checking that the switch, wiring, and light cooperate.*

**End-to-end test** — A test that follows a user-like flow through the system. *Like placing a test order from sign-in through confirmation.* These tests can be slower and more fragile than smaller tests.

**Adversarial testing** — Deliberately trying unusual, invalid, or hostile inputs and actions to uncover weaknesses. *Like checking whether a door can be opened with the wrong key or forced.* Test safely and only on systems you are authorized to test.

**Tests do not prove the absence of bugs.** They provide evidence that the tested cases behaved as expected; untested cases can still fail.

**CI/CD (Continuous Integration / Continuous Delivery or Deployment)** — Automated practices for checking changes and preparing or releasing software frequently. *Like an assembly line that runs inspections whenever a new part arrives.* “Delivery” may prepare a release for approval; “deployment” may release it automatically.

**Environment variable** — A named value supplied to a running program by its environment. *Like a setting card the program reads at startup.* Do not put sensitive secrets in places where they may be logged or exposed.

**Secret manager** — A service for storing and controlling access to sensitive values such as passwords and API keys. *Like a locked key cabinet with an access log.* Avoid hard-coding secrets in source code.

**Deployment** — Making a software version available in an environment, such as testing or production. *Like opening a newly prepared shop to customers.* A deployment can introduce problems; monitor it and have a recovery plan.

**Observability** — The ability to understand a system's internal condition from the information it produces. *Like being able to diagnose a car using its dashboard and service records.*

**Logs** — Time-stamped records of events or messages from a system. *Like a diary of what the application did.* Avoid recording passwords, tokens, or unnecessary personal data.

**Metrics** — Numeric measurements tracked over time. *Examples: request rate, error percentage, and response time.* A metric shows a trend, not always its cause.

**Traces** — Records that follow one request as it passes through multiple system parts. *Like tracking one parcel through several depots.* Traces can help locate delays across services.

**Health check** — A simple signal or test that reports whether a service is running or ready to handle work. *Like checking whether a shop is open and staffed.* A passing check does not prove every feature works.

**Rollback** — Returning to a previous version or configuration after a release causes trouble. *Like switching back to the last working draft.* Some data changes cannot be safely undone, so plan for them separately.

## Project knowledge and decisions

**Project memory** — Notes that preserve useful project context, decisions, conventions, or current status for future work. *Like a handover notebook for the next teammate or agent.* Keep it current, factual, and free of secrets.

**ADR (Architecture Decision Record)** — A short record of an important technical decision, why it was made, and its consequences. *Like writing down why a team chose one road over another.* An ADR captures context; it does not mean the decision can never change.
