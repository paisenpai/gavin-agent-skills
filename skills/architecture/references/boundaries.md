# Decide whether deployment must split

Map the journey as caller, command, policy, durable change, downstream effect and visible result. Annotate each edge with trust, consistency, failure behavior and accountable team. Identify which rules change together by inspecting recent changes.

Example — checkout reserves inventory and sends a receipt. Overselling violates an invariant. A delayed email can be acceptable. Keep stock updates behind one owner and commit the receipt intent with the order. Let a worker process that intent idempotently. A separate email deployment becomes useful if measured queue pressure or failure isolation justifies its operational cost.

| Option | Benefit | Evidence needed |
|---|---|---|
| Keep existing path | Minimal rollout risk | Current peak still leaves headroom and changes stay local |
| Modular monolith | In-process calls and local transactions | Dependency checks and module tests prevent cross-module writes |
| Independent service | Separate scaling or release cadence | Clear contract owner, tolerable network failure and funded operational support |

Keep business rules dependent on narrow capabilities such as reserving stock. Wire storage and HTTP adapters at startup. Test the invariant without the transport, then contract-test each adapter. Count coordinated releases and cross-module edits as maintenance signals. Compare [architecture styles](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/) against actual constraints.
