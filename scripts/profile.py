"""Inspect directories and replace managed profiles using the transactional installer."""
import argparse
from pathlib import Path
import sys

from install import check_owned, destinations, records_for, run
from library import PATHS, ROOT, members, profile


def names(items):
    return ", ".join(sorted(items)) or "(none)"


def compare(current, target):
    print("Add:", names(target - current))
    print("Remove:", names(current - target))


def inspect(args):
    profiles = {p.stem: profile(p.stem) for p in sorted((ROOT / "profiles").glob("*.json"))}
    if args.command == "list":
        print("AI model access presets only. Free (default) loads fewer skills. Subscription adds specialists for paid model plans.")
        for key, skills in profiles.items():
            print(key, len(skills), names(skills))
        return
    if args.command == "compare":
        compare(profile(args.before), profile(args.after))
        return
    for root, clients in destinations(args.agent, args.project):
        print(root, "used by", names(clients))
        records = records_for(root)
        current = set(records)
        for name, record in records.items():
            check_owned(root / name, record)
            if not (root / name / "SKILL.md").is_file():
                raise ValueError(f"Broken skill: {name}")
        matches = [k for k, skills in profiles.items() if current == skills]
        print("Current:", names(matches) if matches else "custom" if current else "unmanaged")
        print("Managed:", names(current))
        if current and not matches:
            closest = min(profiles, key=lambda key: len(profiles[key] ^ current))
            print("Nearest:", closest)
            print("Additional:", names(current - profiles[closest]))
            print("Missing:", names(profiles[closest] - current))
        if args.command == "switch":
            target = profile(args.profile) | members(args.skill)
            print("Target:", args.profile, "explicit extras:", names(set(args.skill)))
            compare(current, target)
    if args.command == "switch":
        run(args)


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    diff = commands.add_parser("compare")
    diff.add_argument("before")
    diff.add_argument("after")
    current = commands.add_parser("current")
    switch = commands.add_parser("switch")
    for sub in (current, switch):
        sub.add_argument("--agent", choices=[*PATHS, "all"], default="codex")
        scope = sub.add_mutually_exclusive_group()
        scope.add_argument("--project", type=Path, nargs="?", const=Path.cwd())
        scope.add_argument("--global", action="store_true")
    switch.add_argument("profile")
    switch.add_argument("--extra", "--skill", dest="skill", action="append", default=[])
    switch.add_argument("--mode", choices=["copy", "junction", "link"])
    switch.add_argument("--dry-run", action="store_true")
    switch.set_defaults(action="install", sync=True, exclude=[], backup=False, list=False)
    try:
        inspect(parser.parse_args(argv))
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
