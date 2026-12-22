---
name: systematic-debugging
description: Diagnose runtime errors, broken requests, hangs and failing tests. Use for bug fixes with regression tests, even small patches.
---

# systematic debugging

For a small, obvious defect, use the shortest path. Show one failing input, make the minimal correction and check a boundary case plus a typical case. For input validation, demonstrate the rejected input and an accepted control with expected outcomes. State which tests ran. Use the investigation below when the cause is unclear.

1. Pin expected and actual observations to an input, revision and environment. Reproduce safely on the untouched baseline. For intermittent failures count runs and record seed, timing and concurrency.
2. Find the earliest divergence. Follow a request ID across boundaries, inspect the first relevant stack frame and chained cause, compare redacted configuration, locked dependencies and data against a working case. For latency split queue, I/O and compute before optimizing.
3. Reduce to one failing case and a nearby passing control. State a hypothesis and a prediction that could disprove it. Change one variable per probe. For deterministic regressions consider bisect in a disposable clean worktree with known good and bad revisions.
4. If probes repeat without narrowing the cause, pause speculative edits. Record predictions versus results, question reproduction fidelity and move the observation point. If still stuck, request the specific missing trace or environment while continuing independent work.
5. Capture the original failure as a regression test. Patch the responsible boundary, rerun the reproduction, control and neighboring tests. Remove probes and inspect the diff.

Report the causal chain, evidence and remaining uncertainty. If reproduction fails, report the conditions tried and next discriminating observation. Keep mitigation distinct from a confirmed fix.

Choose one diagnostic guide when relevant.

- For changed behavior, CI-only failures or dependency drift use [regression isolation](references/regression.md).
- For UI, API, database, network and latency symptoms use [boundary probes](references/boundaries.md).
- For intermittent hangs, races or scheduling effects use [controlled interleavings](references/timing.md).
