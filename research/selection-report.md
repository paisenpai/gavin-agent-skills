# Selection decisions · 2026-12-22

24 candidates sampled by task from 15 collections. The sixteenth repository supplies the format reference. No upstream text, tooling or templates were imported. All shipped instructions are independently authored. Selection is about the usefulness of a technique. Redistribution requires a separate license, security and provenance review regardless of score.

| Decision | Count | Treatment |
|---|---:|---|
| ADOPT | 0 | No unchanged imports |
| ADAPT | 0 | No modified imports |
| MERGE | 12 | Consolidate related ideas in one local workflow |
| REIMPLEMENT | 3 | Design independent guidance from user requirements |
| OPTIONAL | 6 | Evaluate only for a matching stack or explicit preference |
| REJECT | 3 | Omit the original workflow |

Targets indicate the area affected by the decision, including alternatives to rejected approaches. Optional entries imply no installed third-party dependency.

## MERGE

- **[frontend-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md)** → frontend. Distinctive visual direction fits UI work alongside accessibility and existing design tokens.
- **[test-driven-development](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md)** → quality-assurance. Test-first reproduction fits risk-based verification. Avoid a separate trigger for every feature.
- **[verification-before-completion](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md)** → quality-assurance. Evidence before a success claim belongs in completion criteria across tasks.
- **[grill-with-docs](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/grill-with-docs/SKILL.md)** → implementation-planning. Record decisions alongside planning when terms or tradeoffs need continuity.
- **[to-spec](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec/SKILL.md)** → implementation-planning. Synthesize an actionable spec locally. Automatic publication requires separate authorization.
- **[code-review-and-quality](https://github.com/addyosmani/agent-skills/blob/6d9652ef3c1d10676d2bd61284e66c86cd3c6b41/skills/code-review-and-quality/SKILL.md)** → code-review. Broad review checklist adds context. Start from the diff and prioritize credible regressions.
- **[accessibility-engineering](https://github.com/addyosmani/agent-skills/blob/6d9652ef3c1d10676d2bd61284e66c86cd3c6b41/skills/accessibility-engineering/SKILL.md)** → frontend. Fold keyboard checks and WCAG evidence into applicable UI work. Browser audit remains environment dependent.
- **[taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/SKILL.md)** → frontend. Visual inspection complements design review. Node and browser scripts remain external.
- **[changelog-generator](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/changelog-generator/SKILL.md)** → documentation. Group release changes by user impact. Git messages alone can omit migrations and breaking changes.
- **[i-have-adhd](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/skills/i-have-adhd/SKILL.md)** → token-efficiency. Put the next action early when requested. Preserve technical explanations and evidence.
- **[web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md)** → frontend. Targeted visual and usability review overlaps accessibility. Use project criteria and authoritative standards.
- **[git-commit](https://github.com/github/awesome-copilot/blob/ff621dadd3b03a0494ee6cc1ed6a51972288839f/skills/git-commit/SKILL.md)** → git-workflow. Splitting commits is useful when authorized. Preserve pre-existing staging and inspect each diff.

## REIMPLEMENT

- **[systematic-debugging](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md)** → systematic-debugging. Clear failure trigger. Verify hangs with multiple observations given the concern in issue 2789.
- **[karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md)** → engineering-principles. Compact scope and test discipline. Broad activation needs limits on trivial changes.
- **[handoff](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/handoff/SKILL.md)** → session-handover. Compact transfer is portable. Add branch and commit reconciliation before acting.

## OPTIONAL

- **[skill-creator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md)** → skill-maintenance. Long authoring and evaluation guide. Keep outside the ordinary task path.
- **[ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/80b938ed4c823726fc5bc43bd69fb4c2e7b5ef14/.claude/skills/ui-ux-pro-max/SKILL.md)** → frontend. Searchable design guidance can help visual exploration but adds Python tooling and lookup cost.
- **[caveman](https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/skills/caveman/SKILL.md)** → token-efficiency. Compression risks omitted caveats. Offer style choices without the Node proxy or changing logins.
- **[react-best-practices](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/SKILL.md)** → performance. React and Next.js data-fetching checks are valuable only for matching stacks.
- **[azure-cosmos-db-py](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-sdk-python/skills/azure-cosmos-db-py/SKILL.md)** → database. Azure SDK and FastAPI assumptions narrow portability. Use specific guidance only for matching deployments.
- **[frameworks-on-cloudflare](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/frameworks-on-cloudflare/SKILL.md)** → cloud-engineering. Framework routing helps Workers users. Provider CLI and live deploy permissions should stay isolated.

## REJECT

- **[brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md)** → implementation-planning. Mandatory ideation even for small edits adds delay. Preserve targeted ambiguity checks.
- **[grill-me](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grill-me/SKILL.md)** → implementation-planning. Open-ended interviews can stall action. Ask only consequential unresolved questions.
- **[skill-installer](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-installer/SKILL.md)** → installer. Codex-specific remote installs cannot provide a shared, offline, multi-agent lifecycle. Keep explicit target selection.

See the [matrix](evaluation-matrix.md) and [license inventory](license-inventory.json).
