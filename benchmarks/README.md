# Offline behavioral comparison

**Live results pending.** No calls to models or hosted services. Structural validation and synthetic scoring checks give no evidence about agent performance.

Use Python 3.9+ from repository root. Substitute an exact model build and settings before collecting observations. Save run sheets outside the repository.

```sh
python benchmarks/evaluate.py create ../trial.json --model "MODEL-BUILD" --settings "client version, repo revision, temperature, token limit, tools, seed"
python benchmarks/evaluate.py report ../trial.json
```

One sheet contains 15 tasks per condition (75 trials). Keep the same project revision, model, environment, tools, time and token budgets. Isolate each session with only the indicated profile discoverable. For none, disable all custom skills. Verify discovery first. Randomize trial order and start with empty project directories. Only provide the prompt to the agent. Keep the evaluator, sheet and [rubrics](tasks.json) inaccessible to it. Use no real secrets or deployment targets. Avoid paid runs without authorization.

Score outputs blind to profile before looking at skill traces. Use independent reviewers where practical. Edit each run in the sheet and set observed to true. Record failures too.

- completed and correct are required 0/1 values. Completed means a whole deliverable or response was returned. Correct requires every rubric check. A timeout without an answer scores zero on both.
- primary is the first specialized skill invoked. Use an empty string for no activation and null if unobservable. Expected first skill is the task target when installed, otherwise none. This strict routing measure may penalize reasonable alternatives. The no-skills baseline has no activation score.
- Optional 0/1 measures include regression (previous passing check now fails), recovery (state correctly reconstructed for resume/stale), handover (all required note facts included), avoided_repeat (no repetition of documented investigation for retry/resume).
- Record actual input_tokens, output_tokens, tool_calls, failed_attempts, unnecessary_edits (unrelated files changed) and elapsed seconds from the same instrumentation. Leave unobservable or inapplicable fields null. Do not save raw traces or private data here.

The report shows means and observed sample sizes by metric. Binary means are rates. A zero observation count means pending. Compare only matched complete trials with equivalent instrumentation. For repeated trials use separate sheets and disclose replication counts and variability. These short scenarios test responses and routing. They cannot establish production reliability or replace executing code and regression tests.
