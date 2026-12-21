---
name: tool-efficiency
description: Select tools and stop redundant retries in expensive, noisy or multi-step investigations. Use to streamline commands, large outputs, repeated builds or unavailable integrations.
---

# tool efficiency

List what is already known and the smallest observation that could change the decision. Prefer a structured local parser for manifests, indexed search for definitions and a focused diff for changed behavior. Use the authorized service integration for remote state. Check current primary sources when freshness matters.

Before starting a process check existing servers, ports, caches and build inputs. Reuse only if configuration and revision match. Batch independent reads with output limits. Capture exit status separately from truncated output. Filter logs by request ID and time, redact sensitive values, count matches and inspect one representative failure.

For a missing integration, try a permitted read-only export or local equivalent and describe any loss of freshness. Distinguish transient failures from invalid inputs and permission boundaries. Retry a transient read with a bound. After uncertain writes, inspect state before repeating. Stop identical failures and change one variable or escalate the precise blocker.

Verify the intended effect independently. Record the shortest reproducible command and what remains unknown.
