# Decide who owns the next change

| Observation | Action | Proof |
|---|---|---|
| One localized change with a known check | Work directly. Keep discovery to the caller and test. | Reproduce before and after. |
| Same transformation over many inputs | Write a deterministic preview, test one awkward input and check a second run is empty. | Compare affected IDs and reject unexpected files. |
| Two tasks require the same schema, lockfile or fixture | Agree the contract first. Assign the shared edit to one owner. Serialize changes whose outputs depend on each other. | Run old and new consumers against the same fixture. |
| Independent paths and measurable checks | If permitted, parallelize when saved waiting time exceeds setup and review. | Merge each result through one integrator and rerun the combined path. |
| Irreversible rollout or unclear security boundary | Seek a focused independent review when available. Preserve the prior behavior until the blocker is resolved. | Reviewer supplies an attempted counterexample, consequence and evidence. |

For a separate writer hand off the goal, base SHA, permitted paths, interfaces, one verification command, explicit exclusions and report format. In a clean worktree recheck the base and dependencies. Keep secrets outside the handoff. Never assume another tree sees local changes. Review the diff against the assigned base and rerun tests against current HEAD. Remove only worktrees you created after checking they contain no unique work.

Example — a new account field affects migration, API and UI. Land the additive contract and missing-field fixture first. UI can work against that fixture while the server handles old records. The integrator owns generated clients and the lockfile. Check a mixed-version rollout before making the field mandatory.

When a worker stops, inspect its actual changes and failed output. Preserve partial work and take over only the remaining slice. If a retry cannot change the evidence, switch the probe. Ask for input when interaction changes the contract, data loss exposure or authority. Continue independent checks while waiting.
