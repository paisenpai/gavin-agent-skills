---
name: session-handover
description: Handover, end session, save session, save development progress or prepare for another agent. Produce a durable project recovery note. Use checkpoint for brief mid-task saves.
---
# Close a session

1. Verify the target project root, instructions and handover path (default HANDOVER.md). Never save ordinary project work in the central skills checkout. Compare acceptance criteria against status, staged and unstaged diffs, untracked files, recent history and test evidence.
2. Update changed durable facts once in the relevant project docs. Keep architecture and setup separate from evolving decisions, bugs and plans. Preserve user content. Refresh the [handover](templates/HANDOVER.md). Unless project conventions conflict, keep standalone lines `- Branch: NAME` and `- Last verified implementation commit: SHA` for resume checks. Use `unknown` for unverified fields. Remove stale state and omit irrelevant sections. Aim below 600 tokens.
3. Distinguish verified commits from results on a dirty tree. Record environment prerequisites, failed approaches, remaining risks and the first executable next step. Use relative paths and sanitized results. Exclude secrets, personal details and transcripts. Verify paths, branch, claims and final diff.
4. A handover alone grants no Git publication authority. For “Handover, commit and push”, verify current project, remote and intended branch. Inspect staged content and isolate authorized paths or hunks without disturbing other work. If mixed changes cannot be separated safely, report the blocker. Review the exact commit, push normally within permissions, confirm remote revision or report failure. Never force push or publish to the central library for another project.
5. Report the note location and persistence state. Warn when an ephemeral environment could discard local work.
