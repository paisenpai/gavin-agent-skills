"""Shared, offline catalog and profile resolution."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
VERSION = (ROOT / "VERSION").read_text().strip()
PATHS = json.loads((ROOT / "adapters/paths.json").read_text())
if not PATHS or set(PATHS.values()) != {".agents/skills", ".claude/skills"}:
    raise ValueError("Unsafe adapter paths")


def slug(value):
    if not isinstance(value, str) or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", value) or len(value) > 64:
        raise ValueError(f"Invalid name: {value!r}")
    if value.split(".")[0] in {"con", "aux", "prn", "nul"} or re.fullmatch("(com|lpt)[0-9]", value):
        raise ValueError("Reserved filename")
    return value


def members(names):
    if not isinstance(names, list):
        raise ValueError("Expected a list of skills")
    for name in names:
        if not (SKILLS / slug(name) / "SKILL.md").is_file():
            raise ValueError(f"Unknown skill: {name}")
    return set(names)


def profile(name, seen=(), *, directory=None):
    if name in seen:
        raise ValueError(f"Circular profile: {seen}")
    directory = directory or ROOT / "profiles"
    path = directory / (slug(name) + ".json")
    if not path.is_file():
        raise ValueError(f"Unknown profile {name}. Choose free or subscription.")
    spec = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(spec, dict) or set(spec) - {"extends", "skills", "exclude"}:
        raise ValueError(f"Invalid profile: {name}")
    base = profile(spec["extends"], seen + (name,), directory=directory) if "extends" in spec else set()
    result = (base | members(spec["skills"])) - members(spec.get("exclude", []))
    if not result:
        raise ValueError("Empty profile")
    return result
