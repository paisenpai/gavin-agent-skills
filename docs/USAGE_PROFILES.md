# Choose a usage profile

This personal library has no paid tier. Free (default) is for free AI model allowances such as ChatGPT, Claude or Gemini. Subscription is for paid AI model access such as ChatGPT Plus or Claude Pro. Both work with any account. There is no account detection, billing change or guarantee of a particular usage limit.

Profile | Skills | Discovery estimate | Included work
---|---:|---:|---
free | 9 | 432 | Project setup, checkpoint, handover, resume, engineering decisions, debugging, testing, token and tool efficiency
subscription | 21 | 1,047 | Free plus implementation planning, agent coordination, software development, Git, code review, documentation, frontend, backend, database, cloud, CI/CD and compliance

The earlier ten profiles combined roles with usage preferences. Subscription includes engineering specialists and leaves coaching optional. Use `--extra student-workflow` on switch to restore that coverage. Other [optional specialists](SKILL_CATALOG.md) work the same way.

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

## Global skill routing

Run these commands once per machine. No project setup is required. The first previews additions. The second appends a marked block and leaves existing instruction text intact. Repeat runs skip the same rule. Start fresh agent sessions after changes.

```sh
python scripts/global_routing.py
python scripts/global_routing.py --apply
```

Default user files relative to home

- Codex uses `.codex/AGENTS.md` or its existing override.
- Claude Code uses `.claude/CLAUDE.md`.
- Gemini CLI and Antigravity share `.gemini/GEMINI.md`.
- Copilot uses `.copilot/copilot-instructions.md`.
- OpenCode uses `.config/opencode/AGENTS.md`.

For Cursor use Settings → Rules → User Rules once if the app is installed. Paste the following plain text. The installer does not edit private editor databases.

> For word meanings, abbreviations, grammar or translation answer directly without tools or skills. Otherwise read the installed lead first: competing requirements or compatibility decisions -> engineering-principles; hosting costs or providers -> cloud-engineering; bug fixes -> systematic-debugging.

Remove only the marked skill-routing block to undo. Project memory stays local. Older projects with matching guidance can keep their existing instructions. Use the optional project initializer flag `--preferences skill-routing` only where global instructions are unavailable.

## Global installation check

Two global skill directories contain the 21 Subscription packages. Codex and VS Code Copilot previously discovered all 21 in independent repositories. Global files were added after that migration. No project file was changed by the global installer.

Fresh-project verification after global routing used Codex CLI 0.179.0 with gpt-6.3-astra, low effort and read-only ephemeral sessions. Each of eight temporary repositories contained only .git before and after. Native preflights found all 21 user skills at their global paths. No local instructions or skill copies were present.

- Retention conflict, hosting comparison, bug fix, CI and privacy controls each returned the expected skill content first. The CI command batch returned nonzero after showing the skill. External hosting checks failed. This measures selection only.
- Abbreviation, pluralization and translation made no shell calls.
- Other clients have no live routing result. The Cursor application was unavailable. Global instructions are guidance and cannot guarantee selection.

## Earlier project-scoped checks

These historical trials predate the global setup. They used the optional project preference.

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

The first five use the unchanged [routing prompts](../benchmarks/routing.json). Each trial used a fresh temporary Git repository, Subscription installed locally, project-specific routing, native discovery of exactly 21 enabled custom paths and an ephemeral read-only Codex session. The requested model was gpt-6.3-astra at low effort. Global custom paths were disabled per process. The four language tasks issued no shell commands. Both hosting trials attempted external verification that failed under network restrictions. No current pricing claims are verified.

All eight matched the expected route. These observations cover the combined setup. They do not establish causation, bare-profile selection, or guaranteed behavior across clients. Changes in both project guidance and membership prevent a direct comparison with the older Comprehensive run. SHA-256 and inventories matched for 47 monitored global files.
