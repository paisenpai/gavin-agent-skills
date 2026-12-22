# Portable project memory

Work in the application checkout. Keep the installed library read-only. Try these prompts in order. If discovery fails, ask the agent to read the linked skill and apply it to the application explicitly. Native skill pickers vary by client.

| Prompt | Action |
|---|---|
| Initialize project | [Inspect and establish memory](../skills/project-init/SKILL.md). Specify minimal, standard or comprehensive to override the default. |
| Checkpoint | [Save a milestone](../skills/milestone-checkpoint/SKILL.md) before interruption. |
| Handover | [Refresh the recovery note](../skills/session-handover/SKILL.md) when ending a session. |
| Handover, commit and push | Include only authorized project changes on the intended branch. |
| Resume | [Reconcile Git and documentation](../skills/session-resume/SKILL.md), then continue. |

## Optional local helpers

Run from the central checkout, replacing PROJECT with an existing application directory. Python 3.9+ is required. Preview first. The generator creates absent files only. The agent must still fill in verified facts and adapt existing guidance using the [layout](../skills/project-init/references/layout.md).

```sh
python skills/project-init/scripts/initialize.py PROJECT --mode standard --dry-run
python skills/project-init/scripts/initialize.py PROJECT --mode standard
python skills/session-resume/scripts/inspect_state.py PROJECT
```

The last command requires Git. It checks root HANDOVER.md then docs/HANDOVER.md using the [standard fields](../skills/session-handover/templates/HANDOVER.md). Use plain branch names and commit hashes. It prints advisory signals, even for a missing note. An advanced HEAD may simply reflect a documentation commit. Inspect the intervening diff. A matching hash alone cannot verify the current edits. For custom locations compare manually.

## Switching machines

Before closing temporary environments, persist approved work in a durable volume or authorized remote. A local checkpoint cannot restore a discarded workspace. On the next machine install skills separately, open the same project revision, and ask the agent to locate instructions and summarize its next step. Reconcile discrepancies before editing. Never transfer credentials through project notes.

## Checkpoint choices

A model can decide to record a milestone when project instructions request it. The initializer deterministically creates missing files, and the inspector reads Git signals. Neither watches a session or infers which feature is complete. No hooks are installed.

[Codex hooks](https://developers.openai.com/codex/hooks/) and [Claude Code hooks](https://code.claude.com/docs/en/hooks) document PreCompact. Check the client version, organizational controls and event payload before opting in. A reviewed local handler can emit a reminder or capture a redacted branch and revision in a designated project file. Constrain the root and execution time, avoid transcript ingestion and test interruption. Do not overwrite a handover or publish changes from a hook. A crash can precede the event. The portable fallback is to request Checkpoint or maintain the existing note manually.

For an independent nested repository run the initializer at its Git root. For a selected monorepo package preview `python skills/project-init/scripts/initialize.py "../app/packages/web" --package-root --dry-run`. A recognized manifest is required. Unmarked nested paths are refused. Review parent guidance before choosing package-specific notes.
