# MASTER PROMPT — REPOSITORY CLEANUP AND BRANCH SEPARATION

## 1. Objective

Clean up the existing gavin-agent-skills repository and separate
the production-ready skills from development, research, testing
and verification infrastructure.

This is my personal AI coding agent skills library.

I want a lightweight, practical, maintainable repository without
unnecessary bloat.

Establish two primary branches:

- main — Production-ready skills for everyday installation and use.
- dev — Development, maintenance, research, testing and verification.

When I clone or pull main, I should receive only what I need to
install, update, configure and use my skills.

When I work on dev, I should have everything necessary to develop,
maintain, evaluate and improve the skills.

---

## 2. Initial Audit

Before modifying anything:

- Inspect the entire repository.
- Inspect Git history, branches and remote configuration.
- Read existing project instructions and development handovers.
- Identify dependencies between scripts, skills and supporting files.
- Identify files required for normal installation and operation.
- Identify development-only files.
- Identify obsolete, redundant and unnecessary files.
- Check the existing global installation and configuration.

Classify every tracked file as:

1. Required for production
2. Required for development
3. Historical or archival
4. Redundant or obsolete

Do not remove files based solely on their names or extensions.
Verify their actual purpose and dependencies.

Proceed autonomously after completing the audit.

---

## 3. Branch Architecture

### main — Production

Keep main as lightweight as reasonably possible.

It should contain only:

- Production-ready skills
- Required skill references and templates
- Required runtime helper scripts
- Free and Subscription profiles
- Installation scripts
- Update scripts
- Uninstallation scripts
- Profile management
- Global routing configuration
- Agent compatibility adapters
- Essential installation and usage documentation
- Version metadata
- Relevant licensing and attribution files

A preferred structure would be:

    skills/
    profiles/
    scripts/
    adapters/
    README.md
    VERSION
    LICENSE
    .gitignore

Include additional files only where they serve a genuine
production dependency.

Keep the structure simple and intuitive.

### dev — Development

The dev branch should contain everything from main, plus:

- Automated tests
- Regression tests
- Benchmark infrastructure
- Benchmark results
- Routing evaluation fixtures
- Verification utilities
- Research
- Upstream skill evaluations
- Development documentation
- Architecture decisions
- Master prompts
- Execution checklists
- Development handovers
- Historical profile definitions
- Audit reports
- Release preparation tools
- Development-only CI/CD infrastructure
- Maintenance utilities

The dev branch must remain a complete, functional development
environment.

Do not create separate repositories unless technically necessary.

---

## 4. Remove Production Bloat

Remove development-only material from main, including:

- benchmarks/
- tests/
- research/
- Historical benchmark results
- Evaluation datasets
- Development progress reports
- Implementation status reports
- Master prompts
- Development handover documents
- Internal audit reports
- Historical development documentation
- Obsolete profile definitions
- Development-only validation scripts
- Redundant documentation
- Generated reports
- Temporary files
- Unnecessary configuration
- Development-only AGENTS.md instructions

Preserve these materials on dev where they remain useful.

Do not remove:

- References that improve skill execution
- Templates used by installed skills
- Project initialization functionality
- Project checkpoint functionality
- Project handover functionality
- Project resume functionality
- Runtime dependencies
- Necessary installation integrity checks
- Ownership and rollback protections

Distinguish repository development documentation from
functionality that creates documentation inside my actual
software projects.

The latter must remain available.

---

## 5. Production Skill Audit

Review all existing skills individually.

For each skill, determine:

- Whether it provides meaningful value
- Whether it duplicates another skill
- Whether it is relevant to my everyday development workflow
- Whether it introduces unnecessary context overhead
- Whether its supporting resources are justified
- Whether its runtime dependencies are necessary
- Whether it belongs in production or development

Consolidate genuinely redundant functionality where appropriate.

Move skills intended exclusively for maintaining this skills
repository into dev.

Preserve useful specialist skills that can be installed
individually, even when they are outside the default profiles.

Do not reduce capability merely to achieve a smaller file count.

Prioritize practical usefulness, reliability and token efficiency.

---

## 6. Preserve the Two-Profile System

Maintain exactly two user-facing installation profiles:

### Free

Designed for my usage of free-tier AI models, where message
limits, context budgets and token efficiency are important.

### Subscription

Designed for my usage of paid AI model subscriptions, including
ChatGPT Plus, Claude Pro, Gemini subscriptions and similar plans.

This is a personal skills repository.

There are no commercial tiers, paid repository features,
licensing restrictions or subscription checks.

Both profiles must remain available without restrictions.

Do not reintroduce historical installation profiles or
unnecessary profile complexity.

Preserve individual skill installation and optional extras.

---

## 7. Simplify Naming

Remove unnecessary personal branding from active functionality.

Use clear, descriptive names that communicate exactly what
something does.

Examples:

- Free
- Subscription
- Global skill routing
- Project initialization
- Session handover
- Profile management

Avoid:

- Personally branded workflow names
- Ambiguous feature names
- Unnecessary abbreviations
- Marketing terminology
- Version-specific directory names for active functionality

Preserve the existing GitHub repository identity.

Safely maintain compatibility with existing installation
ownership records and configuration.

---

## 8. Simplify the README

Rewrite the main branch README for everyday usage.

It should be concise, practical and easy to understand.

Include:

1. What this repository does
2. Requirements
3. Quick installation
4. Free versus Subscription comparison
5. Supported coding agents
6. Global installation
7. Automatic skill routing
8. Switching profiles
9. Updating installed skills
10. Uninstalling skills
11. Available skills
12. Basic usage examples
13. Essential troubleshooting
14. A short link to the dev branch for development information

Avoid including:

- Development history
- Benchmark reports
- Research explanations
- Internal architecture decisions
- Implementation progress
- Repetitive setup instructions
- Excessive technical explanations

A user should be able to understand and install the skills
without reading multiple documentation files.

Keep the primary installation workflow as simple as possible.

---

## 9. Global Installation and Routing

Preserve all existing working functionality, including:

- Global skill discovery
- Automatic skill activation
- Global routing instructions
- Cross-project availability
- Agent compatibility
- Profile switching
- Updates from the central repository
- Uninstallation
- Rollback
- Protection of unrelated skills
- Preservation of existing agent configuration

I should not need to configure every new project manually.

Project-specific memory must remain separate from the global
skills library.

Global routing should continue working in fresh projects
without project-level AGENTS.md files.

Do not modify my actual global installation during cleanup
unless explicitly authorized.

Use isolated temporary environments for testing.

---

## 10. Development and Release Workflow

Establish a sustainable development workflow.

### Everyday usage

I clone or pull main.

I install or update my skills.

I use them across my development projects.

### Development

I work on dev.

All new skills, improvements, research, experiments, testing
and verification happen there.

### Production releases

Once changes on dev are verified, promote only the
production-ready files to main.

Development-only files must never be unintentionally
reintroduced into main.

Do not blindly merge dev into main if doing so would restore
development-only content.

Implement a reliable, repeatable release promotion process.

Prefer an explicit production file allowlist or another
maintainable approach that prevents development files from
leaking into main.

Include automated checks on dev that verify:

- All production dependencies are included.
- Development-only files are excluded.
- Production installation works independently.
- Skill references resolve correctly.
- No broken documentation links exist.
- No obsolete files remain after promotion.
- The production tree matches the approved release contents.

Document this workflow on dev.

Keep release tooling on dev.

Ensure that a future coding agent can understand and execute
the release process without the original conversation.

---

## 11. Git History and Repository Size

Preserve existing Git history.

Do not force-push, rewrite shared history or delete existing
remote branches without explicit authorization.

Recognize that removing tracked files from main does not
remove their historical Git objects.

Distinguish between:

- Production working-tree size
- Fresh shallow-clone size
- Full repository history size

Optimize the production working tree and installation footprint.

If appropriate, document a lightweight installation option
using a shallow, single-branch clone of main.

Do not rewrite repository history merely to reduce clone size.

---

## 12. Testing and Verification

Run comprehensive automated verification from dev.

Test main independently from a clean temporary checkout,
without access to development-only files.

Verify:

- Clean installation
- Free profile installation
- Subscription profile installation
- Individual skill installation
- Optional extras
- Profile switching in both directions
- Removal of obsolete managed skills
- Updates
- Uninstallation
- Rollback
- Preservation of unrelated skills
- Preservation of agent configuration
- Global routing installation
- Global routing idempotency
- Skill discovery
- Project initialization
- Checkpoint
- Handover
- Resume
- Supporting references and templates
- Cross-project functionality
- Upgrade compatibility with the existing installation
- Production dependency completeness

Ensure all testing infrastructure remains on dev.

Use targeted live routing tests only when necessary and
within available authorization.

Do not repeat the full 204-trial benchmark unnecessarily.

Do not incur API charges.

Fix defects discovered and rerun affected tests.

Clearly distinguish automated verification, live verification
and unverified assumptions.

---

## 13. Git Operations and Authorization

I authorize you to:

- Create a dev branch from the current verified main branch.
- Preserve the complete existing implementation on dev.
- Make incremental commits on dev.
- Prepare a cleaned production version of main.
- Make incremental commits on main.
- Push both main and dev to the existing GitHub repository.
- Keep main as the default branch.
- Verify that both remote branches contain their intended files.

Do not:

- Force-push.
- Rewrite existing Git history.
- Delete unrelated branches.
- Delete unrelated user files.
- Modify repository visibility.
- Change repository ownership.
- Modify my actual global installation.
- Overwrite unrelated coding agent configuration.

Before removing development files from main, verify that
they have been safely preserved on the remote dev branch.

Protect all existing uncommitted user changes.

---

## 14. Development Continuity

Keep the following on dev:

- AGENTS.md
- Development handover
- Persistent progress checklist
- Architecture decisions
- Release instructions
- Testing instructions
- Research and evaluation records

Update these documents throughout implementation.

The main branch must not contain instructions that cause a
coding agent to resume development of the skills repository
when I only intend to install or use the skills.

The dev branch should contain clear instructions for future
agents maintaining this repository.

---

## 15. Final Delivery Report

Provide a concise report containing:

1. Original repository structure
2. New main branch structure
3. New dev branch structure
4. Files moved out of main
5. Files permanently removed, if any
6. Skills retained, consolidated or moved
7. Production working-tree size before and after
8. Percentage reduction in production footprint
9. Installation dependency verification
10. Automated test results
11. Global compatibility verification
12. Remaining limitations
13. Git commit hashes for both branches
14. Verification of both remote GitHub branches
15. Everyday installation and update commands
16. Instructions for future development
17. Instructions for promoting verified changes to main

Include a simple comparison table between main and dev.

---

## 16. Definition of Done

The cleanup is complete when:

- main contains only production-ready capabilities.
- dev contains the complete development environment.
- All existing useful functionality is preserved.
- Exactly two installation profiles remain.
- Production installation has no development-only dependencies.
- Existing global installations remain compatible.
- No unnecessary development artifacts remain on main.
- Development-only content cannot accidentally leak into
  future production releases through the documented workflow.
- Both branches are committed and pushed.
- Both remote branches are independently verified.
- Documentation accurately describes the new architecture.
- No unsupported claims are made.

Proceed autonomously through auditing, cleanup, implementation,
testing, documentation, Git operations and verification.

Do not stop after planning.

The final objective is simple:

main is what I pull to use my skills.

dev is what I pull to develop and maintain them.