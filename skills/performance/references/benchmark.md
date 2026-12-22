# Design a reproducible comparison

Choose the decision threshold in advance. A checkout target might require improved end-to-end latency at unchanged arrival rate with identical totals, no increase in failures and a bounded memory cost. Capture revision pair, command, input seed, data distribution, host limits, toolchain, warmup and sampling window.

Use independent runs. Alternate baseline and candidate order to reveal drift. Reset fixtures and distinguish cold startup, warm steady state and sustained soak. If load should arrive independently of response time, schedule that arrival rate and report missed starts. Count timeouts and incorrect responses alongside completed work. Keep raw samples and inspect outliers before excluding any.

Example — 200 ms to 180 ms is 20 ms lower, or 10% relative to baseline. If repeated paired differences span both directions, investigate variance before claiming a win. Compare like statistics and show sample counts. Avoid averaging per-worker percentiles into a global percentile. Combine raw observations or compatible histograms.

Set regression thresholds from observed variation and the user budget. Repeat near-threshold failures on comparable hardware and preserve evidence. Report conditions under which a change regresses.
