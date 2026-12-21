"""Compare standard handover fields to local Git state without echoing project data."""
import argparse
from pathlib import Path
import re
import subprocess


def inspect(root):
    root = Path(root).resolve(strict=True)

    def git(*args):
        return subprocess.run(["git", "--no-optional-locks", *args], cwd=root,
                              capture_output=True, encoding="utf-8", errors="replace")

    top = git("rev-parse", "--show-toplevel")
    if top.returncode or Path(top.stdout.strip()).resolve() != root:
        raise ValueError("Run on an accessible Git repository root")
    status = git("status", "--porcelain", "--untracked-files=normal")
    if status.returncode:
        raise ValueError("Git status unavailable")
    yield "Uncommitted changes" if status.stdout else "Clean working tree"
    for path in [root / "HANDOVER.md", root / "docs/HANDOVER.md"]:
        if path.is_symlink() or path.parent.resolve() != path.parent:
            raise ValueError("Unsafe handover path")
        if path.is_file():
            break
    else:
        yield "Missing handover"
        return
    note = path.read_text(encoding="utf-8")

    def field(key):
        matches = re.findall(r"^(?:[-*][ \t]+)?" + key + r":[ \t]*(\S+)[ \t]*$",
                             note, re.MULTILINE | re.IGNORECASE)
        return matches[0].strip(chr(96)) if len(matches) == 1 else "unknown"

    branch = field("Branch")
    if branch == "unknown":
        yield "Branch unverified"
    elif git("symbolic-ref", "--short", "HEAD").stdout.strip() != branch:
        yield "Branch changed or detached"
    rev = field("(?:Last verified )?implementation commit")
    if not re.fullmatch(r"[a-fA-F0-9]{7,64}", rev):
        yield "Commit unverified"
        return
    commit = git("rev-parse", "--verify", rev + "^{commit}")
    if commit.returncode:
        yield "Commit unavailable"
    elif git("rev-parse", "--verify", "HEAD").stdout == commit.stdout:
        yield "Commit matches HEAD"
    elif not git("merge-base", "--is-ancestor", commit.stdout.strip(), "HEAD").returncode:
        yield "HEAD advanced since verification"
    else:
        yield "History differs or incomplete"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    args = parser.parse_args()
    try:
        for line in inspect(args.project):
            print(line)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
