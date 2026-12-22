# Diagnose intermittence and concurrency

Capture failures per attempt with a fixed revision and recorded seed, order, worker count and time source. Separate first-run failures from retries. Preserve traces from both a pass and a failure. A silent final log line is not proof of a hang at that location.

- Isolate one test, then run it after suspected predecessors. Swap order and use independent fixtures. If serial execution alone works, test shared ports, paths, database keys and environment mutations.
- To reproduce a lost update, start two operations on a disposable record. Hold both after read, release one to commit, then release the other. Assert the final invariant and both observable responses. Repeat with cancellation at the boundary. Prefer barriers and controlled clocks to longer sleeps.
- For a stall collect successive stack snapshots and queue progress. Distinguish waiting on an unavailable resource, lock order cycles and active retry loops. Verify ownership and cleanup on every exit.
- For expiry issues test just before, at and after the cutoff. Control clock and timezone independently. Use monotonic elapsed time where supported.

Retain the deterministic interleaving as the regression check. Repeat the original workload under comparable conditions and report both counts. A single passing retry cannot establish reliability. See [pytest flakiness guidance](https://docs.pytest.org/en/stable/explanation/flaky.html).
