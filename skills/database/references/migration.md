# Migrate without losing recent writes

Example change — replace free-text status with a constrained code while old workers still run.

## Before rollout

- [ ] Inventory readers, writers, exports and offline jobs. Count nulls, unknown spellings and duplicate mappings. Obtain an owner decision for ambiguous values.
- [ ] Record backup identifier, recovery point, access to keys, allowed data loss and recovery time. Restore to an isolated destination with outbound jobs disabled. Verify schema, grants, representative reads, totals and referential integrity. Measure elapsed time.
- [ ] Rehearse on comparable volume. Measure blocking time, temporary space, replication lag and throughput. Agree pause thresholds and name the rollback owner. Check engine-specific DDL transaction behavior.

## During coexistence

- [ ] Add a nullable code. Keep the original authoritative until all writers handle both fields atomically or a tested change capture path catches up.
- [ ] Backfill by indexed stable key in small transactions. Recheck the source value before updating, persist the cursor with each batch and retry skipped conflicts. Test interruption and restart.
- [ ] Reconcile mismatches across all keys, including rows behind the cursor. Compare counts by status and tenant. Stop on unexplained differences. Validate constraints before requiring new reads.
- [ ] Switch a subset of readers and compare old and new results. Monitor write latency, errors and lag. Retain the original through the rollback window and remove only after dependent jobs retire.

## If rollout fails

Pause the backfill. Switch reads back only while the old field is current. Preserve newly written codes and reconcile before reverting writers. After irreversible conversion prefer a tested forward repair. For restore, assess intervening writes and rehearse replay on a separate copy before any authorized cutover. Never overwrite live data just to test a backup.
