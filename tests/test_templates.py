import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class PipelineTemplates(unittest.TestCase):
    def test_gitlab_unit_job(self):
        root = Path(__file__).resolve().parents[1]
        template = root / "skills/cicd/templates/gitlab-unittest.yml"
        pipeline = json.loads(template.read_text(encoding="utf-8"))
        self.assertEqual(list(pipeline), ["python-unit"])
        job = pipeline["python-unit"]
        self.assertEqual(set(job), {"stage", "interruptible", "script"})
        self.assertEqual(job["stage"], "test")
        self.assertIs(job["interruptible"], True)
        commands = job["script"]
        self.assertEqual(commands, [
            "python --version",
            "python -m unittest discover -s tests",
        ])
        for expected in (0, 1):
            with self.subTest(exit_code=expected), tempfile.TemporaryDirectory() as tmp:
                tests = Path(tmp) / "tests"
                tests.mkdir()
                (tests / "test_fixture.py").write_text(
                    "import unittest\n"
                    "class Fixture(unittest.TestCase):\n"
                    "    def test_value(self):\n"
                    f"        self.assertEqual(0, {expected})\n",
                    encoding="utf-8",
                )
                for command in commands:
                    result = subprocess.run(
                        [sys.executable, *command.split()[1:]], cwd=tmp,
                        capture_output=True, text=True, timeout=30,
                    )
                    if result.returncode:
                        break
                self.assertEqual(result.returncode, expected, result.stderr)
                self.assertIn("Ran 1 test", result.stderr)
                if expected:
                    self.assertIn("failures=1", result.stderr)
