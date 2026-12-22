"""Prepare and score controlled trials locally. Never invokes a model."""
import argparse
import json
import math
import sys
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / "scripts"))
from library import profile as resolve_profile

LEGACY = ("none", "minimal", "standard", "student", "comprehensive")
PROFILES = LEGACY + ("gavin",)
FLAGS = ("completed", "correct", "regression", "recovery", "handover", "avoided_repeat", "verified")
COUNTS = ("input_tokens", "output_tokens", "tool_calls", "seconds", "unnecessary_edits", "failed_attempts")
ROUTES = ("activation", "lead_first", "lead_read", "abstained", "missed",
          "unnecessary", "duplicate", "conflicting", "excess_context")
DEFAULTS = {
    "full": (PROFILES, None),
    "smoke": (("none", "standard", "gavin"), ("function", "cloud", "trivial")),
    "routing": (("comprehensive",), None),
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def installed(profile):
    if profile in ("free", "subscription"):
        return resolve_profile(profile)
    return set() if profile == "none" else resolve_profile(profile, directory=BASE / "legacy")


def routing(skills):
    cases = load(BASE / "routing.json")
    if set(cases) != skills:
        raise ValueError("Incomplete routing coverage")
    for name, prompts in cases.items():
        if not isinstance(prompts, list) or len(prompts) != 4:
            raise ValueError("Need two positive and two negative prompts for " + name)
        for i, prompt in enumerate(prompts):
            yield dict(id=f"{name}-{i+1}", prompt=prompt, skill=name if i < 2 else "")
    yield dict(id="multi", prompt="Implement a keyboard-accessible form and a new server endpoint for submissions.",
               skill="frontend", extra=["backend"])
    yield dict(id="ambiguous", prompt="Make it better.", skill="")


def select(options, available):
    if not options or len(set(options)) != len(options) or set(options) - set(available):
        raise ValueError("Invalid or duplicate selection")
    return list(options)


def matrix(tier="full", profiles=None, tasks=None, limit=None):
    default_profiles, default_tasks = DEFAULTS[tier]
    profiles = select(default_profiles if profiles is None else profiles, PROFILES + ("free", "subscription"))
    skills = installed("comprehensive")
    fixtures = list(routing(skills)) if tier == "routing" else load(BASE / "tasks.json")
    ids = [t["id"] for t in fixtures]
    select(ids, ids)
    prompts = set()
    for t in fixtures:
        if (not t["id"].strip() or not t["prompt"].strip() or t["prompt"] in prompts
                or t["skill"] not in skills | {""} or set(t.get("extra", [])) - skills
                or tier != "routing" and not t["rubric"].strip()):
            raise ValueError("Invalid fixture " + t["id"])
        prompts.add(t["prompt"])
    chosen = select((default_tasks or ids) if tasks is None else tasks, ids)
    if limit is not None and (type(limit) is not int or limit < 1):
        raise ValueError("Expected a positive trial limit")
    catalog = dict(zip(ids, fixtures))
    membership = {p: installed(p) for p in profiles}
    # Interleave capped trials so small budgets still include matched conditions.
    pairs = [(p, i) for p in profiles for i in chosen]
    if limit is not None:
        pairs = [(p, i) for i in chosen for p in profiles][:limit]
    for p, i in pairs:
        t = catalog[i]
        targets = [s for s in [t["skill"]] + t.get("extra", []) if s in membership[p]]
        yield p, t, targets


def create(model, settings, tier="full", profiles=None, tasks=None, limit=None):
    plan = dict(tier=tier, profiles=profiles, tasks=tasks, limit=limit)
    if not model.strip() or not settings.strip():
        raise ValueError("Model version and settings required")
    runs = []
    for p, t, _ in matrix(**plan):
        metrics = () if tier == "routing" else FLAGS + COUNTS
        runs.append(dict(profile=p, task=t["id"], prompt=t["prompt"], observed=False,
                         primary=None, trace=None, conflicting=None, excess_context=None,
                         **dict.fromkeys(metrics)))
    return dict(model=model, settings=settings, plan=plan, runs=runs)


def check(value, key, required=False):
    if value is None and not required:
        return
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError("Invalid metric " + key)
    if (key != "seconds" and int(value) != value) or (key not in COUNTS and value > 1):
        raise ValueError("Out of range " + key)


def score(row, targets, available, routing_only):
    metrics = {}
    if not routing_only:
        for key in FLAGS + COUNTS:
            metrics[key] = row.get(key)
            check(metrics[key], key, key in ("completed", "correct"))
    for key in ("conflicting", "excess_context"):
        metrics[key] = row.get(key)
        check(metrics[key], key)
    trace = row.get("trace")
    primary = row["primary"]
    if trace is not None:
        if not isinstance(trace, list) or set(trace) - available:
            raise ValueError("Invalid activation trace")
        first = trace[0] if trace else ""
        if primary is not None and first != primary:
            raise ValueError("Inconsistent primary")
        primary = first
        metrics.update(missed=int(bool(set(targets) - set(trace))),
                       unnecessary=int(bool(set(trace) - set(targets))),
                       duplicate=int(len(trace) != len(set(trace))))
    if primary is None and routing_only:
        raise ValueError("Observable selection required")
    if primary is not None and primary != "" and primary not in available:
        raise ValueError("Unavailable primary")
    if primary is not None and row["profile"] != "none":
        metrics["activation"] = int(primary == (targets[0] if targets else ""))
        # Preserve the legacy rate while separating positive and negative trials.
        if targets:
            metrics["lead_first"] = metrics["activation"]
            if trace is not None:
                metrics["lead_read"] = int(targets[0] in trace)
        else:
            metrics["abstained"] = metrics["activation"]
    return metrics


def summarize(sheet):
    if not sheet["model"].strip() or not sheet["settings"].strip():
        raise ValueError("Model version and settings required")
    plan = sheet.get("plan", dict(profiles=LEGACY))
    expected = {(p, t["id"]): (t["prompt"], targets) for p, t, targets in matrix(**plan)}
    groups = {p: {} for p, _ in expected}
    membership = {p: installed(p) for p in groups}
    for row in sheet["runs"]:
        p, task = row["profile"], row["task"]
        if (p, task) not in expected:
            raise ValueError("Unexpected or repeated trial")
        prompt, targets = expected.pop((p, task))
        if prompt != row["prompt"] or type(row["observed"]) is not bool:
            raise ValueError("Changed prompt or invalid observation flag")
        if row["observed"]:
            groups[p][task] = score(row, targets, membership[p], plan.get("tier") == "routing")
    if expected:
        raise ValueError("Missing tasks")
    report = dict(model=sheet["model"], settings=sheet["settings"], paired_vs_none={})
    baseline = groups.get("none", {})
    for profile, rows in groups.items():
        metrics = {"observations": len(rows)}
        paired = {}
        for key in FLAGS + COUNTS + ROUTES:
            values = {i: r[key] for i, r in rows.items() if r.get(key) is not None}
            if values:
                metrics[key] = {"mean": mean(values.values()), "n": len(values)}
            deltas = [x - baseline[i][key] for i, x in values.items()
                      if baseline.get(i, {}).get(key) is not None]
            if deltas and profile != "none":
                paired[key] = dict(mean=mean(deltas), n=len(deltas))
        if paired:
            report["paired_vs_none"][profile] = paired
        report[profile] = metrics
    return report


def offline():
    import validate
    validate.audit()
    validate.catalog()
    probe = create("fixture", "offline", "routing", tasks=["multi"])
    probe["runs"][0].update(observed=True, trace=["frontend", "backend"])
    metrics = summarize(probe)["comprehensive"]
    if metrics["activation"]["mean"] != 1 or metrics["missed"]["mean"] != 0:
        raise ValueError("Scoring sanity check failed")
    sizes = {}
    for tier in DEFAULTS:
        sheet = create("fixture", "offline", tier)
        summarize(sheet)
        sizes[tier] = len(sheet["runs"])
    if not installed("standard") <= installed("gavin"):
        raise ValueError("Gavin should extend Standard")
    return dict(planned=sizes, profiles={p: sorted(installed(p)) for p in PROFILES})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("validate")
    new = sub.add_parser("create")
    new.add_argument("sheet", type=Path)
    new.add_argument("--model", required=True)
    new.add_argument("--settings", required=True)
    new.add_argument("--tier", choices=DEFAULTS, default="full")
    new.add_argument("--profiles", nargs="+", choices=PROFILES + ("free", "subscription"))
    new.add_argument("--tasks", nargs="+")
    new.add_argument("--limit", type=int)
    for action in ("report", "pending"):
        sub.add_parser(action).add_argument("sheet", type=Path)
    try:
        args = parser.parse_args()
        if args.action == "create":
            data = create(args.model, args.settings, args.tier, args.profiles, args.tasks, args.limit)
            with args.sheet.open("x", encoding="utf-8") as output:
                json.dump(data, output, indent=2)
        elif args.action == "validate":
            print(json.dumps(offline(), indent=2))
        else:
            sheet = load(args.sheet)
            report = summarize(sheet)
            if args.action == "pending":
                report = [r for r in sheet["runs"] if not r["observed"]]
            print(json.dumps(report, indent=2))
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        parser.error(str(error))
