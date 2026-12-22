---
name: quality-assurance
description: Choose tests, add regression coverage or verify releases against acceptance criteria. Use debugging for an unexplained failure. Skip text edits.
---

# quality assurance

Map each changed promise to an observable assertion and a plausible failure. Choose the cheapest layer that can detect it. Use unit or property tests for invariants, contract tests for wire formats, integration tests for storage and authentication, and a short end-to-end journey for critical user outcomes.

For a fix, demonstrate failure before and success after when feasible. Include boundary, malformed, denied, duplicate and interrupted operations as relevant. Verify persisted effects after retries. Use isolated fixtures and controlled clocks. Mock only external boundaries whose real behavior is checked separately.

For UI changes exercise keyboard, accessible names, viewport extremes and visual states in a browser when available. For releases build cleanly, smoke test supported configurations and compare latency under equivalent loads. Target untested branches by consequence.

Repeat flakes with recorded seeds, order and isolation. Investigate shared state before quarantining. Never relax assertions to get green. If a run is blocked, use the closest meaningful check and state its limits.

Return passed, failed and unrun checks with commands, environments, counts and remaining risk.

When the test layer is unclear, a flake persists or verification cost is significant, use [risk-based selection](references/selection.md).
