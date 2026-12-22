"""Add shared routing guidance to user instruction files, preserving existing bytes."""
import argparse
from pathlib import Path

PATHS = {
    "Codex": ".codex/AGENTS.md",
    "Claude Code": ".claude/CLAUDE.md",
    "Gemini CLI and Antigravity": ".gemini/GEMINI.md",
    "Copilot": ".copilot/copilot-instructions.md",
    "OpenCode": ".config/opencode/AGENTS.md",
}
RULE = (
    "For word meanings, abbreviations, grammar or translation answer directly without "
    "tools or skills. Otherwise read the installed lead first: competing requirements "
    "or compatibility decisions -> engineering-principles; hosting costs or providers "
    "-> cloud-engineering; bug fixes -> systematic-debugging."
)
MARK = b"<!-- skill-routing -->"
BLOCK = MARK + b"\n" + RULE.encode() + b"\n<!-- /skill-routing -->\n"


def install(home, apply=False):
    pending = []
    for client, relative in PATHS.items():
        path = home / relative
        if client == "Codex" and (path.parent / "AGENTS.override.md").is_file():
            path = path.parent / "AGENTS.override.md"
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"Review linked path: {path}")
        original = path.read_bytes() if path.exists() else None
        data = original or b""
        data.decode("utf-8-sig")
        if b"\0" in data or (MARK in data and BLOCK not in data):
            raise ValueError(f"Review file format or edited routing block: {path}")
        if RULE.encode() in data:
            print("Already present", client)
            continue
        print("Append" if original is not None else "Create", client, path)
        pending.append((path, original))
    if apply:
        for path, original in pending:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb" if original is None else "r+b") as stream:
                if original is not None and stream.read() != original:
                    raise ValueError(f"Changed during preview: {path}")
                stream.write((b"\n\n" if original else b"") + BLOCK)
            if path.read_bytes() != (original or b"") + (b"\n\n" if original else b"") + BLOCK:
                raise OSError(f"Verification failed: {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Write the previewed additions")
    install(Path.home().resolve(), parser.parse_args().apply)
