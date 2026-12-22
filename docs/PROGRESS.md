# Execution checklist

See [runtime audit](RUNTIME_AUDIT.md) for post-release evidence. See [scope](MASTER_PROMPT.md) by phase. Remaining work for open items is the stated acceptance check unless qualified below.

Phase | Task and acceptance | Depends on | Status | Evidence or remaining work
---|---|---|---|---
1 | Inventory 30 sources with dated URLs | scope | Verified | 16 repositories, 23 discovery sources and 24 scored candidates. See research/research-progress.md for remaining uncertainty.
2 | Score and gate candidates with rationale | 1 | Verified | 16 repositories, 23 discovery sources and 24 scored candidates. See research/research-progress.md for remaining uncertainty.
3 | Map 24 topics to tested skill packages | 1 | Implemented | 28 skills cover all topic groups. See ROUTING.md. Five workflows sampled live.
4 | Establish canonical package layout | scope | Verified | 28 packages passed skill-creator and local structural checks.
5 | Validate names, descriptions and resources | 4 | Verified | 28 packages passed skill-creator and local structural checks.
6 | Report discovery, activation and memory estimates | 5 | Verified | Generated estimates in SKILL_CATALOG.md checked for drift.
7 | Check trigger boundaries and combinations | 5 | Implemented | Routing and exclusions documented. Five Codex skill selections and one negative case observed. Controlled comparisons pending.
8 | Resolve nine profiles and overrides | 5 | Verified | python scripts/validate.py passed profile, catalog, link and provenance checks. Standard to Student and back passed with --sync in temporary homes.
9 | Track shared roots and owned files | 8 | Verified | Nine profiles exercised in temporary homes. Live Codex confirmed 18 → 14 → 18. Copies, Windows junctions and rollback passed. Symlinks skipped.
10 | Initialize empty and existing projects | 5 | Verified | Five Windows continuity tests passed. Live Codex continuity verified on a sample project.
11 | Separate stable facts from session state | 10 | Verified | Five Windows continuity tests passed. Live Codex continuity verified on a sample project.
12 | Cover stale, dirty and missing recovery states | 11 | Verified | Five Windows continuity tests passed. Live Codex continuity verified on a sample project.
13 | Exercise reversible installs in temporary roots | 9 | Verified | Nine profiles exercised in temporary homes. Live Codex confirmed 18 → 14 → 18. Copies, Windows junctions and rollback passed. Symlinks skipped.
14 | Check adapter paths against official sources | 1 | Implemented | Codex and Copilot SDK discovery verified. Other clients pending. Cursor experimental.
15 | Verify pinned offline and remote bootstrap | 13 | Implemented | Offline ZIP digest, traversal rejection, profile overrides and repeat install passed. Public retrieval untested.
16 | Run tests and provide comparable evaluation tasks | 5,13 | Implemented | 23 Windows tests, 22 passed and one skip. Five-condition evaluation harness ready. Live results pending.
17 | Review CI permissions and maintenance reports | 16 | Implemented | Workflow YAML parsed, pins checked. Hosted execution pending.
18 | Check attribution and license scope | 2 | Verified | Original packages only. Snapshot revisions matched license records.
19 | Validate links, quick start and catalog | 8,13 | Verified | Linked guides, recovery notes and extracted package checks passed.
20 | Provide explicit maintenance workflow | 2 | Implemented | Maintenance reported rate limit after five refreshes. Retry when quota resets.
21 | Reconcile independent workstreams | scope | Verified | Linked guides, recovery notes and extracted package checks passed.
22 | Record recovery steps and checkpoint history | scope | Verified | Linked guides, recovery notes and extracted package checks passed.
23 | Inspect diff, safety and test evidence | 16 | Verified | Reviewed staged changes, checked common secret patterns, tested archive. See delivery report for outstanding external checks.
24 | Audit definition of done and gaps | 1–23 | Verified | Reviewed staged changes, checked common secret patterns, tested archive. See delivery report for outstanding external checks.
25 | Deliver branch, report and fallback archive | 24 | Verified | GitHub confirmed 307b525 on [codex/skills-foundation](https://github.com/paisenpai/gavin-agent-skills/tree/codex/skills-foundation). ZIP smoke checks passed. Main was subsequently created at c3c7150. No source difference at that point.

## Enhancement

Track current work in the [v0.2 checklist](V0.2_PROGRESS.md). This table retains the v0.1 baseline.

Current follow-up — [two usage profiles and targeted routing checks](USAGE_PROFILES.md).

Global follow-up — [Subscription migration and discovery checks](USAGE_PROFILES.md#global-installation-check).

[Global skill routing](USAGE_PROFILES.md) supersedes project setup for the configured agents. Eight fresh Codex routes matched. Cursor remains unconfigured.

## Branch separation

- [x] Verified remote dev backup at ab689f8. Classified all 152 files and 28 skills.
- [x] Validate isolated release, exact membership, upgrades and native discovery.
- [x] Published main 26072fc and verified independent shallow clones of main and dev.

- [x] Build the approved tree in a disposable index. Validate the actual archive and run external runtime tests.

## CI portability

- [x] Pin the legacy interpreter runner and exercise byte-for-byte packaging twice. Check the dev push in GitHub Actions before treating hosted validation as complete.

- [x] Reproduced the runner path alias rejection locally. Added coverage for a valid internal link and a real escape.
