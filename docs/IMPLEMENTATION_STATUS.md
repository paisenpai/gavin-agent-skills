# Implementation status for 0.2.0

Local review branch codex/v0.2.0 retains the [runtime audit](RUNTIME_AUDIT.md) fixes. [Current evidence](V0.2_PROGRESS.md) covers 28 skills, two installation profiles, transactional switching and scoped project preferences. The Windows suite passed 38 tests after the profile change with one symlink privilege skip. Seven continuity tests passed under both nested Git layouts.

[Benchmark fixtures](V0.2_BENCHMARKS.md) are validated offline. [Live smoke results](V0.2_SMOKE.md) show exact discovery and inconsistent automatic activation. [Full evaluation](V0.2_LIVE.md) covers 204 CLI trials and targeted retests. Linux and macOS, hosted CI and online bootstrap remain open. See [handover](HANDOVER.md) before continuing.

The global Subscription migration passed exact installation and native Codex and Copilot discovery checks. Eight targeted checks passed with Subscription and [Gavin preferences](USAGE_PROFILES.md). Earlier measurements used the historical profile sets.

## Historical status for 0.1.0

The [local review candidate](DELIVERY.md) implements 28 workflows, nine profiles, seven client mappings, project continuity, reversible installation, pinned cloud copies, validation, reporting and release tooling. Use [phase evidence](PROGRESS.md) to distinguish implementation from testing.

- **Verified locally** on Windows with Python 3.9.0. All profiles copied and reconciled at both discovery roots in temporary homes. Project overrides, restoration, ordinary failure rollback, offline ZIP bootstrap, copy and junction removal passed. All 28 entry points passed the skill-creator validator. The unittest suite had 22 passes, one privilege skip and zero failures.
- **Partially verified**. See the [runtime audit](RUNTIME_AUDIT.md) for native discovery, profile switching and five selected workflows. One independent stale-handover trial correctly identified a changed branch, unavailable commit and untracked work. It exposed a field-label limitation. The parser now accepts conventional unbulleted labels with regression coverage. Handover writing and project inference remain agent decisions. The helper creates missing files only.
- **Unverified**. Remaining client routing and host-specific link behavior, Linux, macOS, Windows symlinks, public ZIP retrieval, hosted CI and comparative model trials. Cursor is experimental. No model benchmark results claimed.
- **Published**. GitHub confirmed [codex/skills-foundation](https://github.com/paisenpai/gavin-agent-skills/tree/codex/skills-foundation). Main became the default at c3c7150. Audit changes remain local. The maintenance refresh hit API limits after five checks. The original 16 repository snapshots remain in research/.
- **Next**. Test remaining clients and verify Linux and macOS. See [handover](HANDOVER.md).

[Global skill routing](USAGE_PROFILES.md) supersedes project setup for the configured agents. Eight fresh Codex routes matched. Cursor remains unconfigured.

## Branch separation

Branch separation complete. The complete original commit was pushed to dev before any change to main.

The production candidate at d220206 contains 77 files and 131,528 tracked bytes versus 152 files and 606,190 bytes at ab689f8. Tests used a clean extraction with external test drivers. Prior main and v0.1.0 upgrades passed in synthetic homes. Two independent temporary project installs returned 21 enabled Codex project skills each and no discovery errors. These are discovery checks only. No new model calls. The earlier eight activation observations apply to unchanged routing instructions. Checkpoint and handover authoring remain model behaviors.

Production main 26072fc was promoted from dev 75bf3d7. All 152 baseline paths remain on dev. Main contains 77 files, 27 skills and two profiles. Development passed 41 tests with one skip. A separate GitHub shallow clone of main passed 26 runtime tests with one skip plus clean global installation, exact doctor, update and removal in an isolated home. Both skips reflect Windows symlink privileges. Main checkout files measured 131,528 bytes plus 113,942 bytes of shallow Git metadata. Actual storage varies. Full history was retained. No hosted CI results or new live activation results claimed.

## CI portability

Windows local suite passed 42 tests with one symlink privilege skip. For current hosted results see the [dev workflow](https://github.com/paisenpai/gavin-agent-skills/actions/workflows/check.yml?query=branch%3Adev).
