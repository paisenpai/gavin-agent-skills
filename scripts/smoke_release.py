"""Exercise a trusted local build in temporary homes. Executes package code."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from library import ROOT, VERSION, profile


def exercise(archive, digest, base):
    with zipfile.ZipFile(archive) as build:
        build.extractall(base)
    runner = base / archive.stem
    prompt = Path("docs/MASTER_PROMPT.md")
    assert (runner / prompt).read_bytes() == (ROOT / prompt).read_bytes()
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
    run("-m", "unittest", "discover", "-s", "tests")
    for path in sorted((runner / "profiles").glob("*.json")):
        run("scripts/install.py", "--profile", path.stem, "--global", "--agent", "all", "--sync")
        run("scripts/doctor.py", "--agent", "all")
        expected = profile(path.stem)
        for folder in (".agents", ".claude"):
            assert {p.name for p in (home / folder / "skills").iterdir()} == expected
        print(path.stem, len(expected))
    run("scripts/update.py", "--agent", "all")
    run("scripts/uninstall.py", "--agent", "all")
    assert not list(home.glob("*/skills/*"))
    run("skills/project-init/scripts/initialize.py", project, "--mode", "standard")
    lock = project / "skills.lock.json"
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
    lock.write_text(json.dumps(dict(repository="paisenpai/gavin-agent-skills", version=revision,
                                    sha256=digest, profile="student", additionalSkills=["backend"])))
    run("scripts/bootstrap.py", lock, "--project", project, "--archive", archive)
    run("scripts/doctor.py", "--project", project)
    assert {p.name for p in (project / ".agents/skills").iterdir()} == profile("student") | {"backend"}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    archive = ROOT / "dist" / f"gavin-agent-skills-{VERSION}.zip"
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert digest == archive.with_suffix(".zip.sha256").read_text().split()[0]
    with tempfile.TemporaryDirectory(prefix="release review ") as tmp:
        exercise(archive, digest, Path(tmp))
    print("Release passed", digest)
