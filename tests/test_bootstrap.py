import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Bootstrap(unittest.TestCase):
    def test_verified_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            archive = project / "test.zip"
            cfg = project / "lock.json"
            with zipfile.ZipFile(archive, "w") as out:
                for folder in ["profiles", "skills"]:
                    for file in (ROOT / folder).rglob("*"):
                        if file.is_file() and "__pycache__" not in file.parts:
                            out.write(file, "gavin-agent-skills-test/" + file.relative_to(ROOT).as_posix())
                out.writestr("scripts/install.py", "raise RuntimeError()")
            config = dict(repository="paisenpai/gavin-agent-skills", version="1"*40,
                          profile="minimal", additionalSkills=["frontend"], excludedSkills=["tool-efficiency"])

            def run(expected):
                cfg.write_text(json.dumps(config))
                proc = subprocess.run([sys.executable, ROOT / "scripts/bootstrap.py", cfg,
                                       "--archive", archive], cwd=tmp, capture_output=True)
                self.assertEqual(proc.returncode, expected, proc.stderr)

            config["sha256"] = "0"*64
            run(2)
            self.assertFalse((project / ".agents").exists())
            config["sha256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
            run(0)
            run(0)
            self.assertTrue((project / ".agents/skills/frontend/SKILL.md").exists())
            self.assertFalse((project / ".agents/skills/tool-efficiency").exists())
            with zipfile.ZipFile(archive, "a") as out:
                out.writestr("skills/../../escape", "x")
            config["sha256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
            run(2)
