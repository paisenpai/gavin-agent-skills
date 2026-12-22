# Development handover

- Branch: codex/v0.2.0
- Last verified implementation commit: accfb2e

Read [current checklist](V0.2_PROGRESS.md), [audit](V0.2_AUDIT.md) and [scope](V0.2_MASTER_PROMPT.md). Preserve local audit history. Test only in temporary roots. No publishing or changes to real installations.

Latest — Extracted ZIP passed upgrade from reviewed 0.1.0, all ten profiles, unrelated skill preservation, uninstall and offline bootstrap. 144 tracked files matched. Targeted credential and local path scan clear. SHA-256 in dist sidecar.

Next — Local review candidate ready. Rebuild and verify using [delivery instructions](DELIVERY.md) after changes. Use an isolated native environment for routing and a budgeted nine-slot trial. Check Linux, macOS, Windows symlinks, hosted runners and network bootstrap before broader rollout.

Run python scripts/validate.py and python -m unittest discover -s tests -v. Check git status and history before resuming.
