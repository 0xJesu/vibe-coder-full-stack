---
name: frontend-engineering
description: Implement or refactor a web application's frontend code, components, routing, forms, client state, browser behavior, and client-side memory leaks. Use alongside ui-ux-quality when building or changing an interface; follow the app's existing framework and design system.
---

# Frontend Engineering

Use this skill for frontend implementation, and pair it with `ui-ux-quality` for user flow, visual design, accessibility, and interaction checks. Follow the repository's established framework, router, component library, and conventions instead of introducing a new stack.

1. **Inspect the app.** Read `AGENTS.md`, requirements and design notes, package scripts, existing components/routes/styles, and relevant tests. Identify the framework and version from files; check official framework documentation when behavior is version-specific.
2. **Define the slice.** State the user outcome, screen/route, data inputs/outputs, acceptance checks, and relevant UI states. Ask about product decisions that affect behavior instead of guessing.
3. **Keep boundaries clear.** Keep reusable UI components focused; keep domain behavior out of decorative components; avoid duplicate sources of truth. Use existing state and data-fetching patterns. Add abstractions only when repeated use or complexity justifies them.
4. **Build all relevant states.** Consider loading, empty, success, error/recovery, disabled, and long-content cases. Preserve user input after recoverable errors. Use semantic HTML and correctly named controls; ensure keyboard access, visible focus, mobile/touch usability, and non-color status cues.
5. **Protect the client boundary.** Treat browser input and API responses as untrusted. Never put private credentials, privileged API keys, or server-only logic in browser code. Avoid collecting or logging more user data than the feature needs.
6. **Keep browser behavior efficient.** Follow existing asset and rendering conventions. Avoid unnecessary global state, duplicate requests, blocking large assets, and expensive work on every render. Measure before adding caching, complex state frameworks, or performance machinery. Pair listeners, subscriptions, timers, observers, streams, and object URLs with cleanup at the component or route lifecycle that owns them; investigate sustained heap growth across repeated mount/use/unmount cycles rather than relying on one snapshot.
7. **Test proportionately.** Add or update component/unit tests for local behavior and browser/end-to-end checks for a key user flow where the project supports them. Check responsive sizes, keyboard navigation, browser console, and accessibility tooling for the changed route.
8. **Review and explain.** Compare implementation with design and acceptance criteria, inspect the diff for dead controls and accidental visual regressions, run the relevant scripts, and explain what remains unverified in plain language.

## Verification checklist

- [ ] Existing stack and patterns are preserved.
- [ ] User journey and defined UI states behave as agreed.
- [ ] Keyboard, focus, accessible names, and narrow layouts are usable.
- [ ] Client code contains no secrets or privileged server-only behavior.
- [ ] Relevant tests/build ran and results are reported accurately.
- [ ] New abstraction or dependency is justified by a concrete need.
