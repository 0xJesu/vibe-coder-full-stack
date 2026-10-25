# UI Quality Checklist: 20 Screenshot Checks

Use this checklist before release to review the interface across pages, screen sizes, and interaction states. Mark each item **Pass**, **Fail**, or **Not applicable**; note the page, device/browser, and evidence for any failure. “Automated” checks can help find issues, but do not replace checking the actual experience.

## The 20 checks

1. [ ] **No horizontal scrolling.** Content fits the viewport without forcing a horizontal scrollbar at supported screen sizes.
   - **Acceptance test:** At each tested viewport width, the document does not extend horizontally beyond the viewport, except for intentionally scrollable components that are clearly contained and usable.
   - **Automated:** A browser test can compare document width with viewport width and flag overflow.
   - **Human:** Inspect pages for clipped text, controls, or content; verify any intentional horizontal scrolling is confined to its component.

2. [ ] **Remove unused navigation.** Navigation shows only destinations or actions that are currently supported and useful.
   - **Acceptance test:** Every navigation item leads to the intended active page or performs its stated action; remove obsolete, duplicate, or nonfunctional items.
   - **Automated:** Check known navigation links for valid destinations and expected responses.
   - **Human:** Review navigation on each page and confirm labels, order, and relevance make sense.

3. [ ] **Find broken links.** Links go to the intended destination and do not lead to missing pages or errors.
   - **Acceptance test:** Each in-scope link is checked against its expected destination; internal links resolve to the intended page, and external links are valid and appropriate.
   - **Automated:** Crawl known links or run link checks where practical. A successful 404-page test does **not** prove that all links work; test links individually or with a crawler.
   - **Human:** Follow important links, including links that require sign-in or have special behavior, and confirm the destination is correct.

4. [ ] **Add empty states.** A page or component with no data explains what is happening and, where appropriate, what the user can do next.
   - **Acceptance test:** With no results or records, the interface shows a clear, helpful message and any relevant next step instead of a blank, confusing, or broken-looking area.
   - **Automated:** Test an empty-data fixture and assert that the expected message or action is present.
   - **Human:** Review the wording and confirm the suggested action is useful and not misleading.

5. [ ] **Add a mobile menu.** On narrow screens, navigation remains available through an understandable, usable menu.
   - **Acceptance test:** At mobile widths, the menu can be opened and closed; its controls are reachable, its state is conveyed, and selecting an item navigates correctly.
   - **Automated:** Test open/close state, menu links, and appropriate expanded-state attributes.
   - **Human:** Try it on a phone or mobile-sized browser, with touch and keyboard; check that it does not cover content in an unusable way.

6. [ ] **Fix tab order.** Keyboard focus follows a logical order through interactive content.
   - **Acceptance test:** Starting at the top of each page, Tab and Shift+Tab move through visible, actionable controls in a sensible order without skipping controls or entering hidden content.
   - **Automated:** Use accessibility checks or browser tests to flag focusable elements and suspicious focus order.
   - **Human:** Traverse each key flow using only the keyboard and confirm focus is visible and follows the visual and task order.

7. [ ] **Add a favicon.** The site has a configured favicon that appears in the browser interface.
   - **Acceptance test:** The favicon resource loads successfully and the intended site icon appears in a supported browser tab or bookmark.
   - **Automated:** Check that the configured icon URL returns a successful response and has a supported image type.
   - **Human:** Open the site in a browser and verify the displayed icon is recognizable and not a broken-image indicator.

8. [ ] **Add error messages.** When an action or input fails, explain the problem and how the user can recover where possible.
   - **Acceptance test:** Trigger each relevant validation or failure case; a clear message appears, is associated with the affected control when applicable, and does not falsely indicate success.
   - **Automated:** Test representative invalid inputs and failure responses, including message presence and form state.
   - **Human:** Check that messages are understandable, visible, respectful, and do not expose sensitive technical details.

9. [ ] **Fix page titles.** Each page has a useful, accurate document title.
   - **Acceptance test:** Every in-scope page has a nonempty title that identifies the page and, where useful, the site; titles are not accidentally duplicated or left as generic placeholders.
   - **Automated:** Read document titles across known routes and flag empty or duplicate values for review.
   - **Human:** Confirm titles match the page content and are easy to distinguish in browser tabs and history.

10. [ ] **Add success messages.** After an action succeeds, provide clear feedback that it completed.
    - **Acceptance test:** Complete each relevant successful action; a confirmation appears or the interface otherwise clearly communicates completion and the resulting state.
    - **Automated:** Test successful responses and verify that the expected confirmation or updated state is rendered.
    - **Human:** Confirm the feedback is noticeable, understandable, and does not imply more than actually happened.

11. [ ] **Fix footer links.** Footer links are accurate, functional, and lead to the destinations their labels promise.
    - **Acceptance test:** Every footer link on each applicable page reaches its intended destination or performs its expected action.
    - **Automated:** Check known footer links and their destination responses where possible.
    - **Human:** Follow the links and verify the destination, label, and page-specific footer behavior.

12. [ ] **Mobile-optimize every page.** Each page remains readable and usable on small screens, not just the home page.
    - **Acceptance test:** Every in-scope page supports the agreed mobile viewport widths without clipped content; text, controls, and layouts remain usable, and primary actions can be completed.
    - **Automated:** Run responsive browser tests across the route list and representative viewport sizes; flag overflow and layout failures.
    - **Human:** Review each page at phone size and try its main task using touch. Include pages behind sign-in or special flows when they are in scope.

13. [ ] **Add a custom 404 page.** Unknown or unavailable routes show a helpful not-found page rather than a blank screen or unhandled error.
    - **Acceptance test:** Visit a deliberately nonexistent route; show a clear not-found message and a useful way back, such as a home link. The response and displayed page should match the site's routing setup.
    - **Automated:** Request a known nonexistent route and verify the expected not-found behavior and recovery link.
    - **Human:** Open that route in a browser and confirm the page is understandable and the recovery path works. This test covers the 404 experience only; it does not establish that all site links are valid.

14. [ ] **Compress images.** Images are appropriately sized and optimized so they do not needlessly slow page loading.
    - **Acceptance test:** In-scope images use suitable dimensions and efficient formats or compression while remaining visually acceptable at their displayed size.
    - **Automated:** Inspect image file sizes, dimensions, and formats; flag unusually large assets for review. These checks do not by themselves measure real-world page performance.
    - **Human:** Compare image appearance at normal and high-density display sizes and check that important details remain clear.

15. [ ] **Fix copyright year.** Any displayed copyright year is current according to the site's policy.
    - **Acceptance test:** The footer or other copyright notice uses the intended current year or approved year range; it is not stale or an unresolved placeholder.
    - **Automated:** Check rendered text against the configured year policy.
    - **Human:** Confirm the policy is correct, especially if the notice intentionally uses a fixed start year or year range.

16. [ ] **Fix mobile overflow.** No component spills outside the screen or becomes inaccessible on mobile.
    - **Acceptance test:** At supported phone widths, menus, dialogs, tables, forms, and other components remain within the viewport or provide an intentional, usable contained scroll area; nothing essential is cut off.
    - **Automated:** Check representative mobile viewport sizes for elements extending past the viewport and test scroll containers where feasible.
    - **Human:** Inspect and interact with edge cases such as long text, wide tables, dialogs, and open menus on a phone or emulator.

17. [ ] **Fix broken buttons.** Buttons perform their labeled action and provide appropriate state feedback.
    - **Acceptance test:** Each button in scope responds to activation as labeled; it is not inert, does not trigger the wrong action, and cannot accidentally submit or repeat an action contrary to its intended behavior.
    - **Automated:** Exercise buttons in browser tests and assert the expected navigation, state change, or request outcome.
    - **Human:** Click and keyboard-activate key buttons; confirm the result matches the label and the button's enabled/disabled state is clear.

18. [ ] **Add loading states.** Slow or pending actions show that work is in progress and prevent confusing or duplicate actions where appropriate.
    - **Acceptance test:** Simulate a delayed relevant request; a clear loading indicator or message appears, the interface remains usable where appropriate, and duplicate submissions are prevented when needed. The loading state ends on success or failure.
    - **Automated:** Use a delayed response in a test and assert loading, completion, and failure states.
    - **Human:** Observe a real or simulated slow connection and confirm the status is understandable and does not persist after the action finishes.

19. [ ] **Remove placeholder text.** No unintended sample, filler, or unfinished copy remains in the released interface.
    - **Acceptance test:** Search visible pages and relevant form fields for known placeholder or demo content; replace it with final copy or intentionally retain only useful input hints.
    - **Automated:** Search rendered text and source/configuration for known placeholder strings; treat matches as candidates for review.
    - **Human:** Read every page and inspect forms to distinguish intentional hints from temporary filler, sample data, or unfinished copy.

20. [ ] **Remove console logs.** Remove temporary debugging output that should not ship to users.
    - **Acceptance test:** Production pages and key flows do not emit unintended debugging logs, warnings, or errors; intentional diagnostic reporting follows the project's policy and does not expose private data.
    - **Automated:** Search production code for debugging statements and inspect browser-console output during representative flows.
    - **Human:** Review remaining console messages and determine whether each is expected, safe, and appropriate for production.

## Test steps

### Keyboard checks

1. Open each important page and start at the top. Use **Tab** and **Shift+Tab** to visit links, buttons, form controls, and menus; verify a visible focus indicator and a logical order.
2. Use **Enter** or **Space** to activate controls as appropriate. Check that menus and dialogs can be opened and dismissed using the keyboard, and that focus does not disappear into hidden content.
3. Complete key forms without a mouse. Trigger validation errors and successful submissions; verify messages are perceivable and focus can reach relevant feedback.

### Mobile checks

1. Check every in-scope page at the project's supported phone widths, using a real device when available and a browser's responsive mode as a supplement.
2. Scroll vertically and look for horizontal page movement, clipping, overlapping content, tiny controls, and content hidden behind menus or dialogs.
3. Use touch to open the mobile menu, follow links, operate buttons, complete forms, and inspect loading, empty, error, and success states.

### Browser checks

1. Use at least one current desktop browser and one mobile browser or device available to the team. Record browser/version, viewport, page, and result for issues.
2. Visit the main routes, important links, and one deliberately nonexistent route. Confirm that the custom 404 works, while separately checking links; a 404 route is not a site-wide link audit.
3. Open browser developer tools to inspect failed requests and console output. Check that the favicon and images load, and review titles and responsive layouts.
4. Exercise representative delayed, failed, empty, and successful data/action states; do not review only the initial loaded screen.

## Automated checks versus human checks

Automated checks are useful for repeatable comparisons and broad coverage: route and link inventories, title presence, viewport overflow signals, expected UI states in tests, image asset inspection, and console output. They can miss context, conditional routes, authenticated pages, visual defects, confusing wording, and whether a destination is truly the right one. Treat flags as evidence to investigate, not automatic proof of a defect or of quality.

Human checks are needed to judge clarity, visual fit, task completion, touch and keyboard usability, appropriate feedback, image quality, and whether links and labels match user expectations. Use both kinds of checks; record the pages, browsers, viewport sizes, and flows actually tested so results are not overstated.

## Release-ready summary

Before release, confirm that all 20 items are marked **Pass** or have an explicit, approved **Not applicable** rationale. Record each failure with its page or flow, steps to reproduce, browser/device and viewport, severity, owner, and resolution status. Re-test fixed issues and the important end-to-end tasks on keyboard and mobile. Confirm the team has reviewed automated findings and human observations, checked key browser errors and failed requests, and documented any accepted risks. Do not describe the release as fully verified beyond the routes, states, browsers, and screen sizes that were actually tested.