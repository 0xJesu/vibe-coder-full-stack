---
name: ui-ux-quality
description: Plan, build, or review usable and accessible interfaces, including flows, responsive layouts, feedback states, and interaction details. Use for web, mobile, or chatbot UI changes and visual/keyboard quality checks.
---

# UI/UX Quality

1. **Inspect.** Read repository guidance, design tokens, existing components, and the checklist before changes: [UI Quality 20 checklist](../../../education/checklists/ui-quality-20.md). Preserve established patterns unless they fail a stated need.
2. **Map the flow.** Map user goal, steps, navigation, and success; provide a recovery route.
3. **Specify states.** Design loading, error, empty, and success states, with recovery and submission feedback; never rely on color alone.
4. **Design inclusively.** Use semantic structure, labels, focus order, contrast, and accessible names. Support keyboard, touch, small screens, and reduced motion.
5. **Implement small.** Reuse project components and patterns. Avoid decorative controls that do nothing. Validate forms clearly and retain user input when safe after errors.
6. **Check directly.** Inspect the app at desktop/mobile widths, keyboard-only, and empty/error/success states. Check console and accessibility tools.
7. **Adversarially review.** Ask an agent to probe long text, missing data, rapid activation, and focus traps; fix, retest, and review the diff.

## Verification

Verify the flow, four states, mobile, keyboard, and checklist. Report gaps, disclose risks, and require human review; checks are not proof.
