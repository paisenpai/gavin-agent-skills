# Find the first incorrect observation

Choose the row nearest the last known good signal. Follow one correlation ID. Keep timestamps, units, outcome, revision and elapsed time. Omit credentials, payloads and sensitive identifiers.

| Symptom | Distinguishing probe | Interpretation |
|---|---|---|
| Old results after typing | Log request sequence and applied response sequence. Delay the first response past the second. | Correct network data with a late state write points to ordering. Test cancellation and stale guards. |
| UI shows success after rejection | Compare wire status, decoded domain result, cache and rendered view. | A successful transport can carry a domain error. Verify invalidation and undo of optimistic state. |
| Request returns 500 | Replay a sanitized minimal request in an isolated service. Trace ingress, validation, authorization, dependency and persistence spans. | Compare first thrown cause with translated error. Keep denied input distinct from backend unavailability. |
| Query hangs | Compare time to obtain a connection, lock waits and execution time. Inspect actual SQL and a read-only plan on representative data. | A saturated pool may hide a leaked transaction. Verify release on cancellation before raising limits. |
| Service unreachable | Check target host, resolved address from the calling environment, route, listener, certificate identity, proxy and HTTP response. | Separate name resolution from connection, TLS and application failures. Never bypass trust or access controls. |
| Slow only after deploy | Compare equivalent traffic, build and cache state. Separate queue time, network round trips, CPU and storage. | Follow the first growing segment. Confirm with a controlled reduction and stable output. |

For repeated unsuccessful fixes list each prediction and actual result. Remove unsupported edits you own. Move the probe across one boundary or obtain the missing environment. Share the smallest reproduction and the next disconfirming test.
