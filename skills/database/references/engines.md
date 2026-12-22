# Inspect the actual storage path

For tenant-scoped orders, enforce a unique parent key on tenant and customer ID and reference both columns from orders. Use non-null constraints where the relation is mandatory. Protect a stock decrement with a conditional update in a transaction and verify affected rows. Exercise simultaneous buyers and rollback on failed invoice creation.

For an order list filtered by tenant and sorted by time then ID, compare a matching composite index against the current plan. Sample large and small tenants. Measure query count, rows fetched, latency and insert cost. Inspect ORM lazy loads and joined row multiplication before changing indexes. Bound aggregate pool size across replicas, reserving capacity for maintenance. Track checkout waits and release connections before remote calls.

- **PostgreSQL**. Read [EXPLAIN guidance](https://www.postgresql.org/docs/current/using-explain.html) for the deployed release. Compare estimated and actual rows, loops, sorts and buffers on an isolated fixture. ANALYZE in EXPLAIN executes the statement. Investigate statistics and skew before forcing plan choices.
- **SQLite**. Verify foreign key enforcement on every connection. Keep write transactions short. Check reader lifetimes and checkpoint progress in [WAL mode](https://www.sqlite.org/wal.html). Use an engine-supported consistent backup, since copying a live main file alone can omit commits.
- **Redis**. Decide whether every key can be evicted. Separate disposable caches from required state. Match [eviction policy](https://redis.io/docs/latest/develop/reference/eviction/) and memory limits to that decision. Test eviction or rejected writes under pressure and measure refill load. For durable state verify persistence and recovery separately.
