# Pinned project bootstrap

Use a trusted Python 3.9+ runner in a container, Codespace, dev container, CI setup step or temporary workstation. Provide a reviewed local copy of scripts/bootstrap.py, scripts/install.py, scripts/library.py, adapters/paths.json and VERSION in their original layout, or mount the release read-only. Keep it separate from the application. The runner always uses local code.

1. Pick a reviewed full Git commit. For public retrieval review the ZIP from https://codeload.github.com/paisenpai/gavin-agent-skills/zip/COMMIT with COMMIT replaced by the hash. For offline use the ZIP built by `python scripts/release.py` from a clean checkout. These ZIPs have different digests.
2. Obtain the SHA-256 from a trusted build or verify the exact reviewed bytes with Get-FileHash in PowerShell or sha256sum on Linux. Record the actual lowercase values in the application's skills.lock.json. The digest pins exact bytes. Independently confirm their association with the stated revision.
3. Commit the lock and a setup command with a trusted runner location. If runners cannot mount the tools, commit the reviewed runner files as well. Keep caches, backups, manifests and machine-specific files untracked.

```json
{
  "repository": "paisenpai/gavin-agent-skills",
  "version": "replace-with-40-lowercase-hex-commit",
  "sha256": "replace-with-64-lowercase-hex-digest",
  "profile": "subscription",
  "additionalSkills": ["performance"],
  "excludedSkills": []
}
```

From the runner directory, choose one command. Replace relative paths for your environment.

```sh
python scripts/bootstrap.py ../app/skills.lock.json --project ../app --cache .cache
python scripts/bootstrap.py ../app/skills.lock.json --project ../app --archive dist/gavin-agent-skills-0.2.0.zip
python scripts/doctor.py --project ../app
```

Use --agent claude-code for its separate root. The cache is keyed by digest. A dry run may fetch and cache the archive. Downloads require public availability. For private repositories use the platform's authorized checkout or private artifact service and pass --archive. Never put tokens into URLs or locks. The 32 MiB limit applies to both downloaded and expanded content. On mismatch check the source, pin and cache before replacing anything. Archive code is never launched by bootstrap. Review skill helpers before granting execution.

Repeat the pinned command after changing the lock. Remove obsolete managed skills explicitly. A blank cloud session needs its own discovery verification. If execution is disabled provide the reviewed SKILL.md directly and follow its manual workflow. Hosted services may ignore local paths.
