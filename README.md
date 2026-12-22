# Agent Skills

**v0.2.0** · [Usage profiles and automatic routing](docs/USAGE_PROFILES.md) · [Release notes](CHANGELOG.md) · [Measurements](docs/V0.2_BENCHMARKS.md)

28 portable workflows for software development, debugging, review and project continuity. Install a profile once per machine. Keep application decisions, verification and handovers in each project so another agent can resume without a transcript.

[Start here](docs/GETTING_STARTED.md) · [Compare profiles and all 28 skills](docs/SKILL_CATALOG.md) · [Installation](docs/INSTALLATION.md) · [Session guide](docs/CONTINUITY.md)

## Quick start

Extract the reviewed release ZIP or clone [the repository](https://github.com/paisenpai/gavin-agent-skills). Open a terminal in the extracted directory. Use Python 3.9+ with the standard library. On macOS or Linux use python3 if needed. Git is required for history checks and packaging.

```sh
python scripts/install.py --agent codex --profile free --global --dry-run
python scripts/install.py --agent codex --profile free --global
python scripts/doctor.py --agent codex
```

Review the preview first. The default creates copies under your home directory. Restart the agent in your **application** folder, check its skill picker and ask “Initialize project”. Try “Fix this API error”, “Review this project”, “Checkpoint”, “Handover” and “Resume”. These are natural-language requests. The host decides what to load. Doctor verifies managed files only.

## Choose a profile

Profile | Best fit | Approximate discovery tokens
---|---|---:
free | Free AI model access (default). Nine skills for debugging, verification, project setup and continuity | 432
subscription | Paid AI model access. All nine plus twelve specialists including frontend, APIs, databases, cloud and CI | 1,047

This is a personal skills library. Free and Subscription describe your AI model access, such as free ChatGPT, Claude or Gemini usage versus ChatGPT Plus or Claude Pro. The repository has no pricing tiers. Neither changes your account, enforces quotas or requires a particular plan. For the tested routing behavior, follow the [global routing guide](docs/USAGE_PROFILES.md).

Estimates use four UTF-8 bytes per token. Discovery, one active body and optional references have separate costs. The [catalog](docs/SKILL_CATALOG.md) lists membership, triggers, dependencies and examples. Recommendations reflect coverage and estimated cost. See the [204 live trials](docs/V0.2_LIVE.md) for observed scores, usage and limitations.

For an existing managed set, preview replacement with `python scripts/profile.py switch subscription --dry-run`. Switching affects every client reading that folder. See [exact verification and extras](docs/INSTALLATION.md).

## Client support

Agent flag | Discovery under home or project | Status
---|---|---
codex | .agents/skills | Documented for CLI, IDE and desktop family
claude-code | .claude/skills | Documented
gemini-cli, copilot, opencode, antigravity | .agents/skills | Documented compatibility directories
cursor | .agents/skills | Experimental

See the [live v0.2 smoke trial](docs/V0.2_SMOKE.md) for project discovery and observed activation. Windows copies and junctions were exercised in temporary roots. In the prior v0.1 audit the local Codex and Copilot runtimes enumerated all 18 Standard skills. Codex selected five sampled workflows. Linux, macOS, symlinks and hosted sessions await live verification. See [evidence and limitations](docs/COMPATIBILITY.md). For a new machine reinstall from the same reviewed revision. For a different agent reuse the path or install its adapter and open the same project revision. Keep credentials and client permissions separate.

## Maintain an installation

After reviewing and updating your central checkout, run the following as needed from that folder. Use the same agent and scope as installation.

```sh
python scripts/update.py --dry-run
python scripts/update.py
python scripts/uninstall.py --dry-run
```

Remove the final dry-run flag only to uninstall. Links track checkout edits immediately. For conflicts, missing skills, project overrides and backups see [installation and recovery](docs/INSTALLATION.md). For remote development use the [pinned bootstrap](docs/CLOUD.md).

## Verify and extend

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

Use temporary destinations for tests. Review scripts and linked sources before trusting them. Never store secrets in skill instructions, logs or handovers. See [security](SECURITY.md), [architecture](docs/ARCHITECTURE.md), [contributing](CONTRIBUTING.md), [research](research/research-summary.md), [attribution](THIRD_PARTY_NOTICES.md) and [current status](docs/IMPLEMENTATION_STATUS.md). Original project material uses the [MIT license](LICENSE).
