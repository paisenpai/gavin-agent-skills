# From request to executable slice

Use just the first row for a small request. For a larger feature fill the remaining rows only where they change decisions.

| Decision | Example for an export feature |
|---|---|
| Outcome and proof | An account owner downloads one visible invoice as CSV. A different account cannot retrieve it. Verify both through the endpoint. |
| Product boundary | Users need offline reconciliation. Exclude scheduled sends and bulk exports. Measure valid file completion without storing row contents. |
| Unknown | The existing client may buffer large responses. Test a representative maximum in a disposable environment before promising a limit. |
| Contract | Reuse authenticated invoice access. Define columns, units, encoding, formula handling and stable failure semantics. Keep old clients working. |
| Architecture | Prefer current service and streaming until representative measurements justify background jobs. Name owner and revisit trigger. |
| Cutover | Add optional state, support both readers, backfill with counts, then switch. Keep old read path until consistency and rollback checks pass. |
| Release | Track completion, latency and denied requests. Disable the entry point if cross-account isolation or output checks fail. |

For each slice write actor → action → observable result, prerequisites, affected interface, negative case, command and rollback. Example order for this request:

1. Through one existing UI path, export one permitted record. First demonstrate that the permission test would catch the wrong account.
2. Add boundary cases and a user-visible retry after an interrupted stream. Check the client discards partial output.
3. Only if requested and within measured limits, widen selection. Reassess authorization across mixed ownership.

A slice is ready when its prerequisites and proof are known. Mark estimates conditional on unknowns. Move durable decisions to the project's decision record. Discard steps that cannot affect an acceptance case or material risk.
