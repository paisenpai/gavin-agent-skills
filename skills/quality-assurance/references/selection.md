# Smallest sufficient evidence

Start with the lowest layer capable of detecting the failure. Add another only for a distinct untested boundary or required release gate.

| Change | Start here | Expand when |
|---|---|---|
| Parser or calculation | Table of ordinary, missing, zero, invalid and threshold inputs. Test a valid invariant such as decode(encode(x)) for supported values. | Real serialization, locale or storage changes representation. |
| API field | Producer and consumer contract for missing, null, invalid and old payloads. | A real gateway, policy or database constraint changes the outcome. |
| State transition | Seed a disposable record and assert persisted state and emitted effects after failure and replay. | Simultaneous writers, actual queue acknowledgement or multiple services matter. |
| Interactive UI | Exercise the changed control by role and keyboard. Check focus, accessible name, loading, recovery and zoom. | Navigation or layout requires a browser. Capture matched viewport, font and data before reviewing pixel differences. |
| Release | Build once and smoke the installed artifact from a clean environment. | Packaging, OS, runtime or flags vary across supported users. |

For a bug, write the public behavior assertion first. Confirm it fails for the intended reason on the baseline. Change the smallest production seam, rerun it, then check the closest unaffected case. For example an empty-input fix must preserve zero and whitespace in valid inputs. If the old behavior cannot be rerun, disclose the weaker evidence.

Stub a remote dependency to simulate a timeout. Keep serialization, transaction or authorization real when that is the behavior being tested. Use per-test IDs, reversible fixtures and deterministic clocks. Review uncovered branches for plausible consequences. A coverage percentage cannot show that an assertion detects a wrong value.

For flakiness preserve the original failure and retry count. Compare single-worker and shuffled runs. Review [browser retry semantics](https://playwright.dev/docs/test-retries) before inferring shared state. Keep useful failing checks and report unresolved instability separately.
