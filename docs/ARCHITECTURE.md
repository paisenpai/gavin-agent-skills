# Architecture

Source of truth flows from skills/NAME/SKILL.md through JSON profiles and adapters/paths.json into managed discovery folders. Each entry point is usable independently. Only referenced helpers and templates travel with their skill. Keep session state in the consuming project.

Profile inheritance resolves parents first, adds skills and subtracts exclusions. Command-line additions and exclusions apply last. A single manifest per discovery root records versions, relative file trees with SHA-256 digests for copies or exact link targets. Linked contents intentionally follow the source checkout. The installer stages siblings on the destination volume, records inverse renames, then replaces the manifest. On ordinary exceptions it unwinds across both roots, including errors during the final exact check for a synchronized profile. No daemon, network or elevated account is needed for copies.

Trust only reviewed sources, manifests and destination roots. This design assumes a single writer. Process termination, power failure or filesystem failure during rollback may require manual recovery. Preserve temporary directories, compare old and new manifests and backups, and inspect ownership before retrying. Never run against a project you do not trust. Do not commit machine-specific manifests, backups or links.

For cloud environments the trusted local bootstrap reads an independently reviewed ZIP digest, loads only data under the allowed prefixes and forces copies. Bundled helpers remain executable by future agents, so review their contents before pinning. The lock digest authenticates the bytes only to the extent that the lock itself is trusted.

## Selective loading

Load name and description first. Open a single relevant entry point and follow a direct relative link only when its condition applies. Reference text, templates and optional scripts travel in the same package. Validate links and reviewed metadata budgets on every build. No index or background service is required. The profile CLI reads the same manifests as install.py. Rollback covers exceptions and handled interrupts across directories. It cannot recover a power loss automatically.
