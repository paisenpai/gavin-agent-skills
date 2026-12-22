# Your first project

An agent is a coding assistant that can inspect files and use tools when permitted. A skill is a short procedure it can choose for a specific task. This repository is the reusable library. Your application keeps its own memory in ordinary text files, so another agent can continue later.

For substantial projects with hosting and delivery work, follow the [Gavin setup guide](GAVIN_WORKFLOW.md). It includes profile switching and a concise project instruction.

## Install once

Download and extract a reviewed ZIP. Keep the folder somewhere permanent. Open a terminal there. Check `python --version` for Python 3.9 or newer. On Windows try py instead of python, or on Mac and Linux try python3.

```sh
python scripts/install.py --profile free --dry-run
python scripts/install.py --profile free
python scripts/doctor.py
```

The first command previews changes. If it reports a conflict, read [recovery instructions](INSTALLATION.md) before installing. The second copies the workflows into your home folder. The third checks those copies. Choose subscription for specialist development work. Add --skill student-workflow for coaching. For Claude Code add --agent claude-code to every command. You can also ask an agent on a fresh machine.

> Install my personal development skills from https://github.com/paisenpai/gavin-agent-skills using the free profile. Install them globally for compatible coding agents on this machine. Preserve existing user skills and verify that the installation is discoverable.

## Work in your application folder

Restart your agent and open the folder for your new or existing project. For an empty project explain what you want to build. For existing code the agent should check conventions, instructions, tests and current edits before writing. Use the smallest useful memory layout. README explains setup. AGENTS.md directs future agents to HANDOVER.md, the current recovery note.

Send individual lines below as chat messages. They are natural language, never shell commands. See [actual host controls](COMPATIBILITY.md).

```text
Initialize project
Review this project
Audit the project documentation
Optimize this workflow for token efficiency
Checkpoint
Handover
Handover, commit and push
Resume
```

A checkpoint records where you are mid-task. A handover refreshes the note at session end. Only add commit and push when you intend to publish authorized project changes. When switching agents, install the same skills if needed, open the same project and ask to resume. The agent should compare notes with Git and flag missing work. Save changes to durable storage before closing temporary environments.

### Longer prompts

> Initialize this project using my installed skills. Inspect the existing codebase, establish appropriate project knowledge, configure relevant agent instructions and create a lightweight session handover workflow.

> Resume development using the project's agent instructions, project knowledge, latest handover and current Git state. Verify what has already been completed and continue the next outstanding task.

> Update project knowledge and the project handover with completed work, outstanding issues, verification results and next actions. Preserve unrelated changes. Do not modify the central skills repository.

## Keep it working

Review newer releases. From the new library folder run `python scripts/update.py --dry-run` and then `python scripts/update.py` with the same agent selection. If a skill is missing, check the [profile list](SKILL_CATALOG.md), run doctor, confirm the client uses that folder, restart it and try naming the skill. If needed point it directly to the skill's SKILL.md. Read [continuity examples](CONTINUITY.md) for optional project tools.
