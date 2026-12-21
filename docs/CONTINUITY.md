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
