# Handle ambiguous outcomes

Keep provider credentials and protocol translation in an adapter. Validate endpoint configuration at startup. Map provider results to domain outcomes including unknown completion. Bound response size and validate returned fields before persisting.

For a signed delivery verify the original payload and freshness per provider guidance. Resolve the destination account from trusted configuration. Store the delivery ID under a unique provider and account scope alongside durable work. Acknowledge only after commit. Duplicate delivery should find the existing record. For reordered updates compare resource versions or fetch current authoritative state.

A worker can crash after an external write and before recording success. Pass a stable operation key when supported. Otherwise reconcile by external reference or queue manual review before replay. Use leases with expiry, bound attempts and isolate permanent failures. Test crashes at both commit boundaries and track oldest pending age, retry volume and quarantined items.

For a two-second request reserving 400ms for local work, all dependency waits, attempts and delays share 1600ms. Propagate remaining time and cancellation. Avoid retries at multiple layers. Separate timeout, refusal and malformed response in redacted traces.

Cache public lookup results by version and locale where staleness is acceptable. For restricted results recheck permissions, isolate tenant and visibility, and test revocation. Bound cache size and concurrent refreshes. Verify origin capacity when caching fails.
