# Overlap and routing

- **Planning and interviews** — Gather only missing decisions that change the implementation. A local spec may be enough. Write a durable decision record only for choices worth revisiting.
- **Debugging and tests** — Debugging owns reproduction and causal evidence. QA owns regression scope. For an intermittent failure, record trial counts, timeouts and observed variance before declaring resolution.
- **Review and implementation** — Start with the diff for review. Keep edits separate unless requested. Add a specialist only when a material risk needs it.
- **UI and accessibility** — Use project tokens and real content, verify small and large screens, keyboard use and focus. Keep framework and design-library guidance conditional.
- **Continuity and compression** — Retain branch, verification and outstanding work across agents. Compress replies on request without losing commands, caveats or error context.
- **Cloud and infrastructure** — Provider selection and cost belong to architecture work. State changes need their own plan and authorization. Keep provider SDK details out of default context.
- **Installation and maintenance** — Keep source evaluation separate from installation. A suggested skill must not trigger automatic network retrieval.

These groupings resolve duplicate activation and conflicting defaults identified in the [individual decisions](selection-report.md).
