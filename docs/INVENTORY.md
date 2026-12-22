# Baseline inventory at ab689f8

Production uses an exact [file list](../production.txt). Development retains the original tree and history. Historical records provide provenance or replay data. No baseline file requires permanent deletion. The previous README and notices remain accessible through Git.

Path | Classification
---|---
.gitattributes | Production
.github/workflows/check.yml | Development
.github/workflows/maintenance.yml | Development
.gitignore | Production
AGENTS.md | Development
CHANGELOG.md | Development
CONTRIBUTING.md | Development
LICENSE | Production
README.md | Production
SECURITY.md | Development
THIRD_PARTY_NOTICES.md | Production
VERSION | Production
adapters/paths.json | Production
benchmarks/README.md | Development
benchmarks/evaluate.py | Development
benchmarks/legacy/backend.json | Historical
benchmarks/legacy/cloud.json | Historical
benchmarks/legacy/comprehensive.json | Historical
benchmarks/legacy/devops.json | Historical
benchmarks/legacy/frontend.json | Historical
benchmarks/legacy/full-stack.json | Historical
benchmarks/legacy/gavin.json | Historical
benchmarks/legacy/minimal.json | Historical
benchmarks/legacy/standard.json | Historical
benchmarks/legacy/student.json | Historical
benchmarks/results/full-ca53e8e.json | Historical
benchmarks/results/routing-ca53e8e.json | Historical
benchmarks/routing.json | Development
benchmarks/tasks.json | Development
docs/ARCHITECTURE.md | Development
docs/CLOUD.md | Development
docs/COMPATIBILITY.md | Development
docs/CONTINUITY.md | Development
docs/DECISIONS.md | Development
docs/DELIVERY.md | Historical
docs/GETTING_STARTED.md | Development
docs/HANDOVER.md | Development
docs/IMPLEMENTATION_STATUS.md | Development
docs/INSTALLATION.md | Development
docs/MASTER_PROMPT.md | Historical
docs/PROGRESS.md | Development
docs/ROUTING.md | Development
docs/RUNTIME_AUDIT.md | Historical
docs/SKILL_CATALOG.md | Development
docs/USAGE_PROFILES.md | Development
docs/V0.2_AUDIT.md | Historical
docs/V0.2_BENCHMARKS.md | Historical
docs/V0.2_LIVE.md | Historical
docs/V0.2_MASTER_PROMPT.md | Historical
docs/V0.2_PROGRESS.md | Historical
docs/V0.2_SMOKE.md | Historical
profiles/free.json | Production
profiles/subscription.json | Production
research/compatibility-report.md | Historical
research/evaluation-matrix.md | Historical
research/license-inventory.json | Historical
research/overlap-analysis.md | Historical
research/repository-inventory.json | Historical
research/research-progress.md | Historical
research/research-summary.md | Historical
research/selection-report.md | Historical
research/skill-inventory.json | Historical
research/sources.md | Historical
research/v0.2-candidates.json | Historical
research/v0.2-gap-analysis.md | Historical
research/v0.2-selection-report.md | Historical
scripts/bootstrap.py | Production
scripts/check_codex.py | Development
scripts/context_cost.py | Development
scripts/doctor.py | Production
scripts/global_routing.py | Production
scripts/install.py | Production
scripts/library.py | Production
scripts/maintenance.py | Development
scripts/profile.py | Production
scripts/release.py | Development
scripts/smoke_release.py | Development
scripts/uninstall.py | Production
scripts/update.py | Production
scripts/validate.py | Development
skills/agentic-development/SKILL.md | Production
skills/agentic-development/references/coordination.md | Production
skills/ai-integration/SKILL.md | Production
skills/architecture/SKILL.md | Production
skills/architecture/references/boundaries.md | Production
skills/architecture/references/failure.md | Production
skills/backend/SKILL.md | Production
skills/backend/references/contracts.md | Production
skills/backend/references/delivery.md | Production
skills/cicd/SKILL.md | Production
skills/cicd/references/pipeline.md | Production
skills/cicd/templates/gitlab-unittest.yml | Production
skills/cloud-engineering/SKILL.md | Production
skills/cloud-engineering/references/providers.md | Production
skills/cloud-engineering/references/recovery.md | Production
skills/cloud-engineering/references/selection.md | Production
skills/code-review/SKILL.md | Production
skills/compliance-review/SKILL.md | Production
skills/compliance-review/references/controls.md | Production
skills/compliance-review/references/evidence.md | Production
skills/compliance-review/references/scope.md | Production
skills/database/SKILL.md | Production
skills/database/references/engines.md | Production
skills/database/references/migration.md | Production
skills/documentation/SKILL.md | Production
skills/engineering-principles/SKILL.md | Production
skills/frontend/SKILL.md | Production
skills/frontend/references/direction.md | Production
skills/frontend/references/review.md | Production
skills/frontend/references/screens.md | Production
skills/frontend/references/states.md | Production
skills/git-workflow/SKILL.md | Production
skills/implementation-planning/SKILL.md | Production
skills/implementation-planning/templates/slice.md | Production
skills/infrastructure/SKILL.md | Production
skills/infrastructure/references/containers.md | Production
skills/infrastructure/references/rollout.md | Production
skills/milestone-checkpoint/SKILL.md | Production
skills/performance/SKILL.md | Production
skills/performance/references/benchmark.md | Production
skills/performance/references/profiling.md | Production
skills/project-init/SKILL.md | Production
skills/project-init/references/layout.md | Production
skills/project-init/scripts/initialize.py | Production
skills/quality-assurance/SKILL.md | Production
skills/quality-assurance/references/selection.md | Production
skills/session-handover/SKILL.md | Production
skills/session-handover/templates/HANDOVER.md | Production
skills/session-resume/SKILL.md | Production
skills/session-resume/scripts/inspect_state.py | Production
skills/skill-maintenance/SKILL.md | Development
skills/skill-maintenance/agents/openai.yaml | Development
skills/software-development/SKILL.md | Production
skills/software-development/references/runtime.md | Production
skills/student-workflow/SKILL.md | Production
skills/systematic-debugging/SKILL.md | Production
skills/systematic-debugging/references/boundaries.md | Production
skills/systematic-debugging/references/regression.md | Production
skills/systematic-debugging/references/timing.md | Production
skills/technical-research/SKILL.md | Production
skills/token-efficiency/SKILL.md | Production
skills/tool-efficiency/SKILL.md | Production
tests/fixtures_home.py | Development
tests/test_benchmarks.py | Development
tests/test_bootstrap.py | Development
tests/test_catalog.py | Development
tests/test_continuity.py | Development
tests/test_global_routing.py | Development
tests/test_install.py | Development
tests/test_profiles.py | Development
tests/test_resources.py | Development
tests/test_templates.py | Development

## Skill review

Reviewed the [prior deep analysis](V0.2_AUDIT.md) against current triggers and resource links. Similar skills handle separate decisions. Keep the six optional specialists outside both defaults. Supporting files load on demand. Only initialization and resume provide local Python helpers. No merged packages or profile membership changes.

Skill | Selection | Estimated discovery / body | Supporting files | Distinct responsibility
---|---|---|---|---
agentic-development | Subscription | 48 / 406 | 1 | Coordinate implementation across modules, milestones or concurrent writers. Use for dependency and recovery decisions. Skip routine local edits.
ai-integration | Optional | 58 / 402 | 0 | Design and evaluate model-backed features, structured generation, retrieval and tool orchestration. Use when software calls models or acts on their outputs. Skip ordinary coding assistance.
architecture | Optional | 56 / 385 | 2 | Evaluate system boundaries, scaling needs, architectural migrations and design trade-offs. Use for durable technical decisions across components. Skip local implementation choices.
backend | Subscription | 55 / 415 | 2 | Implement service endpoints, GraphQL resolvers, integrations, webhooks and queued work. Use when changing server contracts, permissions or retry behavior. Skip isolated storage tuning.
cicd | Subscription | 55 / 523 | 2 | Create or improve CI pipelines, release automation and deployment gates in GitHub Actions, GitLab CI or equivalent systems. Use for automated delivery changes. Skip one-off local checks.
cloud-engineering | Subscription | 43 / 437 | 3 | Select hosting, compare providers under a cost ceiling or plan deployments. Skip isolated pipeline and infrastructure syntax.
code-review | Subscription | 42 / 316 | 0 | Assess a patch, PR or project for regressions, unsafe behavior and test gaps. Report concrete findings. Edit only if requested.
compliance-review | Subscription | 61 / 432 | 3 | Assess defensive controls, privacy, licensing and compliance readiness against a defined scope. Use for control reviews and evidence collection. Exclude certification and definitive legal judgments.
database | Subscription | 52 / 414 | 2 | Design schemas, optimize queries, migrate or recover data, and build repeatable imports or exports. Skip ordinary endpoint wiring and language-only requests about words.
documentation | Subscription | 56 / 310 | 0 | Write or audit README files, technical guides, runbooks, API examples and architecture records. Route session state to handover. Skip isolated translations and vocabulary questions.
engineering-principles | Both | 46 / 356 | 0 | Resolve contradictory requirements, compatibility boundaries and risky assumptions. Skip routine edits and detailed delivery plans.
frontend | Subscription | 42 / 471 | 4 | Design or implement screens, forms, visual hierarchy, accessibility and responsive interactions. Skip API-only work and copy edits.
git-workflow | Subscription | 54 / 367 | 0 | Prepare branches, atomic commits, conflict resolutions, pull requests, releases or safe rollback. Use for requested Git operations and recovery beyond routine status checks.
implementation-planning | Subscription | 45 / 365 | 1 | Turn a feature, PRD or migration into testable slices, estimates or a technical spec. Skip isolated edits with an obvious check.
infrastructure | Optional | 64 / 414 | 2 | Configure containers, orchestration, infrastructure as code and operating environments. Use for reproducibility, drift, service rollout or incident recovery. Skip provider selection and application-only changes.
milestone-checkpoint | Both | 47 / 297 | 0 | Checkpoint progress during ongoing development or before compaction. Record a milestone and next action. Use handover for session closure.
performance | Optional | 56 / 380 | 2 | Profile and optimize slow runtime paths, builds, queries, memory or network use. Use for measured resource problems and regression budgets. Skip speculative tuning without a workload.
project-init | Both | 63 / 395 | 2 | Initialize project, initialize this project, set up project knowledge or agent memory, initialize development workflow, or onboard this repository. Use for persistent project instructions and a first checkpoint.
quality-assurance | Both | 46 / 342 | 1 | Plan tests, coverage and release checks. For bug fixes with tests start with systematic-debugging. Skip terminology and mechanical edits.
session-handover | Both | 39 / 414 | 1 | Handover at session end or prepare project notes for another agent. Use checkpoint for a brief mid-task save.
session-resume | Both | 60 / 367 | 1 | Resume project, continue development, pick up where we left off, recover project context or continue after interruption. Use for restoring project state across sessions, not continuing a sentence.
skill-maintenance | Dev only | 51 / 277 | 1 | Only on explicit request to maintain the skill library, assess upstream changes, duplication, compatibility, discovery cost or proposals for reusable skills.
software-development | Subscription | 62 / 320 | 1 | Implement or refactor nontrivial general-purpose code, libraries and command-line tools using existing language conventions. Use for behavior or API changes without a more specific domain workflow.
student-workflow | Optional | 51 / 302 | 0 | Coach a learner through small reproducible steps when they request study help, focus support or a learning plan. Leave hosting budgets to cloud-engineering.
systematic-debugging | Both | 44 / 529 | 3 | Diagnose runtime errors, broken requests, hangs and failing tests. Use for bug fixes with regression tests, even small patches.
technical-research | Optional | 64 / 326 | 0 | Investigate current technical claims, compare libraries or recommend a technology with evidence. Use for uncertain compatibility, deprecation and adoption decisions. Skip settled local implementation details.
token-efficiency | Both | 44 / 474 | 0 | Reduce context or communication cost in long agent sessions. Use for token audits and response modes. Skip routine short replies.
tool-efficiency | Both | 43 / 428 | 0 | Reduce redundant commands, noisy output and repeated agent tool failures. Skip application performance tuning and routine calls.
