# Diagnose the first failed boundary

1. Compare a passing run with the failed revision, runner image, event, branch, job graph and cache key. For a missing GitHub Actions check inspect event filters, skipped prerequisites and concurrency cancellation. For GitLab CI compare workflow rules with job rules and required needs. Simulate branch, merge request and tag pipelines before changing triggers.
2. If the job never starts, check runner tags, capacity and protected environment restrictions. For a denied operation determine the minimum permission and whether the event is trusted. Keep fork validation isolated even if it cannot publish.
3. For build drift reproduce from a clean checkout with pinned tools and locked dependencies. Compare a cold run and cache hit. Cache downloaded packages separately from verified artifacts. Measure transfer time against install savings. Limit expensive matrices to meaningful combinations while preserving branch protections.
4. For intermittent failures capture the seed, shard, timing and service readiness. Repeat with the same inputs and a single worker. Keep the original failure visible. Limit retries to identified transient infrastructure faults.

## Promote a tested build

For a stable public API evaluate fixes, compatible additions and breaking changes against [Semantic Versioning](https://semver.org/). Check consumer fixtures, release notes and the exact tag target. Attach checksums and build provenance. Restrict artifact access and keep rollback versions past the observation window.

Deploy the verified digest to staging. Exercise a representative authenticated read and safe write, then compare errors, latency and resource pressure with baseline. For a canary define minimum traffic and stop criteria before promotion. On regression stop rollout, restore compatible traffic routing or the prior digest and verify data consistency. Escalate incompatible writes before reverting schema.
