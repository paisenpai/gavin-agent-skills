---
name: architecture
description: Evaluate system boundaries, scaling needs, architectural migrations and design trade-offs. Use for durable technical decisions across components. Skip local implementation choices.
---

# Architecture

1. Identify the most important user journey and constraints on latency, availability, consistency, retention, cost and team ownership. Separate observed load from projections. Trace data, trust boundaries, dependencies and failure propagation.
2. Compare keeping the current design with the simplest viable change. Try a module with a clear interface before splitting deployment. Justify a service by independent scaling, isolation or ownership and price the extra network, deployment and support work.
3. Define domain invariants and who owns writes. Keep policy independent of transport details where that simplifies testing. For events specify schema evolution, ordering, duplicate handling and reconciliation. For caches define stale tolerance, invalidation and behavior on a miss storm.
4. Walk a normal request and a partial outage. Bound queues, deadlines and retries. Identify the first saturated resource and a measurement or prototype that could reverse the decision.
5. Record a short decision with context, options, trade-offs, selected approach, residual debt and revisit trigger. For migrations include coexistence, traffic cutover, monitoring and a rollback point.

Validate the proposal against the original constraints and the hardest failure scenario. Flag estimates that still require measurement.

## Read only as needed

- For a proposed service split use [module and service boundaries](references/boundaries.md).
- For scaling or migration use [capacity and failure review](references/failure.md).
