---
name: milestone-checkpoint
description: Checkpoint, save progress, record milestone, update progress or save current state during ongoing development. Use before compaction or after significant work or a blocker. Reserve session closure for handover.
---
# Record a small recovery point

Confirm the active project root and its recovery path. Keep all project state out of the shared skills repository. Check current branch, changed paths and the evidence for the latest milestone.

Update only affected progress entries and the next step in the current handover. If neither exists, create HANDOVER.md at project root. Keep one current snapshot. For example:

> Parser accepts empty input on feature/import. Targeted parser tests passed on the working tree. Integration suite pending because fixtures are absent. Restore fixtures and run the import suite next.

Include date, uncommitted work and failed approaches. Preserve the project format. For new notes use separate lines `- Branch: NAME` and `- Last verified implementation commit: SHA` with `unknown` for unverified fields. Link significant decisions to their permanent record. Avoid storing credentials, raw logs or conversations.

Check the note against status and test output. Report its location and any persistence risk. Commit or synchronize only under explicit authorization for this project, isolating the intended changes. Skip routine checkpoint overhead for trivial edits.
