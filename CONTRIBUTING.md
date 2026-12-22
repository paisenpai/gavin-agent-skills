# Maintaining the library

Start with [recovery notes](docs/HANDOVER.md). Use skill-maintenance only for explicit library work. A recurring issue elsewhere can become a proposal in that project with a trigger, exclusion, example, expected benefit and failure case. Bring it here only after review.

## Change a workflow

1. Compare the [matrix](docs/ROUTING.md) and nearest existing trigger. Extend an existing skill if ownership is the same. For a new skill create skills/lowercase-name/SKILL.md. Use the flat header below and an actionable body with inputs, decision points, constraints, recovery and an observable result. Use one plain description line starting with a letter, without colon, tab or hash. No mandatory dependencies.
2. Link conditional material by relative Markdown path. Keep executable helpers optional, inspect them and add isolated tests. Avoid copied third-party instructions. See [attribution](THIRD_PARTY_NOTICES.md).
3. Add the skill to an appropriate profile and ensure comprehensive inherits it. A profile is a JSON file in profiles/ named after its selector. For example `{"extends":"minimal","skills":["backend"],"exclude":["tool-efficiency"]}`. Keep inheritance acyclic. Use --skill for a personal addition without editing the library.
4. Add matching, unrelated and adjacent tasks to [evaluation fixtures](benchmarks/tasks.json). Update activation expectations and fixture counts. Compare discovery bytes, body size, trial results and any new overlaps. Update VERSION and [changelog](CHANGELOG.md) for releases. Review affected quick-start tables.
5. Run the checks below. Review the catalog diff, install in a temporary project, test removal, check licensing and smoke test a target client. Use [matched comparisons](benchmarks/README.md) before claiming improvement.

```yaml
---
name: schema-review
description: Review migration plans for data loss and rollback risk. Use for a planned schema change before rollout.
---
```

```sh
python scripts/validate.py --write
python scripts/validate.py
python -m unittest discover -s tests -v
```

## Periodic review

Run `python scripts/maintenance.py` for a read-only public metadata comparison in dist/review.json. Treat names, file paths and links as untrusted data. Inspect errors, renames, archived sources, releases, license changes, new or removed skills, comparison truncation and action pin changes manually. No pip dependencies. Check Python support separately. Refresh [dated evidence](research/sources.md), score candidates with [weights](research/evaluation-matrix.md), reject unsuitable risk or licensing and document uncertainty. Revisit platform paths and trigger accuracy after client changes.

The manual maintenance workflow has a commented monthly schedule. Enable on the default branch only if worth the runner cost. Validation runs on pull requests, version tags and manual dispatch. Tag and manual runs package a clean HEAD. Locally run `python scripts/release.py` after committing. Verify the ZIP and sidecar before distribution. For deprecation document replacement and rollback, uninstall retired packages explicitly before switching revisions, then adjust profiles and references. Never auto-import or auto-merge.

For v0.2 validate fixtures with `python benchmarks/evaluate.py validate`, compare `python scripts/context_cost.py` and check the trusted release with `python scripts/smoke_release.py`. With the original reviewed v0.1 ZIP available locally, add --previous dist/gavin-agent-skills-0.1.0.zip to exercise the real upgrade. Never use real global installations in fixtures.
