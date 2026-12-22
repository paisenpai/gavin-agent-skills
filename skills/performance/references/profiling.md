# Match the experiment to the symptom

Start with [latency, traffic, errors and saturation](https://sre.google/sre-book/monitoring-distributed-systems/). Trace a slow request beside a typical one. Keep profiling overhead out of final timings.

- **CPU or waiting**. Compare wall time with sampled CPU stacks and blocked spans. For a saturated core, remove one suspected conversion on a fixture and compare output. For idle CPU, inspect locks, pool waits and downstream latency before adding workers.
- **Memory**. Repeat a fixed batch, let work drain and compare retained objects after equivalent collection points. Separate temporary allocation churn, retained heap and native resident growth. Protect dumps as sensitive data.
- **Queries**. Count statements per request as result size grows. Compare batched and joined paths for round trips, row multiplication, plan changes and total bytes.
- **Network and builds**. Separate connection setup, server wait, transfer and parsing. Compare compressed and decoded bytes and requests on the critical path. For builds profile clean and incremental runs separately and confirm cache hits produce equivalent artifacts.
- **Caching**. Estimate saved origin work against lookup, serialization and invalidation costs. Bound entries by bytes. Partition by access scope and version. Test cold misses, synchronized expiry, revoked access and origin failure. Reject the cache if the correctness contract cannot tolerate its stale window.
