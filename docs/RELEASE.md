# Development and release

Use a full developer checkout. For everyday use follow the [main README](https://github.com/paisenpai/gavin-agent-skills/tree/main). Do not merge dev into main or develop directly on main. Keep existing installations separate from test roots.

```sh
git clone --branch dev https://github.com/paisenpai/gavin-agent-skills.git skills-dev
cd skills-dev
git fetch origin
git status -sb
```

Read AGENTS.md and [handover](HANDOVER.md). Work on dev or a topic branch targeting dev. Update [production.txt](../production.txt) deliberately for runtime changes. The exact list and scripts/production.py policy must agree. Review every skill resource including helper code. The library maintenance package, CI, docs, reports and tooling stay here. Keep runtime instructions in README.md. Retain historical reports as dated evidence. Update VERSION and release notes when appropriate.

## Verify

```sh
python scripts/validate.py --write
python -X utf8 scripts/validate.py
python -X utf8 -m unittest discover -s tests -v
python -X utf8 benchmarks/evaluate.py validate
```

Review and commit the changes. From a clean dev checkout run the following.

```sh
git push origin dev
git fetch origin
python scripts/production.py
python scripts/release.py
python scripts/smoke_release.py
git rev-parse origin/main
```

Read the diff, including removals. Inspect individual changes with `git diff origin/main TREE_ID` using the printed tree. Reconcile any independent main changes into dev before proceeding. For optional migration testing add `--previous dist/gavin-agent-skills-0.1.0.zip` to smoke_release.py with the digest-pinned legacy archive. All generated test homes are disposable. Never run promotion against an untrusted source revision.

## Publish

Only with release authorization, replace REVIEWED_MAIN_SHA with the full hash just reviewed.

```sh
python scripts/production.py --publish REVIEWED_MAIN_SHA
git fetch origin
git ls-remote --symref origin HEAD refs/heads/main refs/heads/dev
git rev-parse "origin/main^{tree}"
python scripts/production.py
```

Expect matching tree IDs and an empty final diff. The publisher requires a clean checkout matching origin/dev, confirms the reviewed base, revalidates and tests the production ZIP, then creates one child of main with exactly the approved tree. A normal push rejects concurrent divergent updates. It never merges dev or force-pushes. Removed files disappear automatically. If interrupted, fetch and compare before retrying. For rollback revert the source change on dev and promote a new tested snapshot.

Run maintenance locally from dev with scripts/maintenance.py. GitHub dispatch and scheduled workflows depend on the default branch, so use dev pushes and PRs for automated checks. No hosted workflow is required to use main.
