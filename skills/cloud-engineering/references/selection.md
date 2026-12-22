# Compare deployable options

Reject options that fail residency, runtime, persistent storage or recovery constraints. Then compare expected monthly cost, setup steps, on-call effort, deployment complexity and portability. Record a disqualifier for each rejected option.

| Workload | First candidate | Check before choosing |
|---|---|---|
| Coursework demo | Local service with fixtures or static export | Can assessors access it without shared credentials or a live backend? |
| Sporadic API | Serverless function with managed database | Cold latency, maximum execution time, connection bursts and idle database cost |
| Long-running worker | Managed container | Minimum replicas, shutdown deadline, queue visibility and storage lifetime |
| Custom system packages | VM | Patching, backup owner, fixed idle capacity and failover effort |

Estimate requests from active users times sessions times calls. For 500 daily sessions fetching 2 MB each over 30 days, model 30 GB delivered before overhead. Separate origin transfer from edge delivery and check billing units. Add compute duration or instance hours, operations, stored GB-months, logs, snapshots, recovery traffic and fixed charges. Apply allowances once at the correct account scope.

Before quoting rates verify official current pricing and free-tier conditions, including student eligibility, expiration, commercial restrictions, overages and payment requirements. Compare after credits expire. Set escalating budget alerts with a named recipient. Document how to suspend optional workloads without losing data. Provision paid resources only with authorization.
