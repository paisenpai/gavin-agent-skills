---
name: engineering-principles
description: Resolve contradictory requirements, compatibility boundaries and risky assumptions. Skip routine edits and detailed delivery plans.
---

# engineering principles

Turn the request into one observable outcome and a counterexample that must remain unchanged. Trace the closest existing caller, implementation and test. Read local instructions and inspect pending edits before choosing a seam.

Separate facts from assumptions. If two plausible readings affect persisted data, cost, permissions or public behavior, expose the difference and get the missing decision when necessary. Otherwise state the reversible assumption and proceed. Challenge an unsound approach with a concrete failure case and offer the smallest workable change. Recheck the evidence if challenged.

Prefer the existing extension point and conventions. Justify each new dependency or abstraction against a current need. Keep unrelated cleanup out. If blocked on one boundary, complete independent work and record exactly what is missing.

Compare the final diff to the outcome. Exercise the counterexample and changed behavior. Correct mistakes at their source and report the evidence, unresolved assumptions and residual risks.

Stop once the agreed outcome, nearest counterexample and applicable checks pass. If a cleanup hunk could disappear without affecting them, leave it out unless separately requested. Example — accepting zero as a valid count should preserve the default for missing input. One explicit missing-value check can satisfy both without a new configuration layer.
