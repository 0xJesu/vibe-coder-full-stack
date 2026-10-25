# Sample PRD: Tiny Tasks

> **Teaching sample, not a promise to build a production product.** This small product brief demonstrates how to turn a user need into observable requirements. In a one-hour class, discuss the ideas broadly and implement only the smallest useful slice. Unknown behavior should be asked about, not guessed.

## 1. Product at a glance

**Product:** Tiny Tasks, a one-person task list that runs locally in a web browser.

**User outcome:** A person can quickly capture a short task, see what remains, mark work complete, and remove a task they no longer need.

**Problem:** A beginner needs a small, understandable example for practicing requirements, UI states, validation, and tests without signing up for a service or connecting real accounts.

**Primary user:** One person using their own browser. There are no accounts, shared lists, or other users in this sample.

## 2. Scope

### Included in the sample

- Show a list of tasks and a clear empty state when none exist.
- Add a task with a non-empty title, trimming leading/trailing whitespace.
- Mark a task complete or active and communicate the changed state.
- Remove a task after an explicit user action.
- Keep the sample's data in the current browser only, if persistence is implemented. The simple in-memory version is acceptable for a first class exercise; browser storage is an optional small extension, not a prerequisite.
- Provide keyboard-usable controls, responsive layout, and useful loading/error/success feedback appropriate to the implementation.

### Explicitly excluded

- Accounts, sign-in, permissions, collaboration, sharing, or synchronization across devices.
- A backend, database service, public API, payment, analytics, or external integration for the course capstone.
- Notifications, due dates, labels, search, attachments, recurring tasks, imports/exports, and complex task workflows.
- Production deployment, public hosting, real customer data, live credentials, or production load testing.
- A claim of production readiness, legal compliance, or complete security assurance.

## 3. User journey

1. The user opens Tiny Tasks.
2. If no tasks exist, the page explains that the list is empty and offers a clear way to add one.
3. The user types a title and submits it.
4. The title appears in the list as an active task and the input is ready for the next task.
5. The user can mark the task complete, undo that state, or remove the task.
6. If the last task is removed, the empty state appears again.

## 4. Acceptance criteria

Acceptance criteria describe behavior that can be observed or tested. They do not prescribe a particular framework or provider.

- [ ] On first open with no saved tasks, the user sees a helpful empty-state message and an add-task control.
- [ ] Submitting a title containing visible non-whitespace characters adds exactly one task with surrounding whitespace removed.
- [ ] Submitting an empty or whitespace-only title does not add a task; an understandable validation message is shown and the user can correct the input.
- [ ] A newly added task is shown as active. Marking it complete changes the visible status; activating it again restores the active status.
- [ ] Removing a task removes only the selected task. Removing the last task returns the interface to its empty state.
- [ ] The main flow can be completed using a keyboard, with visible focus and understandable control names.
- [ ] At narrow phone-sized viewports, task titles and controls remain readable and usable without page-level horizontal scrolling.
- [ ] If persistence is implemented, a saved task remains after a normal page refresh in the same browser; a storage failure must not be presented as a successful save. If the in-memory version is chosen, the interface and documentation must not imply refresh persistence.
- [ ] A pending operation, if any, shows that work is in progress; failures explain a safe next step without exposing technical details.

## 5. Quality goals

- Keep the first implementation understandable enough to explain in a short lesson.
- Prefer straightforward behavior and a small amount of code over speculative features.
- Use plain language and predictable controls. Do not rely on color alone to show completion or errors.
- Store no sensitive information. Do not add tracking or network calls to the course sample.
- Keep the implementation and tests local and disposable.

## 6. Assumptions and questions

**Working assumptions for the sample:** One person, one browser, short plain-text task titles, and no need to recover data if browser-local data is cleared. A simple design is acceptable. The implementation may omit persistence if the lesson's time box makes that the sensible choice.

**Ask a human before changing these assumptions:** Should tasks survive refresh? Is there a title-length limit? Should deletion be undoable or require confirmation? Does the user need a different accessibility or language requirement? These decisions can change the design and should not be guessed.

## 7. One-hour teaching boundary

Use this PRD to teach problem statements, scope, assumptions, and acceptance criteria. For a small capstone, implement only the add/list/complete flow and at least one meaningful invalid-input case, then review and test it. Removal, persistence, polished responsive layouts, and broader quality checks are optional extensions. The course's hands-on exercises remain local simulations; this example does not authorize a live integration or deployment.

## 8. Related documents

- [System overview](architecture/system-overview.md)
- [UI/UX principles](design/ui-ux-principles.md)
- [Integration contracts](api/integration-contracts.md)
- [Testing strategy](testing/strategy.md)
- [Project memory](project-memory.md)
