---
name: project-init
description: Initialize project, initialize this project, set up project knowledge or agent memory, initialize development workflow, or onboard this repository. Use for persistent project instructions and a first checkpoint.
---
# Establish project memory

1. Verify the intended project root against Git and the workspace. Never write project state in the central skill library. Check applicable instructions, existing handover locations, README, docs and working changes before creating files.
2. Infer languages, frameworks, package manager and commands from source layout, manifests, lockfiles, CI and test entry points. Review scripts before running safe checks. Separate candidate commands from ones you verified. Label unknowns.
3. Honor an explicit mode, otherwise choose the smallest useful [memory layout](references/layout.md). Follow existing conventions over defaults. For a conventional layout, preview `python <skill>/scripts/initialize.py PROJECT --mode minimal --dry-run` with this skill's directory substituted. Inspect targets before repeating without dry run. The [optional scaffold](scripts/initialize.py) requires Python 3.9+ and creates missing files only. If unsuitable, apply the layout manually.
4. Populate from evidence. Merge relevant guidance into existing files surgically, preserving instructions. Keep reusable skills outside project memory. Record the objective, checks, unknowns and next action in the handover. For new notes use separate lines `- Branch: NAME` and `- Last verified implementation commit: SHA` with `unknown` for unverified fields.
5. Review changed files for accuracy, conflicting instructions, broken paths, personal data and secrets. Report created, reused and updated paths, setup assumptions and remaining verification. Leave unrelated edits intact.
