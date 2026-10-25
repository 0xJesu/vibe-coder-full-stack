---
name: requirements-planner
description: Turn an unclear software request into a reviewable, testable scope with user stories, acceptance criteria, assumptions, and edge cases. Use before designing or implementing a feature when requirements need clarification or documentation.
---

# Requirements Planner

1. **Inspect first.** Read repository instructions, relevant notes, code, and tests. Separate facts from guesses.
2. **Name the outcome.** Describe the problem, desired result, success signal, and affected users.
3. **Write user stories.** Write small “As a [user], I want [capability], so that [benefit]” stories; avoid prescribing implementation.
4. **Make acceptance testable.** Set observable criteria for inputs, results, permissions, and errors; use examples or Given/When/Then.
5. **Bound scope.** List scope, exclusions, dependencies, and non-goals; separate the first release from later ideas.
6. **Surface uncertainty.** Record assumptions and impact. Ask only when uncertainty changes safety, cost, data, behavior, or architecture; otherwise label it.
7. **Explore edge cases.** Consider empty, invalid, duplicate, stale, unauthorized, slow, and conflicting cases, plus accessibility and recovery.
8. **Review with the requester.** Resolve contradictions and confirm material trade-offs before implementation; track scope changes.

## Verification

Check observable criteria, exclusions, assumptions, and edge cases. Have an agent challenge the criteria using synthetic data; inspect diff and tests. Disclose risks and require human review; passing tests are not proof.
