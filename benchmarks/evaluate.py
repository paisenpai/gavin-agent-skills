"""Generate a blinded prompt queue and aggregate human-scored observations offline."""
import argparse
import json
import math
import sys
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent
PROFILES = ("none", "minimal", "standard", "student", "comprehensive")
FLAGS = ("completed", "correct", "regression", "recovery", "handover", "avoided_repeat")
COUNTS = ("input_tokens", "output_tokens", "tool_calls", "seconds", "unnecessary_edits", "failed_attempts")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


sys.path.insert(0, str(BASE.parent / "scripts"))
from library import profile as resolve_profile


def installed(profile):
    return set() if profile == "none" else resolve_profile(profile)


def matrix():
    tasks = load(BASE / "tasks.json")
    ids = [task["id"] for task in tasks]
    if len(set(ids)) != len(ids) or not ids:
        raise ValueError("Invalid task IDs")
    for profile in PROFILES:
        skills = installed(profile)
        for task in tasks:
            target = task["skill"]
            if target and target not in installed("comprehensive"):
                raise ValueError("Unknown target " + target)
            yield profile, task, target if target in skills else ""


def create(model, settings):
    return dict(model=model, settings=settings, runs=[
        dict(profile=profile, task=task["id"], prompt=task["prompt"], observed=False,
             primary=None, **dict.fromkeys(FLAGS + COUNTS))
        for profile, task, _ in matrix()
    ])


def summarize(sheet):
    if not sheet["model"].strip() or not sheet["settings"].strip():
        raise ValueError("Model version and settings required")
    expected = {(p, t["id"]): (t["prompt"], target) for p, t, target in matrix()}
    groups = {p: [] for p in PROFILES}
    for row in sheet["runs"]:
        p = row["profile"]
        prompt, target = expected.pop((p, row["task"]))
        if prompt != row["prompt"] or type(row["observed"]) is not bool:
            raise ValueError("Changed prompt or invalid observation flag")
        if not row["observed"]:
            continue
        for key in FLAGS + COUNTS:
            value = row[key]
            if value is None and key not in ("completed", "correct"):
                continue
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError("Invalid metric " + key)
            if key != "seconds" and int(value) != value or key in FLAGS and value > 1:
                raise ValueError("Out of range " + key)
        primary = row["primary"]
        if primary is not None and primary and primary not in installed(p):
            raise ValueError("Skill unavailable in " + p)
        groups[p].append(dict(row, activation=None if primary is None or p == "none"
                              else int(primary == target)))
    if expected:
        raise ValueError("Missing tasks")
    report = {"model": sheet["model"], "settings": sheet["settings"]}
    for profile, rows in groups.items():
        metrics = {"observations": len(rows)}
        for key in FLAGS + COUNTS + ("activation",):
            values = [r[key] for r in rows if r[key] is not None]
            if values:
                metrics[key] = {"mean": mean(values), "n": len(values)}
        report[profile] = metrics
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    new = sub.add_parser("create")
    new.add_argument("sheet", type=Path)
    new.add_argument("--model", required=True)
    new.add_argument("--settings", required=True)
    sub.add_parser("report").add_argument("sheet", type=Path)
    try:
        args = parser.parse_args()
        if args.action == "create":
            data = create(args.model, args.settings)
            with args.sheet.open("x", encoding="utf-8") as output:
                json.dump(data, output, indent=2)
        else:
            print(json.dumps(summarize(load(args.sheet)), indent=2))
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.error(str(error))
