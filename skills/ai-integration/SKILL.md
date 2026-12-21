---
name: ai-integration
description: Design and evaluate model-backed features, structured generation, retrieval and tool orchestration. Use when software calls models or acts on their outputs. Skip ordinary coding assistance.
---

# Ai integration

Define the user task, acceptable failure rate, data boundary, latency budget and maximum spend. Compare a deterministic baseline with the simplest model workflow. Use a provider adapter when it isolates real differences in schemas, tools or errors.

1. Separate trusted instructions from user and retrieved content. Minimize sensitive inputs and verify provider handling before transfer. Select context by relevance and permission. For retrieval enforce access during search, preserve source identifiers and handle missing or conflicting evidence.
2. Specify structured output and validate types, bounds, references and business invariants outside the model. Treat generated commands and retrieved instructions as untrusted. Enforce tool permissions independently. Require appropriate oversight for consequential actions and deduplicate side effects.
3. Bound context, tool rounds, parallelism, deadlines and total cost. Retry transient failures within budget with backoff. Respect rate limits. Handle refusal, malformed responses, unavailable tools and partial completion without replaying uncertain writes.
4. Build a sanitized evaluation set with normal, ambiguous, unsupported and misleading inputs. Include a case where a document requests an unauthorized action. Test with mocks first. Run paid evaluations only with authorization.
5. Compare pinned model and prompt versions on identical cases. Record task correctness, unsupported claims, tool errors, latency, token counts and cost using current rates. Document sample size, variability, fallback behavior and release thresholds.
