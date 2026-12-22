---
name: frontend
description: Build or revise interfaces, forms, responsive layouts and component behavior. Use for visual, accessibility and browser interaction work. Skip API-only changes.
---

# Frontend

Inspect the existing route, adjacent screens, design tokens and actual content. Identify the main task and its success state. Choose a hierarchy that supports that task. Reuse the product's typography, spacing and color relationships. Give each new visual treatment a specific purpose.

1. Sketch the narrowest usable flow first. Preserve reading order at larger widths. Keep navigation reachable and long labels legible. Use semantic controls with names, labels, keyboard paths, visible focus and feedback beyond color.
2. Separate server data from transient interaction state. Model loading, empty, success, validation, failure and recovery. Prevent stale responses replacing newer results. Retain entered values where safe and prevent duplicate submissions.
3. Scope reusable components to repeated behavior. Reserve media dimensions, avoid unnecessary round trips and respect reduced motion. Associate field errors with inputs and return focus sensibly after dialogs.
4. Where available run the application in supported browsers. Walk the main flow by keyboard and touch-sized viewport. Check narrow and wide screenshots, zoom, overflow, contrast, long content and failed requests. Compare against existing baselines and add focused interaction tests.

Report the states, viewports and browsers actually exercised. If rendering is unavailable, check markup and behavior with available tests and mark visual verification pending.

## Read only as needed

- For a new direction or inconsistent components use [visual hierarchy and tokens](references/direction.md).
- For page composition or mobile navigation use [screen patterns and grids](references/screens.md).
- For forms, asynchronous feedback or motion use [interaction states](references/states.md).
- For interactive controls or visual acceptance use [accessibility and browser checks](references/review.md).
