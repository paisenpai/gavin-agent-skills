# Gavin's development workflow

Use one reviewed central checkout on each machine. Run commands from that folder with Python 3.9+ and Git. The Gavin profile combines Standard's 18 skills with cloud-engineering, cicd, compliance-review and student-workflow. Installation puts instructions in discovery folders. Your coding agent decides whether to use them.

## Install or switch

For a first installation use the following commands. Confirm that the preview contains only expected locations. Replace codex with all to include the separate Claude Code directory.

```sh
python scripts/install.py --profile gavin --agent codex --global --dry-run
python scripts/install.py --profile gavin --agent codex --global
python scripts/doctor.py --profile gavin --agent codex --exact
```

For an existing installation inspect the current set first. Ordinary installs add skills. Switching removes managed skills outside the requested selection. Unmanaged skills stay put. A modified managed file stops the switch. Review changes before retrying.

```sh
python scripts/profile.py list
python scripts/profile.py current --agent codex
python scripts/profile.py compare standard gavin
python scripts/profile.py switch gavin --agent codex --dry-run
python scripts/profile.py switch gavin --agent codex
python scripts/check_codex.py --profile gavin
```

Replace gavin with student or standard in the switch command to return to those sets. To retain a personal addition include it in each switch, for example `python scripts/profile.py switch gavin --extra performance`. Verify with `python scripts/doctor.py --profile gavin --skill performance --exact`. The result appears as custom unless another profile matches exactly. New packages default to copies. Use --mode junction on compatible Windows installations or --mode link for a consistent linked set. Existing links follow edits in the central checkout immediately. For copies, review a new revision there, run `python scripts/update.py --dry-run` then `python scripts/update.py` with the same agent. Switch again if membership changed.

Codex, Copilot, Gemini CLI, Antigravity, Cursor and OpenCode share .agents/skills. A switch affects all clients reading that path. Claude Code uses .claude/skills. To change both pass --agent all. Prefer one scope per skill and avoid copying your whole library into projects.

## Concise by default

For a new project you can opt in with `python skills/project-init/scripts/initialize.py "../My App" --preferences gavin --dry-run`. Remove --dry-run to scaffold the existing application folder. Preferences apply only to a newly created AGENTS.md. The helper never overwrites an existing file. Confirm that the target client reads the instructions and ask the agent to fill in project facts.

Use this optional instruction in a project you control or paste it in a new session. Merge it into existing instructions only where compatible. Nothing here changes global settings or model parameters.

> Work directly on the smallest useful change. Default to concise updates. Preserve existing conventions and unrelated work. Use reversible assumptions for routine choices. Ask when a consequential choice is unresolved. Challenge unsound assumptions with evidence. Prefer suitable free tools, consider running costs, verify the outcome and keep project notes current. Explain on request.

Use Standard for outcome and limits, Concise for brief updates, Teaching for a worked example, Detailed for alternatives and Compressed for a terse status. State the mode in chat. Preserve technical evidence, security warnings and readable source in every mode.

## Work inside the application

These are example chat requests. They depend on the model and its permissions.

- “Initialize project” establishes project-specific knowledge. For a monorepo, name the intended package explicitly.
- “Resume” checks the active branch, current changes and next verified step. When switching agents open the same application revision and ask the new agent to locate the handover.
- “Checkpoint” records the current milestone. “Handover” prepares the next session. “Handover, commit and push” also requests authorized publication of relevant changes.
- “Review my implementation”, “Debug this systematically”, “Optimize this implementation for cost” and “Audit my project documentation” select different workflows.
- “Switch my installed skills to the Gavin profile” requests the same operation as the switch command. Confirm the target scope and review the preview.

For a missing skill check the path, profile, effective workspace and client settings. Reload a trusted workspace and name the skill directly. Use [compatibility checks](COMPATIBILITY.md) to separate file presence from client discovery. A hosted environment needs [its own pinned bootstrap](CLOUD.md). On a new machine install the reviewed version again and transfer project history separately. Avoid copying credentials and machine-specific manifests.

Only for central library work, explicitly request skill-maintenance from the comprehensive profile or read its [workflow](../skills/skill-maintenance/SKILL.md). Follow [contributing](../CONTRIBUTING.md) for validation, evaluation and releases.
