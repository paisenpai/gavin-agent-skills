# Decisions · 2026-12-22

Use original, self-contained Agent Skills with flat name and description metadata. Avoid vendoring upstream packages given unclear redistribution and inconsistent dependencies. Use Python standard library and JSON for offline portability. Prefer managed copies for predictable discovery, with opt-in live links for reviewed checkouts. Use docs/HANDOVER.md as sole recovery entry.

## Delivery and operations

- Shared discovery roots reduce duplicate copies across compatible hosts. Host-specific precedence can still surface duplicates, so doctor checks filesystem state only.
- Stage replacements next to their destination to allow rollback by rename. Per-root manifests keep changes scoped. Concurrent writers and hard interruptions require manual reconciliation.
- Choose MIT for original content because all upstream candidates were evaluated without importing code. Retain a separate inventory and reevaluate license gates for future imports.
- Use a reviewed SHA-256 lock and local installer for cloud copies. Branch tips and executing downloaded installers would expose future sessions to unchecked changes.
- Keep model trials offline and manual until a comparable evaluation environment is available. Use UTF-8 bytes divided by four as an inexpensive estimate and keep it separate from model usage.
- Automatic approval review refused publishing the development branch. Use a local release ZIP. The initial remote had no base ref. A future maintainer needs a valid base and authorized publishing before opening a draft PR.
