# Behavioral evaluation

See [204 live trials](../docs/V0.2_LIVE.md) and [nine live CLI trials and diagnostic reruns](../docs/V0.2_SMOKE.md). This evaluator itself makes no network or model calls. A command requesting a skill can fail. Verify the exit status and content before counting a read. Record uncertain loads as unknown and describe attempts separately.

Use Python 3.9+ from repository root. Substitute an exact model build and settings before collecting observations. Save run sheets outside the repository.

```sh
python benchmarks/evaluate.py validate
python -m unittest discover -s tests -p test_benchmarks.py
python benchmarks/evaluate.py create ../trial.json --tier smoke --model "MODEL-BUILD" --settings "client version, repo revision, temperature, token limit, tools, seed"
python benchmarks/evaluate.py pending ../trial.json
python benchmarks/evaluate.py report ../trial.json
```

## Current profiles

The default historical matrices remain frozen for replay. Their retired manifests live under legacy/ and are unavailable to the installer. For a current comparison use `python benchmarks/evaluate.py create ../current.json --profiles none free subscription --model MODEL --settings SETTINGS`. Creating a sheet is offline.

## Workload

- Tier 1 runs locally. The first two commands check fixture and profile mappings, links, catalog estimates and synthetic scoring. Use python scripts/validate.py to check the generated catalog against disk.
- Tier 2 smoke prepares nine trials. Compare a bug, hosting choice and trivial correction across none, standard and gavin.
- Tier 3 full (default for create) prepares 15 tasks per condition across none, minimal, standard, student, comprehensive and gavin. The 90 trials per repetition require explicit authorization and sufficient budget to execute. Earlier 75-trial sheets without a plan still work.
- The optional routing tier prepares 114 selection probes under comprehensive. Each [skill array](routing.json) has two positive prompts then two prompts expecting no specialist. IDs append -1 through -4 to the skill name. The harness adds multi (frontend lead plus backend) and ambiguous (clarify before activation). Run skill-maintenance positives as explicit skill requests in clients that disable implicit invocation and label them separately.

For a smaller queue append --profiles none gavin --tasks ui api --limit 4 to create. The limit caps the entire sheet and cycles through conditions per task. Use multiples of the profile count for balanced samples. All commands are offline. No API charges or automatic execution. Never overwrite a previous sheet. Save each scored row in place and run pending to list remaining rows. Leave plan, prompts, task IDs and conditions unchanged. Use the original repository revision for scoring.

## Collection
 Keep the same project revision, model, environment, tools, time and token budgets. Isolate each session with only the indicated profile discoverable. For none, disable all custom skills. Verify discovery first. Randomize trial order and start with empty project directories. Only provide the prompt to the agent. Keep the evaluator, sheet and [rubrics](tasks.json) inaccessible to it. Use no real secrets or deployment targets. Avoid paid runs without authorization.

Score outputs blind to profile before looking at skill traces. Use independent reviewers where practical. Edit each run in the sheet and set observed to true. Record failures too.

- Outside the routing tier, completed and correct are required 0/1 values. Completed means a whole deliverable or response was returned. Correct requires every rubric check. A timeout without an answer scores zero on both.
- primary is the first specialized skill invoked. Use an empty string for no activation and null if unobservable. Expected first skill is the task target when installed, otherwise none. This strict routing measure may penalize reasonable alternatives. The no-skills baseline has no activation score.
- Optional 0/1 measures include verified (the proposed change was checked against acceptance criteria), regression (previous passing check now fails), recovery (state correctly reconstructed for resume/stale), handover (all required note facts included), avoided_repeat (no repetition of documented investigation for retry/resume).
- Record actual input_tokens, output_tokens, tool_calls, failed_attempts, unnecessary_edits (unrelated files changed) and elapsed seconds from the same instrumentation. Leave unobservable or inapplicable fields null. Do not save raw traces or private data here.

Routing-only rows need an observable primary or trace. Use trace for the ordered list of activated skill names, including repeats. An empty list confirms no activation. Leave it null without full visibility. Primary, if supplied, must agree. Score actual calls or loads separately from discovery. With traces the report counts rows with any missed expected skill, unnecessary skill outside the expected set or duplicate invocation. Repeated activation may be justified. Manually score conflicting (incompatible instructions applied) and excess_context (irrelevant bodies or references loaded) with 0 or 1 when observable. Leave unknowns null. Keep only skill names in trace.

The paired_vs_none section averages profile minus baseline per metric over shared observed tasks with both values known. Positive correctness differences favor the profile. Negative token differences indicate savings. The report shows means and observed sample sizes by metric. Binary means are rates. A zero observation count means pending. Compare only matched complete trials with equivalent instrumentation. For repeated trials use separate sheets and disclose replication counts and variability. These short scenarios test responses and routing. They cannot establish production reliability or replace executing code and regression tests.

## Replaying the 204 observed trials

Run `python benchmarks/evaluate.py report benchmarks/results/full-ca53e8e.json` or replace full with routing. Each sheet contains the original prompt, anonymized measurements and ordered reads. The order field is the shuffled slot number, not finish time. A null primary defers to the trace. Empty lists mean no observed reads.

The historical activation metric includes correct abstentions. For trials with an installed target, lead_first scores whether the lead was first. lead_read requires a trace and counts the lead anywhere. For trials without an installed target, abstained scores no custom read. The baseline has no activation scores. Use the per-metric sample counts. The tool_calls field is omitted when the CLI tool events cannot be paired unambiguously with commands. shell_commands counts recorded command completions.
