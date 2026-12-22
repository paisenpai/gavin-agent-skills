---
name: tool-efficiency
description: Reduce redundant commands, noisy output and repeated agent tool failures. Skip application performance tuning and routine calls.
---

# tool efficiency

List what is already known and the smallest observation that could change the decision. Prefer a structured local parser for manifests, indexed search for definitions and a focused diff for changed behavior. Use the authorized service integration for remote state. Check current primary sources when freshness matters.

Before starting a process check existing servers, ports, caches and build inputs. Reuse only if configuration and revision match. Batch independent reads with output limits. Capture exit status separately from truncated output. Filter logs by request ID and time, redact sensitive values, count matches and inspect one representative failure.

For a missing integration, try a permitted read-only export or local equivalent and describe any loss of freshness. Distinguish transient failures from invalid inputs and permission boundaries. Retry a transient read with a bound. After uncertain writes, inspect state before repeating. Stop identical failures and change one variable or escalate the precise blocker.

Check both scope and intended effect. For text changes, read the changed wording in context once and confirm it conveys the requested meaning. Record the shortest reproducible command and what remains unknown.

For large builds, compare source, lockfile, compiler options and runtime against the last verified run. Start with the failing target, expand to its dependents when shared code changes, then run required release checks. Reuse packages only after confirming their inputs. For noisy commands capture output once, retain the producer exit code, count errors and show the first relevant block. A successful filter does not prove the command passed.
