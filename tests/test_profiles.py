from fixtures_home import TARGET
import io
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from fixtures_home import scratch

ROOT = TARGET
sys.path.insert(0, str(ROOT / "scripts"))
import install
from library import profile, SKILLS


class Profiles(unittest.TestCase):
    def setUp(self):
        temp = scratch()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "project 東京"
        self.project.mkdir()
        self.root = self.project / ".agents/skills"

    def cli(self, *args, success=True):
        env = dict(os.environ, PYTHONIOENCODING="ascii")
        result = subprocess.run([sys.executable, ROOT / "scripts/profile.py", *args,
                                 "--project", self.project], capture_output=True, env=env)
        self.assertEqual(success, result.returncode == 0, result.stderr)
        return result.stdout.decode("ascii")

    def test_usage_tiers(self):
        self.assertEqual({p.stem for p in (ROOT / "profiles").glob("*.json")},
                         {"free", "subscription"})
        self.assertEqual(len(profile("free")), 9)
        self.assertIn("project-init", profile("free"))
        self.assertNotIn("student-workflow", profile("subscription"))
        self.cli("switch", "gavin", success=False)
        self.assertFalse(self.root.exists())

    def test_exact_subscription(self):
        self.assertEqual(len(profile("subscription")), 21)
        self.assertLess(profile("free"), profile("subscription"))
        self.assertIn("Shared installation", self.cli("switch", "subscription", "--dry-run"))
        self.assertFalse(self.root.exists())
        self.cli("switch", "subscription")
        self.assertIn("Current: subscription", self.cli("current", "--agent", "gemini-cli"))
        self.assertIn("Remove:", self.cli("switch", "free", "--dry-run"))
        self.cli("switch", "free", "--extra", "performance")
        status = self.cli("current")
        self.assertIn("Current: custom", status)
        self.assertIn("Additional: performance", status)
        self.assertEqual({p.name for p in self.root.iterdir()}, profile("free") | {"performance"})

    def test_modified_reference(self):
        self.cli("switch", "subscription")
        ref = self.root / "frontend/references/screens.md"
        self.assertEqual(ref.read_bytes(), (SKILLS / "frontend/references/screens.md").read_bytes())
        ref.write_bytes(b"personal edit")
        self.cli("switch", "free", success=False)
        self.assertEqual(ref.read_bytes(), b"personal edit")
        self.assertEqual({p.name for p in self.root.iterdir()}, profile("subscription"))

    def test_interrupt_and_failed_verification(self):
        self.cli("switch", "subscription", "--agent", "all")
        before = install.inventory(self.project)
        original = install.manage
        for error in [KeyboardInterrupt, OSError]:
            def fail(root, args, selected, undo, temps):
                original(root, args, selected, undo, temps)
                if args.action == ("install" if error == KeyboardInterrupt else "doctor"):
                    raise error("injected")
            with patch.object(install, "manage", fail), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                with self.assertRaises((error, SystemExit)):
                    install.main(argv=["--project", str(self.project), "--agent", "all",
                                       "--profile", "free", "--sync"])
            self.assertEqual(before, install.inventory(self.project))

    def test_update_resources(self):
        src = self.project / "source"
        folder = src / "backend"
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text("test")
        args = ["--project", str(self.project), "--skill", "backend"]
        with patch.object(install, "SKILLS", src), redirect_stdout(io.StringIO()):
            install.main(argv=args)
            (folder / "guide.md").write_text("new")
            install.main("update", args)
            self.assertEqual((self.root / "backend/guide.md").read_text(), "new")
