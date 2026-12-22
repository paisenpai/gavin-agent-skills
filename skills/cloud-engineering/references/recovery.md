# Trace one request and one recovery

1. Draw DNS to TLS termination, edge cache, origin and storage. Check certificate names, origin access, negative caching and record lifetimes. Keep private responses out of shared caches. Test the new endpoint before switching records and retain the old route through propagation.
2. Separate production identities, secrets, databases and object prefixes from preview environments. Grant the runtime only required operations. Verify a preview identity cannot read production data using authorized fixtures.
3. Map each failure domain. Multiple application replicas may still depend on one database zone. Check failover connection recovery, replication lag and spare capacity. Monitor synthetic requests, error rates, tail latency and saturation. Set owner and escalation for sustained degradation.
4. Restore snapshots and object versions into an isolated environment. Compare checksums, access rules and business totals. Measure last recovered write and time to serve. Practice provider exit with a portable export and a documented mapping for managed queues, identity and scheduled work.
5. After approved cutover check writes on both routes before rollback. Retire stale credentials, DNS records, reserved addresses, unattached disks, preview deployments and retained logs according to ownership and retention rules. Reconcile the next usage report.
