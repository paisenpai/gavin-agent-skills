"""Exercise a trusted local build in temporary homes. Executes package code."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from library import PATHS, ROOT, VERSION, profile


def exercise(archive, digest, base, previous=None):
    with zipfile.ZipFile(archive) as build:
        build.extractall(base)
    runner = base / archive.stem
    prompt = Path("docs/MASTER_PROMPT.md")
    assert (runner / prompt).read_bytes() == (ROOT / prompt).read_bytes()
    for source in (ROOT / "skills").rglob("*"):
        if source.is_file() and "__pycache__" not in source.parts:
            assert (runner / source.relative_to(ROOT)).read_bytes() == source.read_bytes(), source
    home = base / "home"
    project = base / "app"
    home.mkdir()
    project.mkdir()
    env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))

    def run(*args):
        process = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=runner,
                                 env=env, capture_output=True, encoding="utf-8")
        if process.returncode:
            raise RuntimeError(process.stderr)
        return process.stdout

    run("scripts/validate.py")
    run("benchmarks/evaluate.py", "validate")
    run("-m", "unittest", "discover", "-s", "tests")
    if previous:
        # Only execute the reviewed historical ZIP, never a user-supplied arbitrary installer.
        expected = "92c4472fce1feb8c711d4e21829e5642a39322c98c1a1bc52559d08cb4cb514f"
        if hashlib.sha256(previous.read_bytes()).hexdigest() != expected:
            raise ValueError("Unrecognized previous release")
        with zipfile.ZipFile(previous) as old:
            old.extractall(base)
        old_runner = base / "gavin-agent-skills-0.1.0"
        subprocess.run([sys.executable, "scripts/install.py", "--profile", "standard"],
                       cwd=old_runner, env=env, capture_output=True, check=True)
        user = home / ".agents/skills/personal"
        user.mkdir()
        (user / "SKILL.md").write_bytes(b"mine")
        run("scripts/profile.py", "switch", "subscription")
        run("scripts/doctor.py", "--profile", "subscription", "--exact")
        assert (user.parent / "frontend/references/screens.md").is_file()
        run("scripts/uninstall.py")
        assert list(user.parent.iterdir()) == [user]
        assert (user / "SKILL.md").read_bytes() == b"mine"
        print("Verified 0.1.0 upgrade, resources and unrelated file preservation")
        # Separate clean destination for the full installation matrix.
        home = base / "clean"
        home.mkdir()
        env.update(HOME=str(home), USERPROFILE=str(home))
    for path in sorted((runner / "profiles").glob("*.json")):
        run("scripts/install.py", "--profile", path.stem, "--global", "--agent", "all", "--sync")
        run("scripts/doctor.py", "--agent", "all", "--profile", path.stem, "--exact")
        expected = profile(path.stem)
        for folder in set(PATHS.values()):
            assert {p.name for p in (home / folder).iterdir()} == expected
        print(path.stem, len(expected))
    run("scripts/update.py", "--agent", "all")
    run("scripts/uninstall.py", "--agent", "all")
    assert not list(home.glob("**/skills/*"))
    run("skills/project-init/scripts/initialize.py", project, "--mode", "standard")
    lock = project / "skills.lock.json"
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
    lock.write_text(json.dumps(dict(repository="paisenpai/gavin-agent-skills", version=revision,
                                    sha256=digest, profile="subscription", additionalSkills=["performance"])))
    run("scripts/bootstrap.py", lock, "--project", project, "--archive", archive)
    run("scripts/doctor.py", "--project", project)
    assert {p.name for p in (project / ".agents/skills").iterdir()} == profile("subscription") | {"performance"}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, help="Original reviewed v0.1.0 ZIP")
    options = parser.parse_args()
    archive = ROOT / "dist" / f"gavin-agent-skills-{VERSION}.zip"
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert digest == archive.with_suffix(".zip.sha256").read_text().split()[0]
    with tempfile.TemporaryDirectory(prefix="release review ") as tmp:
        exercise(archive, digest, Path(tmp), options.previous)
    print("Release passed", digest)
