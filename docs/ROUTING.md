# Routing and overlap

For v0.2 use the [114 offline cases](../benchmarks/README.md) to check intended routing. They include two positive and two negative prompts per package plus ambiguous and multi-skill cases. Use one lead and read a linked resource only when its condition applies. The [Gavin workflow](GAVIN_WORKFLOW.md) supplies an optional concise preference.

Start with the actual request and project instructions. Use the [catalog](SKILL_CATALOG.md) descriptions to select a lead. Load another skill only when a distinct decision requires it. No mandatory dependencies or recursive invocation. Follow host permissions, user scope and applicable repository instructions. Resolve contradictions before consequential actions. Explicitly ask to use a skill by name or use the [client picker](COMPATIBILITY.md).

Request | Lead | Add only if needed | Boundary and optional tool
---|---|---|---
Typo, label, factual answer | None | Direct check | No planning ceremony
Small bug | systematic-debugging | quality-assurance for tricky regression | Use local reproducer first
Ambiguous scope | engineering-principles | implementation-planning for milestones | Resolve concrete ambiguity before estimates
Multiple contributors | agentic-development | git-workflow for isolation | Avoid delegation on small edits
System boundaries | architecture | technical-research for uncertain options | Separate durable decisions from task plans
Feature | frontend, backend or software-development | database for schema, quality-assurance for user journey | Prefer domain lead to generic code. Browser optional
Model product | ai-integration | compliance-review for private inputs | Ordinary agent use is outside scope
PR assessment | code-review | Specialist for affected contract | Diff first. Preserve review-only scope
Latency | performance | database for plans | Require measured workload
Release | cicd | infrastructure for rollout, cloud-engineering for pricing | Production changes need authority and rollback
Audit | compliance-review | documentation for evidence | No certification claims
Large output | token-efficiency | tool-efficiency for command waste | Preserve failure evidence
Learning | student-workflow | technical-research for source checks | Teach on request
Initialize / checkpoint / handover / resume | project-init / milestone-checkpoint / session-handover / session-resume | git-workflow for explicit commit or push | One transition per intent. Optional local helpers
Central library upkeep | skill-maintenance | research and validation | Explicit request only

For medium changes identify an acceptance test and one integration point. For large changes checkpoint verified slices. For high-risk work document impact, authorization, prerequisites, rollback and post-change signals even for a one-line diff. Installed skills may be ignored by the host. Verify observable results.
