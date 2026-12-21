# Execution checklist

See [scope](MASTER_PROMPT.md) by phase. Remaining work for open items is the stated acceptance check unless qualified below.

Phase | Task and acceptance | Depends on | Status | Evidence or remaining work
---|---|---|---|---
1 | Inventory 30 sources with dated URLs | scope | Verified | 16 repositories, 23 discovery sources and 24 scored candidates. See research/research-progress.md for remaining uncertainty.
2 | Score and gate candidates with rationale | 1 | Verified | 16 repositories, 23 discovery sources and 24 scored candidates. See research/research-progress.md for remaining uncertainty.
3 | Map 24 topics to tested skill packages | 1 | Implemented | 28 packages passed skill-creator validation. Windows suite 12 passed, one symlink privilege skip. Junctions passed.
4 | Establish canonical package layout | scope | Implemented | 28 packages passed skill-creator validation. Windows suite 12 passed, one symlink privilege skip. Junctions passed.
5 | Validate names, descriptions and resources | 4 | Implemented | 28 packages passed skill-creator validation. Windows suite 12 passed, one symlink privilege skip. Junctions passed.
6 | Report discovery, activation and memory estimates | 5 | Verified | python scripts/validate.py passed profile, catalog, link and provenance checks. Trigger behavior needs live evaluation.
7 | Check trigger boundaries and combinations | 5 | Verified | python scripts/validate.py passed profile, catalog, link and provenance checks. Trigger behavior needs live evaluation.
8 | Resolve nine profiles and overrides | 5 | Verified | python scripts/validate.py passed profile, catalog, link and provenance checks. Trigger behavior needs live evaluation.
9 | Track shared roots and owned files | 8 | Implemented | 28 packages passed skill-creator validation. Windows suite 12 passed, one symlink privilege skip. Junctions passed.
10 | Initialize empty and existing projects | 5 | Verified | Five Windows continuity tests passed. Handover prose and live agent routing remain manual.
11 | Separate stable facts from session state | 10 | Verified | Five Windows continuity tests passed. Handover prose and live agent routing remain manual.
12 | Cover stale, dirty and missing recovery states | 11 | Verified | Five Windows continuity tests passed. Handover prose and live agent routing remain manual.
13 | Exercise reversible installs in temporary roots | 9 | Implemented | 28 packages passed skill-creator validation. Windows suite 12 passed, one symlink privilege skip. Junctions passed.
14 | Check adapter paths against official sources | 1 | Implemented | Client matrix, quick start, recovery and contribution guides pass internal link checks. Live discovery pending.
15 | Verify pinned offline and remote bootstrap | 13 | Implemented | Offline ZIP digest, traversal rejection, profile overrides and repeat install passed. Public retrieval pending publication.
16 | Run tests and provide comparable evaluation tasks | 5,13 | Implemented | 18 tests passed, symlink test skipped. CI YAML parsed. Maintenance refreshed 5 of 19 checks before rate limiting. Hosted CI and model benchmark pending.
17 | Review CI permissions and maintenance reports | 16 | Implemented | 18 tests passed, symlink test skipped. CI YAML parsed. Maintenance refreshed 5 of 19 checks before rate limiting. Hosted CI and model benchmark pending.
18 | Check attribution and license scope | 2 | Verified | python scripts/validate.py passed profile, catalog, link and provenance checks. Trigger behavior needs live evaluation.
19 | Validate links, quick start and catalog | 8,13 | Implemented | Client matrix, quick start, recovery and contribution guides pass internal link checks. Live discovery pending.
20 | Provide explicit maintenance workflow | 2 | Implemented | 18 tests passed, symlink test skipped. CI YAML parsed. Maintenance refreshed 5 of 19 checks before rate limiting. Hosted CI and model benchmark pending.
21 | Reconcile independent workstreams | scope | Implemented | Client matrix, quick start, recovery and contribution guides pass internal link checks. Live discovery pending.
22 | Record recovery steps and checkpoint history | scope | In progress | Prompt hash matched. Initial origin had no refs.
23 | Inspect diff, safety and test evidence | 16 | Pending | Awaiting implementation
24 | Audit definition of done and gaps | 1–23 | Pending | Awaiting implementation
25 | Deliver branch, report and fallback archive | 24 | Pending | Awaiting implementation
