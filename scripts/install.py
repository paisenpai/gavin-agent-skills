"""Manage only unchanged entries recorded in this checkout's installation manifest."""
import argparse
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from contextlib import ExitStack
from pathlib import Path

from library import ROOT, PATHS, SKILLS, VERSION, members, profile, slug


def linked(path):
    return path.is_symlink() or (os.path.lexists(path) and
                                 bool(getattr(path.lstat(), "st_file_attributes", 0) & 1024))


def inventory(folder):
    if linked(folder) or not folder.is_dir():
        raise ValueError(f"Expected real directory: {folder}")
    files = {}
    for path in sorted(folder.iterdir()):
        key = path.name
        if linked(path):
            raise ValueError(f"Nested link: {path}")
        if path.is_dir():
            files[key] = inventory(path)
        elif path.is_file():
            files[key] = hashlib.sha256(path.read_bytes()).hexdigest()
        else:
            raise ValueError(f"Special file: {path}")
    return files


def create(src, dst, mode):
    if mode == "copy":
        shutil.copytree(src, dst)
    elif mode == "junction":
        if os.name != "nt":
            raise ValueError("Junctions require Windows. Try --mode copy")
        import _winapi
        if not hasattr(_winapi, "CreateJunction"):
            raise ValueError("Junctions unsupported by this Python. Try --mode copy")
        _winapi.CreateJunction(str(src), str(dst))
    else:
        dst.symlink_to(src, target_is_directory=True)


def check_owned(path, record):
    mode = record["mode"]
    if mode == "copy":
        valid = inventory(path) == record["files"]
    else:
        valid = mode in ("junction", "link") and linked(path) and os.readlink(path) == record["target"]
    if not valid:
        raise ValueError(f"Modified entry preserved: {path}")


def move(source, target, undo):
    if os.path.lexists(target):
        raise ValueError(f"Destination occupied: {target}")
    source.rename(target)
    undo.callback(target.rename, source)


def records_for(root):
    for path in (root.parent, root):
        if linked(path) or (path.exists() and not path.is_dir()):
            raise ValueError(f"Unsafe skills root: {path}")
    manifest = root.parent / ".gavin-managed.json"
    backups = root.parent / ".gavin-backups"
    if linked(manifest) or linked(backups):
        raise ValueError("Refusing linked management paths")
    records = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    if not isinstance(records, dict):
        raise ValueError("Invalid manifest")
    for key in records:
        slug(key)
        if not isinstance(records[key], dict):
            raise ValueError(f"Invalid ownership record: {key}")
    return records


def manage(root, args, selected, undo, temps):
    records = records_for(root)
    manifest = root.parent / ".gavin-managed.json"
    backups = root.parent / ".gavin-backups"
    action = args.action
    if action == "doctor" and args.exact:
        if selected is None:
            raise ValueError("--exact needs a profile or explicit skills")
        missing = selected - set(records)
        extra = set(records) - selected
        if missing or extra:
            raise ValueError(f"{root}: missing {sorted(missing)}, extra managed skills {sorted(extra)}")
    names = set(records) if selected is None else selected
    if action == "install" and args.sync:
        names = names | set(records)
    if not names and action != "uninstall":
        raise ValueError(f"No managed skills in {root}")
    stage = None
    for name in sorted(names):
        dst, src, backup = root / name, SKILLS / name, backups / name
        old = records.get(name)
        remove = action == "uninstall" or (args.sync and name not in selected)
        if old is not None:
            check_owned(dst, old)
        elif action != "install":
            raise ValueError(f"Unmanaged: {dst}")
        conflict = old is None and os.path.lexists(dst)
        if conflict and (not args.backup or linked(dst) or os.path.lexists(backup)):
            raise ValueError(f"Conflict preserved: {dst}. Review before using --backup")
        if action == "doctor":
            if not (dst / "SKILL.md").is_file():
                raise ValueError(f"Broken installation: {dst}")
            print("OK", old["mode"], dst, old["version"])
            continue
        mode = old["mode"] if action == "update" or (old and args.mode is None) else args.mode or "copy"
        if not remove:
            if linked(SKILLS) or not (src / "SKILL.md").is_file():
                raise ValueError(f"Missing or unsafe source: {src}")
            files = inventory(src)
            if old and old["mode"] == mode and old["version"] == VERSION and (
                old.get("files") == files if mode == "copy" else dst.resolve() == src and dst.exists()
            ):
                print("unchanged", mode, dst)
                continue
        print("remove" if remove else mode, dst, "(backup)" if conflict else "")
        if args.dry_run:
            continue
        if stage is None:
            root.mkdir(parents=True, exist_ok=True)
            stage = Path(temps.enter_context(tempfile.TemporaryDirectory(dir=root.parent)))
        if conflict:
            backups.mkdir(exist_ok=True)
            move(dst, backup, undo)
        if old:
            move(dst, stage / ("old-" + name), undo)
        saved = conflict or bool(old and old["backup"])
        if remove:
            del records[name]
            if saved:
                move(backup, dst, undo)
            continue
        fresh = stage / ("new-" + name)
        create(src, fresh, mode)
        record = dict(mode=mode, version=VERSION, backup=saved)
        if mode == "copy":
            record["files"] = files
        else:
            record["target"] = os.readlink(fresh)
        check_owned(fresh, record)
        move(fresh, dst, undo)
        records[name] = record
    if stage:
        if manifest.exists():
            move(manifest, stage / "previous.json", undo)
        if records:
            out = stage / "manifest.json"
            out.write_text(json.dumps(records, indent=2, sort_keys=True), encoding="utf-8")
            move(out, manifest, undo)


def destinations(agent, project):
    paths = set(PATHS.values()) if agent == "all" else {PATHS[agent]}
    base = (project or Path.home()).expanduser().resolve(strict=True)
    if project and (base == ROOT or ROOT in base.parents):
        raise ValueError("Choose an application outside the central checkout")
    if not base.is_dir():
        raise ValueError("Expected an existing directory")
    for path in sorted(paths):
        yield base / path, sorted(name for name, value in PATHS.items() if value == path)


def run(args):
    if args.list:
        print("Profiles:", *sorted(p.stem for p in (ROOT / "profiles").glob("*.json")))
        print("Skills:", *sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md")))
        return
    selected = None
    if args.action == "install" or args.profile or args.skill:
        base = profile(args.profile or "free") if args.profile or not args.skill else set()
        selected = (base | members(args.skill)) - members(args.exclude)
        if not selected:
            raise ValueError("Empty selection")
    elif args.exclude:
        raise ValueError("Exclusions require a profile or skill")
    if args.sync and (not args.profile or args.action != "install"):
        raise ValueError("--sync requires install with an explicit profile")
    roots = list(destinations(args.agent, args.project))
    with ExitStack() as temps, ExitStack() as undo:
        for root, clients in roots:
            if args.sync and len(clients) > 1:
                print("Shared installation affects", ", ".join(clients))
            manage(root, args, selected, undo, temps)
        if args.sync and not args.dry_run:
            check = copy.copy(args)
            check.action, check.sync, check.exact = "doctor", False, True
            for root, _ in roots:
                manage(root, check, selected, undo, temps)
        undo.pop_all()


def main(action="install", argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.set_defaults(action=action)
    parser.add_argument("--agent", choices=[*PATHS, "all"], default="codex")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--project", type=Path, nargs="?", const=Path.cwd())
    scope.add_argument("--global", action="store_true", help="user home (default)")
    parser.add_argument("--profile", help="free (default) or subscription")
    parser.add_argument("--skill", action="append", default=[])
    parser.add_argument("--exclude", action="append", default=[])
    parser.add_argument("--mode", choices=["copy", "link", "junction"], default="copy")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--backup", action="store_true")
    parser.add_argument("--sync", action="store_true", help="remove managed skills outside profile")
    parser.add_argument("--list", action="store_true")
    if action == "doctor":
        parser.add_argument("--exact", action="store_true", help="also reject extra managed skills")
    try:
        run(parser.parse_args(argv))
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
