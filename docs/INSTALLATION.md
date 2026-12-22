# Installation and recovery

Use a reviewed checkout in a durable folder on your machine. Start commands there. Python 3.9+ needs no pip packages. All operations default to the Codex-compatible user path and free installs default to copies. A bare --project selects the current working directory. When running from the skill library always pass the existing application directory explicitly.

```sh
python scripts/install.py --list
python scripts/install.py --agent all --profile free --global --dry-run
python scripts/install.py --agent claude-code --profile free
python scripts/install.py --agent gemini-cli --profile free
python scripts/install.py --agent codex --profile subscription --project "../My App"
python scripts/install.py --skill systematic-debugging
python scripts/install.py --profile free --skill backend --exclude cloud-engineering
```

Treat these as alternatives. Review the output using --dry-run before writing. All deduplicates paths. Other clients that read the same folders will see changes too. [Discovery details](COMPATIBILITY.md). Use one scope per name where possible. To override locally check host precedence first. If you need isolation choose a separate environment.

## Profile changes

Use `python scripts/profile.py list` for resolved sets and `python scripts/profile.py current --agent codex` to inspect managed names and detect deviations. Custom sets show the closest profile by symmetric difference. This describes membership, not freshness or live activation. Use `python scripts/profile.py compare free subscription` for the direction of a change.

```sh
python scripts/profile.py switch subscription --agent codex --dry-run
python scripts/profile.py switch subscription --agent codex
python scripts/doctor.py --agent codex --profile subscription --exact
```

Switch reuses --sync and checks exact membership before releasing rollback data. Use --extra NAME for each additional skill you want to keep. Use --project "../My App" to target a project. Existing modes are retained on switch unless overridden. New skills use copies by default. See [profile examples](USAGE_PROFILES.md).

Repeated --skill selects individual packages or augments an explicit profile. Repeated --exclude removes names from the selection. Installs are additive. To reconcile the entire managed directory with a smaller set, preview the following, including any custom additions you want to retain.

```sh
python scripts/install.py --profile free --sync --dry-run
```

Remove --dry-run to apply. This affects all agents sharing that path. Unmanaged entries stay in place. [Custom profile instructions](../CONTRIBUTING.md).

### Switch profiles and verify

In a temporary home or after reviewing the preview, use the same agent and scope for every command. The first command previews the entire change. Omit any managed custom additions only if you intend to remove them.

```sh
python scripts/install.py --agent all --global --profile free --sync --dry-run
python scripts/install.py --agent all --global --profile free --sync
python scripts/doctor.py --agent all --global --profile free --exact
python scripts/install.py --agent all --global --profile subscription --sync
python scripts/doctor.py --agent all --global --profile subscription --exact
python scripts/check_codex.py --profile subscription
```

The exact check rejects stale managed entries but ignores personal skills. The Codex check needs Git and a compatible Codex CLI on PATH. It asks the local app server to enumerate skills in two temporary Git projects. It checks enabled status, user scope, path and uniqueness without requesting a model turn. Client startup may still refresh remote plugin metadata.

## Copies, links and pins

- For stable copies, keep a reviewed release in its own folder. Run update.py there to synchronize the original selection. Rerun install with the profile to include newly added skills. An update uses the source of the command and can replace a previous pin. Repeat bootstrap for locked cloud copies.
- For live edits run `python scripts/install.py --profile free --mode link`. Windows with restricted symlinks can try `--mode junction` on compatible CPython builds. On errors or client traversal problems rerun with `--mode copy`. Links follow even uncommitted source edits. Keep the checkout available. Remove obsolete linked skills before deleting their source.
- For a new machine transfer project Git history, then reinstall from the same revision. Skip absolute symlinks, manifests, backups and secrets. Platform-managed skills require separate authorized installation in the target service.

## Inspect and undo

```sh
python scripts/doctor.py --agent all
python scripts/update.py --agent claude-code
python scripts/uninstall.py --skill systematic-debugging
python scripts/uninstall.py --agent codex --project "../My App"
```

Use --agent all only when both paths are managed. A missing manifest, dead target or modified entry warrants inspection. Confirm the agent's home, working directory, policy and version. Check duplicate names and restart in a trusted workspace. Try explicitly naming the skill. Confirm Python and Git availability before using optional helpers.

A sibling .gavin-managed.json records ownership. Existing names block installation. With explicit --backup a conflicting regular file or directory moves to .gavin-backups/NAME and returns on managed removal. Unmanaged links are refused. If a managed copy has changed, save the edits separately, compare with the recorded version and restore its exact bytes before automated removal. Do not delete a manifest to clear a conflict. Keep backups outside version control. See [transaction limits](ARCHITECTURE.md).
