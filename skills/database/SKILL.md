---
name: database
description: Design schemas, optimize queries, migrate or recover data, and build repeatable imports or exports. Skip ordinary endpoint wiring and language-only requests about words.
---

# Database

Start with the actual engine and version, access patterns, data volume, ownership, retention and consistency needs. Identify the authoritative record. Compare a local SQLite file, shared relational service such as PostgreSQL or a cache such as Redis only where constraints call for a choice.

- Model relationships and invariants using keys, constraints, nullability and transaction boundaries. Normalize first. Document who reconciles duplicated values. Test conflicting writers and bound connection use.
- For slow reads inspect emitted SQL and query counts, including ORM loops. Compare plans on representative data in a safe environment. Match indexes to filters, joins and ordering, then measure read latency, storage and write costs. Avoid executing mutating plan analysis on live data.
- For migrations verify restore on an isolated copy. Estimate locks and disk headroom. Expand compatibly, deploy tolerant readers and writers, backfill in restartable batches, reconcile results and switch reads. Retire old fields only after rollback needs expire. Identify changes requiring restore or a forward fix.
- For ETL define encoding, timezone, schema, allowed fields and a durable cursor. Stage records, validate counts and totals, quarantine invalid rows safely, and test replay without duplication.

Report the verified invariants, engine, evidence and recovery procedure. Keep real customer records out of fixtures.

## Read only as needed

- For schema changes and recovery use the [migration and restore checklist](references/migration.md).
- For integrity, query plans or capacity use [engine-specific checks](references/engines.md).
