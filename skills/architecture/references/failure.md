# Walk a peak and a partial outage

Estimate dependency load from requests per second, fan-out, misses and retry attempts. At 80 requests per second and four reads each, an empty cache exposes 320 reads per second before retries. Check connection occupancy, hot keys and lock contention with representative data. Measure queue growth and drain time after the burst.

Trace a slow dependency through thread pools, deadlines and upstream retries. Specify which reads may be stale, which writes must stop and who reconciles uncertain results. Test delayed events, duplicates, version skew and loss of one replica. Compare recovery with the user's acceptable downtime and data loss.

For a migration keep a single write authority. Shadow reads only where side effects and data handling permit. Compare results, move a bounded cohort, then examine errors, divergence and cost. Define a rollback route for writes made after cutover. Record the decision, rejected options, owner and a measurable reconsideration trigger such as sustained queue delay above the service objective.
