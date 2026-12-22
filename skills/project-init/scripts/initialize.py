"""Create only absent, conventional project memory files."""
import argparse
import datetime
from pathlib import Path
import subprocess


MINIMAL = {
    "README.md": "# Project\n\nPurpose and verified setup are unknown.",
    "AGENTS.md": "# Project instructions\n\nRead HANDOVER.md before resuming. Verify the current "
                 "tree against recorded progress. Preserve unrelated work.",
    "HANDOVER.md": "# Development handover\n\n- Date: {date}\n- Branch: {branch}\n"
                   "- Last verified implementation commit: unknown\n\n"
                   "## Current objective\nEstablish project memory.\n\n"
                   "## Verification\nSetup and tests unverified.\n\n"
                   "## Next actions\nInspect manifests and confirm the smallest safe check.",
}
STANDARD = {
    "PROJECT": "Scope, stack and constraints",
    "ARCHITECTURE": "Components, data flow and external boundaries",
    "DECISIONS": "Dated choices, reasons, alternatives and consequences",
    "ROADMAP": "Priorities, dependencies and milestones",
}
EXTRA = {
    "REQUIREMENTS": "User outcomes and acceptance cases",
    "PROGRESS": "Milestones and evidence",
    "TESTING": "Test environments, commands and coverage",
    "DEPLOYMENT": "Prerequisites, rollout checks and rollback",
}


def initialize(project, mode="minimal", dry_run=False, package_root=False, preferences=None):
    root = Path(project).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected an existing project directory")
    markers = ("package.json", "pyproject.toml", "Cargo.toml", "go.mod", "pom.xml",
               "build.gradle", "build.gradle.kts", "composer.json")
    if package_root and not any((root / name).is_file() and not (root / name).is_symlink()
                                for name in markers):
        raise ValueError("Explicit package root needs a local package manifest")
    nested = False
    for parent in (root, *root.parents):
        if ((parent / "skills/project-init/SKILL.md").exists()
                and ((parent / "docs/MASTER_PROMPT.md").exists()
                     or (parent / "scripts/install.py").is_file())):
            raise ValueError("Refusing to scaffold inside the central library")
        if parent != root and (parent / ".git").exists():
            nested = True
    if nested and not (root / ".git").exists() and not package_root:
        raise ValueError("Use the project root or select a package with --package-root")
    branch = "unknown"
    if (root / ".git").exists() or (nested and package_root):
        try:
            result = subprocess.run(["git", "symbolic-ref", "--short", "HEAD"], cwd=root,
                                    capture_output=True, text=True, encoding="utf-8")
            if result.returncode == 0:
                branch = result.stdout.strip()
        except FileNotFoundError:
            pass
    files = MINIMAL.copy()
    if preferences == "skill-routing":
        files["AGENTS.md"] += (
            "\n\nUse concise progress. Verify changes. For word meanings, abbreviations, grammar or "
            "translation answer directly without tools or skills. Otherwise read the installed lead "
            "first: competing requirements or compatibility decisions -> engineering-principles; "
            "hosting costs or providers -> cloud-engineering; bug fixes -> systematic-debugging."
        )
    if mode != "minimal":
        docs = STANDARD.copy()
        if mode == "comprehensive":
            docs.update(EXTRA)
        for name, subject in docs.items():
            files[f"docs/{name}.md"] = f"# {name.title()}\n\n{subject} remain unverified."
    if (root / "docs/HANDOVER.md").exists():
        del files["HANDOVER.md"]
        files["AGENTS.md"] = files["AGENTS.md"].replace("HANDOVER.md", "docs/HANDOVER.md")
    for name in files:
        path = root / name
        if path.is_symlink() or path.parent.is_symlink() or path.parent.resolve() != path.parent:
            raise ValueError(f"Unsafe target {name}")
        if path.parent.exists() and not path.parent.is_dir():
            raise ValueError(f"Invalid directory for {name}")
    for name, content in files.items():
        path = root / name
        if path.exists():
            print("Preserve", name)
            continue
        if not dry_run:
            path.parent.mkdir(exist_ok=True)
            with path.open("x", encoding="utf-8") as stream:
                stream.write(content.format(date=datetime.date.today(), branch=branch) + "\n")
        print("Would create" if dry_run else "Created", name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--mode", choices=["minimal", "standard", "comprehensive"], default="minimal")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--preferences", choices=["skill-routing"],
                        help="Add optional defaults to a newly created AGENTS.md only")
    parser.add_argument("--package-root", action="store_true",
                        help="Explicitly select a manifest-bearing package within a monorepo")
    args = parser.parse_args()
    try:
        initialize(args.project, args.mode, args.dry_run, args.package_root, args.preferences)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
