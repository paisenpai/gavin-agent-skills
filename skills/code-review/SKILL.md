---
name: code-review
description: Review a pull request, patch or project for concrete regressions, unsafe behavior and missing tests. Use for an assessment or final self-review. Keep edits separate unless requested.
---

# Code review

Confirm review scope and base. Inspect status, diff summary and changed hunks, including staged and unstaged work when relevant. For a project audit without a diff, sample critical paths and declare coverage.

1. Map each intended outcome to changed behavior and tests. Trace changed contracts into callers, configuration, migrations and docs. Check unexpected dependency and generated-file changes.
2. Follow inputs through trust boundaries and side effects. Consider missing permissions, invalid values, simultaneous requests, retries, cleanup after failures and unbounded work. Distinguish existing defects from newly introduced ones.
3. Try to disprove each concern using surrounding code, a focused reproduction or existing tests. Avoid executing untrusted submissions with privileged configuration. Separate unresolved questions from demonstrated findings.
4. Lead with the most consequential findings. For each give severity based on impact and likelihood, file and line, triggering condition, consequence and a minimal correction or regression test. Avoid preference-only comments.

If no significant issues surfaced, say so and identify untested risks. State checks run and limitations. Avoid treating a passing suite as full coverage.
