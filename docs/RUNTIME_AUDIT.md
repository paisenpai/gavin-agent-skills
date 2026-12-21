# Runtime audit · 2026-12-22

Windows, Python 3.9.0, local Codex 0.179.0, VS Code Copilot SDK 2.0.3. Tested implementation commit `0805dd2`. The global Standard installation uses copies. No repository push was part of this audit.

## Results

Check | Evidence | Limit
---|---|---
1. Codex discovery | Native app-server skills/list returned exactly one enabled user entry per Standard name from the expected file, in two temporary Git projects. All 18 passed. | CLI and app-server sample. A running editor may cache its own list.
2. Automatic routing | Separate ephemeral Codex CLI sessions opened project-init, milestone-checkpoint, session-handover, session-resume and systematic-debugging in response to ordinary requests without explicit skill names. A spelling correction returned only the corrected word with no observed skill read. | Five positive scenarios and one negative. No general activation rate inferred.
3. Profile switch | The real global installation and temporary fixtures went Standard 18 → Student 14 → Standard 18 using --sync. Codex saw the expected set in two fresh repositories at each step. No retired name persisted. Both management manifests returned byte-for-byte to their pre-switch state. | Plain install is additive. Include desired extra managed skills explicitly when using --sync.
4. Multiple projects | The native checks used independent empty Git roots without local skills. A Python utility and a separate failing check also loaded the global skills. | No remote workspace tested.
5. Initialize | A live session created AGENTS.md and HANDOVER.md in a small Python repository while preserving source and README. Scaffold tests covered empty, existing, standard and comprehensive layouts. | The model chooses content. The helper only creates absent files.
6. Project isolation | Checkpoint and Handover each changed just the active HANDOVER.md. File hashes in an inactive project and the central skills tree stayed unchanged. The test recorded a decision about empty lists and a concrete next test. | Evidence covers observed project files and tool events.
7. Resume | An independent session recovered the pending regression test for first([]) returning None, existing IndexError and preservation of nonempty inputs. No edits. Corrected notes passed the installed Git inspector. | A Windows logging encoding failure interrupted capture of one repeat. A UTF-8 read-only rerun on a reconstructed fixture passed. Stale, dirty and missing state are also exercised by automated tests.
8. Linked updates | A temporary Windows junction reflected changed source content immediately, passed doctor and uninstalled without changing the source. | Windows symlink privileges were unavailable. The real global installation uses copies and needs explicit update.
9. Duplication | Both managed roots matched the exact 18 package trees, including helper files. Six adapters share .agents/skills. Claude Code uses .claude/skills. No additional Standard names appeared in checked alternate folders. Codex and Copilot each reported every name once. | Other clients can have different precedence.
10. Original scope | The [brief](MASTER_PROMPT.md) still matches the original SHA-256. All 25 phases appear in [progress](PROGRESS.md). The crosswalk below records what remains open. | Accounted for does not imply every external requirement has been demonstrated.

## Corrections and repeatable checks

- Existing doctor checks could pass with a superset of the requested profile. The new --exact option rejects unexpected managed entries and leaves unrelated skills alone. A negative regression test deliberately recreates the stale superset.
- The first live note recorded its commit in prose. The optional parser could not verify that format. Initialization, checkpoint and handover now request consistent labels unless local conventions conflict. On repeat the helper recognized the branch and reported a matching commit.
- Antigravity now shares the documented global .agents directory. A temporary separate set created during discovery was removed using its managed hashes. See [Google discovery priority](https://antigravity.google/docs/customization-discovery/?tab=cli).
- The bundled VS Code Copilot SDK returned 18 distinct personal skills and zero discovery errors through its discovery RPC. The standalone Copilot executable was only a launcher. Antigravity CLI 1.5.22 stopped at first-run setup. No live verification of Claude Code, Gemini CLI, Cursor or OpenCode was possible from available launchers. No external accounts were configured.
- The Codex app server logged unrelated remote plugin refresh and icon warnings. The local skill responses had zero discovery errors. Redirecting HOME alone did not isolate Codex discovery on this Windows machine. The live profile switch used a preflight check for modified and conflicting files, then restored Standard in a finally block. The checked client configuration digests and unrelated skill directory entries were unchanged.

Run from a reviewed checkout with the global profile installed. The native check launches the local CLI without requesting a model response.

```sh
python scripts/doctor.py --agent all --profile standard --exact
python scripts/check_codex.py --profile standard
python scripts/validate.py
python -m unittest discover -s tests -v
```

Clean local clone results were 22 passes, one symlink privilege skip and zero failures. Release packaging and extracted tests passed across all nine profiles. See [installation](INSTALLATION.md) for the profile switching commands.

## Master prompt crosswalk

- **1–2, 18**. [Research](../research/sources.md) lists 16 repository snapshots and 23 other discovery references. All 24 candidate scores match the weighted formula to rounding. [Provenance](../THIRD_PARTY_NOTICES.md) records original authorship. This audit checked recorded evidence, without independently reproducing every upstream observation.
- **3–7**. The [catalog](SKILL_CATALOG.md) and [routing matrix](ROUTING.md) map the 24 requested areas to 28 packages. The first five areas cover scope, planning, agent coordination and token/tool use. Areas 6–14 cover architecture through Git. Areas 15–19 cover delivery, cloud, infrastructure, controls and documentation. Area 20 uses four continuity skills. Areas 21–24 use student-workflow, technical-research, performance and ai-integration. Estimated costs remain approximate. Specialist advice and all activation boundaries have not been individually tested.
- **8–15**. Profiles, ownership, continuity and discovery are covered above. Locked offline bootstrap passed. Public retrieval, hosted environments, other OS platforms and client-specific execution remain open.
- **16–17, 20**. Local tests, [benchmark fixtures](../benchmarks/README.md), version-pinned workflows and maintenance tooling exist. The controlled 75-trial comparison, hosted CI, refreshed upstream metadata after API throttling and long-term maintenance outcomes remain open.
- **19, 21–25**. [Guides](GETTING_STARTED.md), [decisions](DECISIONS.md), [handover](HANDOVER.md), commit history, [delivery evidence](DELIVERY.md) and local release checks cover publication and recovery. The prior foundation was published. The audit fixes remain local. No claims of universal activation, full external compatibility or benchmark improvement.

Original prompt SHA-256 — `3c2fa83a300bf1de8d142dfe4af59147c05b12645c80b55a229b98de348da6d3`.
