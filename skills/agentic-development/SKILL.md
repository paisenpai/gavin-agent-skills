---
name: agentic-development
description: Coordinate implementation across modules, milestones or concurrent writers. Use for dependency and recovery decisions. Skip routine local edits.
---

# Agentic development

Start from the requested behavior and its verification command. Read local instructions, status and relevant diffs. Trace one entry point through its tests. In an empty repo build the smallest runnable slice before adding structure. In existing code characterize behavior first.

- Keep a short list of completed, active and blocked outcomes. Finish the earliest testable dependency first. Prefer local deterministic checks for feedback.
- Parallelize only independent work when authorized and useful. Agree on interfaces and assign disjoint paths, a base revision, acceptance check and return format. Share only relevant context. Give concurrent writers separate clean worktrees if appropriate. Never assume a worktree contains unsaved edits.
- Integrate one result at a time. Inspect actual diffs and rerun boundary tests. If another writer touched the same lines, compare intent before reconciling. Preserve unrelated work.
- When a fix fails, record the observation that invalidated it. Change the hypothesis or isolate a smaller case. If blocked, preserve a reproduction, state what is missing and continue independent work.

At each usable milestone record changed behavior, commands and outcomes, remaining risks and next action. For consequential changes seek an independent check when available. Verify the integrated result against the original request before reporting completion.

When dependencies, shared files or additional writers complicate execution, use [coordination decisions](references/coordination.md). For routine work, keep ownership local and verify the result directly.
