# Agent Skills

Personal workflows for coding agents. Install once to use them in multiple projects. Python 3.9+ is required for setup. Use Git for updates and history checks. Substitute `python3` where needed.

## Install

```sh
git clone --depth 1 --single-branch --branch main https://github.com/paisenpai/gavin-agent-skills.git
cd gavin-agent-skills
python scripts/install.py --agent all --global --profile subscription --dry-run
python scripts/install.py --agent all --global --profile subscription
python scripts/doctor.py --agent all --profile subscription --exact
```

Review the preview first. Replace `all` with `codex` for the shared user directory or `claude-code` for Claude alone. Codex, Gemini CLI, Antigravity, Copilot, Cursor and OpenCode share `~/.agents/skills`. Claude Code uses `~/.claude/skills`. Support depends on the client version.

## Choose a profile

Both profiles work with any account. The names refer to your AI usage allowance. This library has no paid features.

| Profile | Best for | Included skills |
|---|---|---|
| **free** (default) | Smaller model allowances | engineering-principles, project-init, milestone-checkpoint, session-handover, session-resume, systematic-debugging, quality-assurance, token-efficiency, tool-efficiency |
| **subscription** | Frequent development with a paid AI plan | Free plus agentic-development, implementation-planning, software-development, git-workflow, code-review, documentation, frontend, backend, database, cicd, cloud-engineering, compliance-review |

Optional extras are ai-integration, architecture, infrastructure, performance, student-workflow and technical-research. See [all skills](skills). Install one with `python scripts/install.py --agent all --skill performance`. Ordinary installs add to existing skills.

## Automatic routing

```sh
python scripts/global_routing.py
python scripts/global_routing.py --apply
```

Preview then append shared guidance once per machine. Existing text stays intact. The script covers the default user files for all listed clients except Cursor. For Cursor paste the following into User Rules once.

> For simple language tasks respond directly. Use engineering-principles for conflicting requirements, cloud-engineering for hosting choices and systematic-debugging for fixes when installed.

Restart your agent in the application folder. Try “Fix this failing test” or “Compare hosting costs”. Selection varies by client. Name a skill directly when needed. No project instructions are required. For project memory ask “Initialize project”, “Checkpoint”, “Handover” or “Resume”. Review generated notes before relying on them.

## Switch, update or remove

Run from this checkout. Switching replaces managed membership across clients sharing each path. Keep extras with repeated `--extra NAME`. Change `free` to `subscription` to switch back.

```sh
python scripts/profile.py current --agent all
python scripts/profile.py switch free --agent all --dry-run
python scripts/profile.py switch free --agent all
```

Update the existing selection with the following commands. Switch again to pick up membership changes.

```sh
git pull --ff-only origin main
python scripts/update.py --agent all
python scripts/doctor.py --agent all
```

To remove managed skills, preview `python scripts/uninstall.py --agent all --dry-run` then repeat without `--dry-run`. Global instructions are separate. To undo them remove only the marked skill-routing block from the user files listed by `python scripts/global_routing.py`.

If setup reports a conflict, save local edits and inspect ownership before retrying. Leave management manifests in place. If discovery fails, check the agent's skill picker, restart and check for project overrides. Older installations containing skill-maintenance should keep a separate dev checkout for that skill and switch to a supported profile before updating.

[Development, tests and release instructions](https://github.com/paisenpai/gavin-agent-skills/blob/dev/docs/RELEASE.md)
