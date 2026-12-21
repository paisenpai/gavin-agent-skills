# Research sources · 2026-12-22 local

## Repository snapshots

Read-only GitHub REST queries covered repository metadata, latest stable release and default branch head. Pinned README files and selected skill descriptions were inspected as untrusted text. No external scripts were run. A dash denotes unavailable repository-level detection or no latest release returned (404). [Full data](repository-inventory.json) includes stars, forks, activity timestamps, unresolved issue and PR counts, archived status and revisions.

| Repository at review | Stars | Latest release | GitHub license |
|---|---:|---|---|
| [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | 210556 | — | — |
| [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | 341813 | v7.1.0 | MIT |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | 242432 | — | — |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | 354601 | v1.3.2 | MIT |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/80b938ed4c823726fc5bc43bd69fb4c2e7b5ef14) | 166452 | v2.15.0 | MIT |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97) | 128055 | v5.1.0 | Apache-2.0 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/6d9652ef3c1d10676d2bd61284e66c86cd3c6b41) | 126066 | 0.6.20 | MIT |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb) | 132047 | v2.6.0 | MIT |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills/tree/be2a406907dbc61b73e6827ded415c96139d13a2) | 82035 | — | — |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/658a9d0ff51e087300d864d8fa3569426337f997) | 67349 | v0.5.0 | MIT |
| [openai/skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) | 30656 | — | — |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97) | 36200 | agent-skills-18e8440f8e9eebe072fe1617bf19af957e942a97 | — |
| [agentskills/agentskills](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e) | 28333 | — | Apache-2.0 |
| [microsoft/skills](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73) | 3366 | — | MIT |
| [cloudflare/skills](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad) | 3751 | — | Apache-2.0 |
| [github/awesome-copilot](https://github.com/github/awesome-copilot/tree/ff621dadd3b03a0494ee6cc1ed6a51972288839f) | 42322 | — | MIT |

## Additional discovery and references

- [Agent Skills specification](https://agentskills.io/specification) — Required metadata, folder names and progressive disclosure.
- [Agent Skills evaluation](https://agentskills.io/skill-creation/evaluating-skills) — Compare baseline and skill-assisted outputs on representative prompts.
- [Anthropic context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Prefer selective retrieval and summaries on long tasks.
- [Google engineering practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html) — Review design, behavior, tests and readability.
- [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) — Discuss workload tradeoffs before recommending services.
- [Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/) — Check reliability and cost alongside security.
- [Google Cloud architecture](https://cloud.google.com/architecture/framework) — Review operational and performance implications.
- [Docker build practices](https://docs.docker.com/build/building/best-practices/) — Constrain build context and review base image choices.
- [Kubernetes probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) — Distinguish readiness from restart and startup decisions.
- [Terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) — Review proposed changes separately from applying them.
- [OpenTofu plan](https://opentofu.org/docs/cli/commands/plan/) — Verify environment and plan handling for the chosen tool.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) — Use verifiable application controls and explicit scope.
- [Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) — Consider saturation and failures alongside latency and traffic.
- [W3C WCAG quick reference](https://www.w3.org/WAI/WCAG22/quickref/) — Connect UI concerns to measurable accessibility criteria.
- [skills.sh](https://skills.sh/) — Approximate all-time installation indicators in the inventory.
- [GitHub trending](https://github.com/trending) — Discovery only. Ranking does not establish quality.
- [SkillsMP](https://skillsmp.com/) — Alternative directory for future discovery. No bundled imports.
- [Superpowers tracker](https://github.com/obra/superpowers/issues) — Source of failure scenarios, subject to reproduction.
- [SkillsBench](https://arxiv.org/abs/2602.12670) — Independent benchmark motivation for comparing task-specific results.
- [METR productivity study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) — Track actual elapsed time alongside perceived usefulness.
- [Agent Skills reference implementation](https://github.com/agentskills/agentskills/tree/main/skills-ref) — Compare validation rules without adding an installer dependency.
- [Superpowers issue 2789](https://github.com/obra/superpowers/issues/2789) — Reported hang localization and flaky verification concerns. Treat as hypotheses.
- [skills.sh documentation](https://skills.sh/docs) — Defines telemetry coverage for the install counts.

Platform documentation is tracked in the [compatibility report](compatibility-report.md). Repository stars signal interest only. Directory counts reflect participating CLI installations, including potential repeats and bundles. Neither source measures active users, actual activation or successful outcomes. Missing counts mean unknown. The directory may count other revisions.
