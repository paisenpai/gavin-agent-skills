# Development handover

- Date: 2026-12-22
- Branch: codex/runtime-audit
- Last verified implementation commit: 0805dd2

## Current objective

The [runtime audit](RUNTIME_AUDIT.md) passed the sampled local checks. Standard is installed as managed copies. Check the native Codex paths with python scripts/check_codex.py. Read [progress](PROGRESS.md), [status](IMPLEMENTATION_STATUS.md) and relevant [scope](MASTER_PROMPT.md) sections. Changes following the implementation checkpoint include delivery documentation.

## Verification

Run git status, git log -5 --oneline, python scripts/validate.py and python -m unittest discover -s tests -v. Windows results were 22 passes, one privilege skip. From clean Git HEAD run python scripts/release.py then python scripts/smoke_release.py. The smoke check executes trusted local package code inside temporary homes. The archive itself contains no Git history. ZIP users can run validation and tests directly.

## Remaining work

1. Confirm remaining client integrations and pilot the [matched evaluations](../benchmarks/README.md) without paid calls. Check POSIX symlinks and the hosted matrix.
2. Retry python scripts/maintenance.py when public API quota recovers. Inspect errors in dist/review.json. Retain the [original evidence](../research/research-progress.md).
3. Main and codex/skills-foundation matched at c3c7150 when main became the default. Keep audit changes local until authorized for publication.

Both managed discovery roots contain the Standard profile. Keep project notes separate and preserve any newer user changes. See [delivery](DELIVERY.md) for the review summary.
