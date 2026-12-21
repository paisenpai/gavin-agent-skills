---
name: git-workflow
description: Prepare branches, atomic commits, conflict resolutions, pull requests, releases or safe rollback. Use for requested Git operations and recovery beyond routine status checks.
---

# Git workflow

Inspect repository root, branch, upstream, worktrees, staged and unstaged diffs and untracked paths. Compare relevant history. Identify user-owned changes before switching or synchronizing. Preserve existing staged intent. If scope overlaps, isolate authorized changes or resolve ownership before committing.

- For concurrent work use a clean branch and separate worktree based on the intended revision. Verify divergence before integrating upstream. Follow repository merge policy. Avoid rewriting shared history.
- For conflicts compare the common ancestor and both sides, reconstruct the desired behavior, remove markers and retest integrations. Do not discard either side wholesale.
- Stage explicit paths or hunks. Review the full prospective commit for credentials, build artifacts, unrelated edits and whitespace errors. Scope ignore rules narrowly. Use the local commit convention, including type and scope if applicable.
- For a PR verify target, branch diff and tests. Summarize user impact, risks and rollback. For a release compare against the last tag, check version policy, changelog, migration and artifact contents. Publish only within authorization.
- For shared rollback prefer a reviewed revert. For local recovery inspect history and reflog and preserve recoverable revisions before changing state.

Recheck branch, status, resulting revision and any requested remote outcome. Report retained changes or unresolved divergence.
