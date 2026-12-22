---
name: backend
description: Implement service endpoints, GraphQL resolvers, integrations, webhooks and queued work. Use when changing server contracts, permissions or retry behavior. Skip isolated storage tuning.
---

# Backend

Trace one request from route to persistence. Record caller, authenticated identity, allowed operation, resource owner, response and existing compatibility guarantees.

1. Specify input bounds, validation, stable error semantics and pagination order. Check authorization per operation and resource on the server. For nested resolvers account for repeated queries and limit expensive requests. Keep secrets and internal traces out of responses.
2. Define a transaction around the invariant. For retried writes scope the idempotency key to caller and action, store a request fingerprint, and enforce uniqueness atomically. Reject conflicting reuse. Test a lost response after commit.
3. For async delivery decide when to acknowledge. Persist work durably before acknowledging acceptance. If DB writes and publication must agree, consider a transactional outbox. Deduplicate deliveries, bound attempts, track failed jobs and document replay.
4. Set an end-to-end deadline. Retry transient, safely repeatable operations within it with backoff and jitter. Respect rate limits. Validate webhook authenticity using the provider's supported library before processing. Scope caches by access and define invalidation.
5. Test success, invalid data, denied access, concurrent duplicates and downstream timeout. Check sanitized correlation logs, latency and error counters. Update contract examples and version or migrate incompatible changes.

## Read only as needed

- For public API changes use [contracts and access decisions](references/contracts.md).
- For third-party calls, queued jobs or webhooks use [delivery and recovery](references/delivery.md).
