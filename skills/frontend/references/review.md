# Verify an interface in context

Confirm the agreed target. For [WCAG 2.2](https://www.w3.org/TR/WCAG22/) AA review relevant exceptions and criteria in full. Common checks include text contrast of 4.5 to 1 or 3 to 1 for qualifying large text, required control indicators at 3 to 1 against adjacent colors, and targets at least 24 by 24 CSS pixels or an applicable exception. Give frequent touch actions extra room.

1. Traverse the flow without a mouse. Inspect accessible names, roles, values, focus order, skip navigation and status announcements. Check dialog containment, Escape where appropriate and focus after removal. Try a screen reader where available. Ensure hover content is accessible by focus and touch.
2. Render a fixed fixture in supported browser engines. Capture the same state at a narrow phone, either side of a layout transition and a wide viewport. Test reflow at 320 CSS pixels, 200% text resize, landscape, long translations and right-to-left flow where supported. Confirm zoom remains enabled.
3. Wait for fonts and data. Compare screenshots at matching viewport, pixel ratio and theme. Check the first visual anchor, clipped text, unwanted horizontal scroll, hidden actions and shifts after images load. Repeat failures with motion reduced and focus visible. Mask only known nondeterministic regions.
4. Reproduce discrepancies interactively before updating snapshots. Record engine, viewport, fixture, expected behavior and evidence. A screenshot cannot establish keyboard usability or assistive technology support.
