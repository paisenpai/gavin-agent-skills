---
name: performance
description: Profile and optimize slow runtime paths, builds, queries, memory or network use. Use for measured resource problems and regression budgets. Skip speculative tuning without a workload.
---

# Performance

Define a user-visible target and correctness guard. Record workload, data size, concurrency, hardware, runtime, revision, build mode and cache state. Use synthetic or sanitized inputs. Keep load within authorized limits.

1. Reproduce the symptom and collect repeated baseline samples. Separate startup from steady state. Track spread and failures alongside typical latency, throughput or peak memory. Use tail percentiles only with enough samples.
2. Locate the limiting resource. Split wall time into CPU and waits. Inspect allocation lifetimes, queue depth, query plans and counts, transferred bytes, bundle composition or build traces as appropriate. Confirm the suspected bottleneck with one controlled change.
3. Change one variable. For caching specify keys, isolation, invalidation, stale tolerance and memory ceiling. Check where the cost moves under cold and warm traffic.
4. Alternate comparable baseline and candidate runs. Verify output equality and error rate. Report absolute values, relative change, variation, sample count and reproduction command. If variation obscures the difference, describe the result as inconclusive.

Retain justified changes and add a regression check with headroom for normal variance. Explain unmeasured trade-offs and rollback criteria.

## Read only as needed

- For a before-and-after claim use [benchmark design and reporting](references/benchmark.md).
- For bottleneck isolation or cache proposals use [profiling experiments](references/profiling.md).
