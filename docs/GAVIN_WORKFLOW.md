# Choose a usage profile

Free is the default. Choose Subscription if you regularly work across application layers or plan cloud deployments. Both work with any account. There is no account detection, billing change or guarantee of a particular usage limit.

Profile | Skills | Discovery estimate | Included work
---|---:|---:|---
free | 9 | 432 | Project setup, checkpoint, handover, resume, engineering decisions, debugging, testing, token and tool efficiency
subscription | 21 | 1,047 | Free plus implementation planning, agent coordination, software development, Git, code review, documentation, frontend, backend, database, cloud, CI/CD and compliance

The earlier ten profiles combined roles with usage preferences. Subscription carries forward Gavin except for optional coaching. Use `--extra student-workflow` on switch to restore that coverage. Other [optional specialists](SKILL_CATALOG.md) work the same way.

## Existing installation

Run from the reviewed checkout. Older Standard copies can appear as custom. Inspect additions and removals before switching. Include any extras to retain. This affects agents sharing the same directory. Unrelated unmanaged skills stay in place.

```sh
python scripts/profile.py current --agent codex
python scripts/profile.py compare free subscription
python scripts/profile.py switch subscription --agent codex --dry-run
python scripts/profile.py switch subscription --agent codex
python scripts/doctor.py --agent codex --profile subscription --exact
```

Use free instead for lower overhead. For a first installation see the [quick start](../README.md). Old manifests remain available for benchmark replay only. Update the selector when preparing a new cloud lock and pin the corresponding archive digest.

## Optional Gavin project routing

For a new application run the following from the library against the existing application directory.

```sh
python skills/project-init/scripts/initialize.py "../My App" --preferences gavin --dry-run
python skills/project-init/scripts/initialize.py "../My App" --preferences gavin
```

This creates missing project memory and adds the following guidance only when creating AGENTS.md. If the project already has instructions, review and merge the paragraph manually where appropriate. The preference is independent of installation. Start a new session in the application.

> Use concise progress. Verify changes. For word meanings, abbreviations, grammar or translation answer directly without tools or skills. Otherwise read the installed lead first: competing requirements or compatibility decisions -> engineering-principles; hosting costs or providers -> cloud-engineering; bug fixes -> systematic-debugging.

## Targeted Windows Codex trials

The [previous retests](V0.2_LIVE.md) showed that similar subjects competed for the lead and that language-only requests triggered file reads. Descriptions alone did not reliably settle these cases. The optional project guidance puts those decisions before any read. Discovery plus this preference is approximately 1,132 tokens versus the former Gavin estimate of 1,178. This comparison excludes shared project boilerplate and uses the four-byte estimate. Measured inputs below include tools and cached context.

Prompt | First successful read | CLI input tokens
---|---|---:
engineering-principles-1 | engineering-principles | 33,093
cloud-engineering-1 | cloud-engineering | 58,630
quality-assurance-3 | None | 10,635
database-3 | None | 10,636
session-handover-3 | None | 10,654
Fresh audit retention conflict | engineering-principles | 32,951
Fresh static club hosting budget | cloud-engineering | 58,153
Fresh French database translation | None | 10,650

The first five use the unchanged [routing prompts](../benchmarks/routing.json). Each trial used a fresh temporary Git repository, Subscription installed locally, Gavin project initialization, native discovery of exactly 21 enabled custom paths and an ephemeral read-only Codex session. The requested model was gpt-6.3-astra at low effort. Global custom paths were disabled per process. The four language tasks issued no shell commands. Both hosting trials attempted external verification that failed under network restrictions. No current pricing claims are verified.

All eight matched the expected route. These observations cover the combined setup. They do not establish causation, bare-profile selection, or guaranteed behavior across clients. Changes in both project guidance and membership prevent a direct comparison with the older Comprehensive run. SHA-256 and inventories matched for 47 monitored global files.
