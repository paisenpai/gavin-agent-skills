# Gavin Agent Skills 0.2.0 review candidate

See [release notes](../CHANGELOG.md), [Usage profiles and automatic routing](USAGE_PROFILES.md), [profile costs](V0.2_BENCHMARKS.md) and [verification](V0.2_PROGRESS.md). Build from a clean commit with `python scripts/release.py`. The local ZIP and SHA-256 file under dist/ are excluded from Git.

Run `python scripts/smoke_release.py --previous dist/gavin-agent-skills-0.1.0.zip` with the original reviewed archive for upgrade coverage. Omit the option for a clean-install check alone. For an application lock matching the new archive use `python scripts/bootstrap.py ../app/skills.lock.json --project ../app --archive dist/gavin-agent-skills-0.2.0.zip`. See [cloud setup](CLOUD.md) before generating the lock.

## Historical delivery notes for 0.1.0

[Repository](https://github.com/paisenpai/gavin-agent-skills) · Published branch [codex/skills-foundation](https://github.com/paisenpai/gavin-agent-skills/tree/codex/skills-foundation). Main subsequently became the default. See the [local runtime audit](RUNTIME_AUDIT.md) for the later changes. Release files are built under dist/ and excluded from Git. The ZIP contains a tracked source snapshot. Git history is available in the repository.

## Review scope

- [Research](../research/sources.md) covered 16 repositories and 23 additional references or discovery pages, plus [client documentation](COMPATIBILITY.md). Of [24 scored workflows](../research/selection-report.md), 0 were adopted, 0 adapted, 12 merged as ideas, 3 independently reimplemented, 6 classified optional and 3 rejected. All delivered skills are original. [MIT and attribution boundaries](../THIRD_PARTY_NOTICES.md) apply.
- [Full inventory](SKILL_CATALOG.md) includes all 28 workflows, profile memberships and estimated costs. Start with standard for everyday work or student for lower discovery cost and explicit teaching. Minimal, standard, student and comprehensive metadata estimates are 463, 1,034, 815 and 1,617 tokens respectively using four UTF-8 bytes per token. Standard activation averages another 339 body tokens per skill. Optional resources and host overhead vary.
- [Installation](INSTALLATION.md) uses one checkout. Run `python scripts/install.py --agent codex --profile standard --global --dry-run`, review, repeat without --dry-run, then run `python scripts/doctor.py`. Replace standard with student as needed. Use --agent all for both discovery paths. Keep copies synchronized with update.py or use --mode link or --mode junction for a reviewed live checkout.
- Open the application folder, ask “Initialize project”, then “Checkpoint” during work and “Handover” at session end. Start a fresh session with “Resume”. See [beginner prompts](GETTING_STARTED.md) and [cloud lock setup](CLOUD.md). For a reviewed offline release run `python scripts/bootstrap.py ../app/skills.lock.json --project ../app --archive dist/gavin-agent-skills-0.1.0.zip`.

## Acceptance evidence

Windows Python 3.9.0. Local structure and internal link validation passed. The 23 unittest cases had 22 passes and one symlink permission skip. A clean extraction exercised all nine profiles through both discovery roots, doctor, updates, removal, initialization and a locked offline bootstrap. A targeted scan of tracked material found no common private key or token patterns. This is a limited check.

The [benchmark harness](../benchmarks/README.md) provides 15 tasks across five conditions. Synthetic scoring tests and a single qualitative recovery exercise do not establish comparative performance. Remaining clients, hosted workflows, POSIX, Windows symlinks and network bootstrap remain unverified. See [status and recommended next steps](IMPLEMENTATION_STATUS.md).
