# Memory layout

For an explicit Gavin preference request, pass --preferences gavin to add concise, direct and cost-aware defaults to newly created AGENTS.md only. Keep existing user guidance intact. Installing a profile does not activate a communication mode.

In a monorepo prefer shared root instructions. For an explicitly requested independent package, check parent instructions and the package manifest before using `--package-root` with the package directory. The helper recognizes package.json, pyproject.toml, Cargo.toml, go.mod, pom.xml, build.gradle, build.gradle.kts or composer.json. It never creates parent notes. A nested Git project with its own .git needs no flag. For packages use Git from the selected package and compare scoped paths manually during resume. The automatic Git inspector expects a repository root.

- **Minimal** for a prototype. Keep setup and usage in README.md, agent conventions and the recovery path in AGENTS.md, and transient state in HANDOVER.md.
- **Standard** for multiple components. Add docs/PROJECT.md for scope and stack, ARCHITECTURE.md for boundaries and data flow, DECISIONS.md for dated choices with constraints and consequences, ROADMAP.md for evolving priorities, all in docs/.
- **Comprehensive** for complex delivery. Also keep acceptance cases in docs/REQUIREMENTS.md, checked milestones in docs/PROGRESS.md, environments and suites in docs/TESTING.md, and deployment prerequisites, rollout checks and rollback in docs/DEPLOYMENT.md.

Use existing equivalents first. Prefer links to canonical facts. Keep decisions durable and replace obsolete temporary state. Git supplies historical versions. Exclude transcripts, credentials and personal identifiers.

When the target client needs another entry point, preserve existing guidance and add a short pointer such as “Read AGENTS.md at repository root and follow its handover path.” Candidate files include CLAUDE.md, GEMINI.md, .github/copilot-instructions.md or a scoped .cursor/rules/*.mdc rule. Check client settings and verify the agent can locate the handover in a new session. A pointer alone does not guarantee automatic loading.
