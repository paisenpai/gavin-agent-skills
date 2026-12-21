---
name: software-development
description: Implement or refactor nontrivial general-purpose code, libraries and command-line tools using existing language conventions. Use for behavior or API changes without a more specific domain workflow.
---

# Software development

1. Find the nearest comparable code, callers, tests and actual toolchain versions. Run a focused baseline. For a refactor capture public outputs, side effects and error behavior before moving code.
2. Define accepted inputs and failure semantics at the boundary. Preserve public signatures, configuration precedence and defaults. If compatibility must break, specify a transition period or migration example.
3. Keep the change local. Reuse project abstractions and package manager. Check direct and transitive costs before adding dependencies. Keep lockfiles consistent. Isolate external effects so failures can be simulated.
4. Account for partial writes, cancellation and cleanup. Give shared state one owner or guard the full invariant. Keep secrets out of diagnostics. Follow local translation, locale and time conventions for user-visible values.
5. Exercise a normal case, a boundary and a realistic failure via the public entry. Run affected build, type and lint checks. Test both states of a feature flag and record when to remove it. Review the diff for incidental churn.

For language-specific failure cases select only the applicable row in [runtime checks](references/runtime.md). Report behavior changes, verification and migration needs.
