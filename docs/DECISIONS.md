# Decisions · 2026-12-22

Use original, self-contained Agent Skills with flat name and description metadata. Avoid vendoring upstream packages given unclear redistribution and inconsistent dependencies. Use Python standard library and JSON for offline portability. Prefer managed copies for predictable discovery, with opt-in live links for reviewed checkouts. Use docs/HANDOVER.md as sole recovery entry.

## Delivery and operations

- Shared discovery roots reduce duplicate copies across compatible hosts. Host-specific precedence can still surface duplicates, so doctor checks filesystem state only.
- Stage replacements next to their destination to allow rollback by rename. Per-root manifests keep changes scoped. Concurrent writers and hard interruptions require manual reconciliation.
- Choose MIT for original content because all upstream candidates were evaluated without importing code. Retain a separate inventory and reevaluate license gates for future imports.
- Use a reviewed SHA-256 lock and local installer for cloud copies. Branch tips and executing downloaded installers would expose future sessions to unchecked changes.
- Keep model trials offline and manual until a comparable evaluation environment is available. Use UTF-8 bytes divided by four as an inexpensive estimate and keep it separate from model usage.
- The runtime audit adds an opt-in exact membership check while retaining additive installs. Use the shared global Antigravity path to avoid duplicate copies. Keep the native Codex probe separate from offline validation.
- The owner explicitly authorized publication of the development branch and a draft PR. GitHub had no existing branches. Publish only the authorized branch and leave creation of a separate review base to the owner.

## v0.2 decisions · 2026-12-22

- Preserve 28 packages and use conditional links. Four UI references are small enough to search directly. A separate database would add distribution and refresh costs.
- Keep Gavin as Standard plus four capabilities. Project preferences are explicit and create-only. Profile membership cannot set inference parameters.
- Keep additive installation, explicit reconciliation and the original manifests. Switch reuses synchronization and checks exact membership before closing the rollback stack. Process termination still needs manual reconciliation.
- Keep the nested-root guard. Accept an explicitly selected manifest-bearing package and use disposable independent Git fixtures. Treat native discovery and automatic routing as different measurements.

## Two usage profiles

Earlier presets combined role, experience and budget. Free is now the low-context default. Subscription inherits Free and covers general development and delivery. Former Gavin coaching is an opt-in extra. Keep the old manifests in benchmarks/legacy solely for historical scoring. Keep project-specific routing in optional local instructions, outside the global skill bodies.

[Global skill routing](USAGE_PROFILES.md) supersedes project setup for the configured agents. Eight fresh Codex routes matched. Cursor remains unconfigured.

## Branch separation

Use an exact production.txt allowlist. Keep history intact and promote a reviewed snapshot with the previous main as its only parent.

## CI portability

Use Ubuntu 24.04 for the available Python 3.9 binary. ZIP creation reads the same approved entries as promotion, with raw Git blobs, UTC commit time and fixed file modes. Only branch promotion needs Git object writes.

Resolve the package boundary as well as the destination before testing containment. macOS temporary paths can cross /var and Windows runners can use short directory aliases. Keep rejecting paths outside the resolved package.
