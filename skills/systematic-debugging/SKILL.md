---
name: systematic-debugging
description: Investigate failing tests, broken APIs, performance regressions or unexpected behavior. Use when the failure mechanism is unclear, before proposing a corrective edit.
---

# systematic debugging

1. Pin expected and actual observations to an input, revision and environment. Reproduce safely on the untouched baseline. For intermittent failures count runs and record seed, timing and concurrency.
2. Find the earliest divergence. Follow a request ID across boundaries, inspect the first relevant stack frame and chained cause, compare redacted configuration, locked dependencies and data against a working case. For latency split queue, I/O and compute before optimizing.
3. Reduce to one failing case and a nearby passing control. State a hypothesis and a prediction that could disprove it. Change one variable per probe. For deterministic regressions consider bisect in a disposable clean worktree with known good and bad revisions.
4. If two probes fail to narrow the cause, stop editing. Record predictions versus results, question reproduction fidelity and move the observation point. If still stuck, request the specific missing trace or environment while continuing independent work.
5. Capture the original failure as a regression test. Patch the responsible boundary, rerun the reproduction, control and neighboring tests. Remove probes and inspect the diff.

Report the causal chain, evidence and remaining uncertainty. If reproduction fails, report the conditions tried and next discriminating observation. Keep mitigation distinct from a confirmed fix.
