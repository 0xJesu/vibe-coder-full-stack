# UI/UX principles

A useful interface helps a person understand what they can do, what just happened, and how to recover. Treat the interface as behavior to design and test, not decoration added after implementation. For the course sample, keep the interface small enough to finish and review in the available class time.

## Tiny Tasks: primary flow

1. The person opens the page and sees either their tasks or a useful empty state.
2. They enter a short task and submit it.
3. The new task appears as active, with a clear completion control.
4. They can mark it complete, restore it to active, or remove it.

The first capstone can implement only add, list, and complete. Do not add a feature simply to make the interface look more complete.

## Accessibility and clarity

- Make every action possible by keyboard as well as pointer or touch. Use a logical tab order, visible focus, and meaningful control names.
- Associate labels and validation messages with their inputs. Tell assistive technology when important status changes occur without repeatedly announcing the whole page.
- Use semantic controls and headings where the implementation supports them. Do not use color alone to communicate completion, urgency, or an error.
- Keep text readable, labels direct, and error messages respectful. Explain how to recover when that is known.
- Do not steal focus or unexpectedly move the page after an action. If a dialog is truly needed, make its opening, dismissal, and focus behavior understandable.
- Accessibility checks are evidence, not proof. Exercise a real keyboard flow and, when available, a screen reader or assistive-technology review.

## Responsive behavior

Design for narrow screens as well as wide ones. Let text wrap, keep controls reachable, and avoid page-level horizontal scrolling. If a particular component must scroll horizontally, make that behavior intentional and contained. Check actual key flows at representative phone and desktop widths; do not infer mobile usability from a resized screenshot alone.

## State design

Every relevant action should have a truthful response. Design states that actually apply to the implementation:

| State | What the person should see |
|---|---|
| Loading / pending | A concise indication that work is in progress; prevent accidental duplicate submission where appropriate. A synchronous local action may be too fast to need a visible spinner. |
| Empty | Explain that there are no tasks and show the next useful action. Avoid a blank panel. |
| Validation error | Identify the issue near the relevant input, preserve correctable input when practical, and say what to change. |
| Operation error | Say that the action did not complete and offer a safe retry or next step when possible. Never display secrets, stack traces, or raw internal errors. |
| Success | Confirm what completed and show the resulting state. Do not claim persistence or delivery that did not occur. |

For the in-memory capstone, there may be no network loading state; do not create a fake delay just to show a spinner. If persistence is later added, make failure visible rather than pretending a save succeeded.

## Practical review checklist

- [ ] A first-time user can identify the main action without explanation.
- [ ] Empty, invalid, success, and any meaningful pending or failure states are specified.
- [ ] Labels, keyboard focus, control names, and feedback are understandable without color alone.
- [ ] Main flows work by keyboard and at narrow and wide viewport sizes.
- [ ] Text does not clip, controls remain usable, and any scrolling is deliberate.
- [ ] The UI does not imply features or data guarantees that are not implemented.

For a more detailed 20-point review (including links, mobile menus, titles, 404s, and browser checks), use the repository's [UI Quality Checklist](../../education/checklists/ui-quality-20.md). It is a companion checklist, not a requirement to build every listed feature in the Tiny Tasks capstone.