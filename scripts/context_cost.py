"""Estimate context components separately using the catalog byte heuristic."""
import argparse
import sys
from library import ROOT, SKILLS, profile
from validate import metadata, read, tokens

# A task may use direct execution when the relevant package is absent.
TASKS = {
    "Small bug": ("systematic-debugging", "systematic-debugging/references/regression.md"),
    "Full-stack feature": ("implementation-planning frontend backend quality-assurance",
                           "implementation-planning/templates/slice.md backend/references/contracts.md"),
    "API implementation": ("backend", "backend/references/contracts.md"),
    "Cloud planning": ("cloud-engineering", "cloud-engineering/references/selection.md"),
    "UI redesign": ("frontend", "frontend/references/direction.md frontend/references/screens.md"),
    "CI failure": ("cicd", "cicd/references/pipeline.md"),
    "Session recovery": ("session-resume", ""),
    "Code review": ("code-review", ""),
    "Schema migration": ("database", "database/references/migration.md"),
    "Small documentation change": ("", ""),
}
PROFILES = ("minimal", "student", "standard", "gavin", "comprehensive")


def report(name):
    packages = {}
    for skill in profile("comprehensive"):
        _, discovery, body = metadata(read(SKILLS / skill / "SKILL.md"), skill)
        files = list((SKILLS / skill).rglob("*"))
        refs, templates = [sum(tokens(read(p)) for p in files
                               if p.is_file() and p.relative_to(SKILLS / skill).parts[0] == kind)
                           for kind in ("references", "templates")]
        packages[skill] = discovery, body, refs, templates
    rows = ["Profile | Discovery | All bodies | Mean body | Reference library | Templates",
            "---|---:|---:|---:|---:|---:"]
    for key in PROFILES:
        names = profile(key)
        d, b, r, t = [sum(packages[n][i] for n in names) for i in range(4)]
        rows.append(f"{key} | {d} | {b} | {b/len(names):.0f} | {r} | {t}")
    active = profile(name)
    base = sum(packages[n][0] for n in active) + tokens(read(ROOT / "AGENTS.md"))
    rows += ["", f"## Illustrative loads for {name}", "",
             "Scenario | Activated bodies | Optional reads | Memory and output | Total | Absent packages",
             "---|---:|---:|---:|---:|---"]
    for title, (skills, resources) in TASKS.items():
        wanted = set(skills.split())
        core = sum(packages[n][1] for n in wanted & active)
        optional = sum(tokens(read(SKILLS / p)) for p in resources.split() if p.split("/")[0] in active)
        extra = 0
        if title == "Session recovery":
            extra = tokens(read(SKILLS / "session-handover/templates/HANDOVER.md"))
            if "session-resume" in active:
                extra += tokens("Uncommitted changes\\nCommit matches HEAD\\n".replace("\\n", "\n"))
        missing = ", ".join(sorted(wanted - active)) or "—"
        rows.append(f"{title} | {core} | {optional} | {extra} | {base + core + optional + extra} | {missing}")
    return "\n".join(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="gavin")
    sys.stdout.reconfigure(errors="backslashreplace")
    print(report(parser.parse_args().profile))
