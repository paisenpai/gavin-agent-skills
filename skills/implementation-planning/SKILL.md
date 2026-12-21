---
name: implementation-planning
description: Convert ambiguous features, PRDs or multi-step changes into testable delivery plans. Use for scope, sequencing, estimates or feasibility questions. Skip isolated edits with an obvious check.
---

# Implementation planning

1. Identify the actor, desired change and an observable success case. Compare with current behavior. Separate requirements from guesses and label exclusions. Surface conflicts using a concrete example that cannot satisfy both constraints.
2. Inspect the nearest working path and existing tests. For an uncertain integration, propose the smallest disposable experiment that could rule it out. Resolve expensive or irreversible unknowns early. Carry reversible assumptions explicitly.
3. Pick the smallest useful end-to-end release. For each slice record prerequisites, work, acceptance example, failure case and how to verify. Order by dependencies, then value and risk. Mark what can ship independently. Give estimate ranges with assumptions when asked.
4. For a product brief include users, outcomes, scope and success measures. For a technical spec add interfaces, ownership, migration, observability and rollback. Capture durable trade-offs in an existing decision log.
5. Check that every requirement maps to a slice and each slice serves a requirement. Remove speculative work. When implementation is requested, begin the first unblocked slice and revise the plan as evidence changes.
