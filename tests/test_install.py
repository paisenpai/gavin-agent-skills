from fixtures_home import TARGET
import io
import os
import sys
from fixtures_home import scratch
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(TARGET / "scripts"))
import install
import library


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = scratch(prefix="test skills ")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.root = self.home / ".agents/skills"
        self.skill = self.root / "backend"
        self.one = ["--skill", "backend"]
        self.manifest = self.root.parent / ".gavin-managed.json"

    def cli(self, *args, action="install"):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            install.main(action, ["--project", str(self.home), *args])

    def test_copy_lifecycle(self):
        self.cli(*self.one, "--dry-run")
        self.assertFalse(self.root.exists())
        self.cli(*self.one)
        timestamp = self.manifest.stat().st_mtime_ns
        self.cli(*self.one)
        self.assertEqual(timestamp, self.manifest.stat().st_mtime_ns)
        (self.root / "personal").mkdir()
        self.cli(action="doctor")
        with patch.object(install, "VERSION", "0.2"):
            self.cli(action="update")
            self.assertIn("0.2", self.manifest.read_text())
        self.cli(action="uninstall")
        self.assertEqual(list(self.root.iterdir()), [self.root / "personal"])
        self.assertFalse(self.manifest.exists())

    def test_backup_restore(self):
        self.skill.mkdir(parents=True)
        custom = self.skill / "mine"
        custom.write_text("preserve")
        with self.assertRaises(SystemExit):
            self.cli(*self.one)
        self.cli(*self.one, "--backup")
        self.cli(action="uninstall")
        self.assertEqual(custom.read_text(), "preserve")

    def test_preserve_edits(self):
        self.cli(*self.one)
        (self.skill / "new").touch()
        for action in ["doctor", "update", "uninstall"]:
            with self.assertRaises(SystemExit):
                self.cli(action=action)
        self.assertTrue((self.skill / "new").exists())

    def test_shared_global(self):
        with patch.object(Path, "home", return_value=self.home), redirect_stdout(io.StringIO()):
            install.main(argv=["--global", "--agent", "all", "--profile", "subscription"])
            install.main("doctor", ["--agent", "all"])
        self.assertEqual(len(list(self.home.glob("**/.gavin-managed.json"))), 2)
        self.assertEqual(len(list(self.root.iterdir())), len(library.profile("subscription")))
        self.cli("--profile", "free", "--sync", "--exclude", "tool-efficiency")
        self.assertEqual(len(list(self.root.iterdir())), len(library.profile("free")) - 1)

    def test_profile_roundtrip(self):
        roots = [self.home / name for name in set(library.PATHS.values())]
        for root in roots:
            (root / "personal").mkdir(parents=True)
            (root / "personal/SKILL.md").write_bytes(b"untouched")
            (root.parent / "config.json").write_bytes(b'{"mine":true}')
        with patch.object(Path, "home", return_value=self.home), redirect_stdout(io.StringIO()):
            for name in ("subscription", "free", "subscription"):
                install.main(argv=["--agent", "all", "--global", "--profile", name, "--sync"])
                install.main("doctor", ["--agent", "all", "--profile", name, "--exact"])
                for root in roots:
                    self.assertEqual({p.name for p in root.iterdir()}, library.profile(name) | {"personal"})
                    self.assertEqual((root / "personal/SKILL.md").read_bytes(), b"untouched")
                    self.assertEqual((root.parent / "config.json").read_bytes(), b'{"mine":true}')

    def test_stale_profile_detected(self):
        self.cli("--profile", "subscription")
        self.cli("--profile", "free")
        with self.assertRaises(SystemExit):
            self.cli("--profile", "free", "--exact", action="doctor")
        self.assertTrue(self.skill.exists())
        self.cli("--profile", "free", "--sync")
        self.cli("--profile", "free", "--exact", action="doctor")
        self.assertFalse(self.skill.exists())

    def test_antigravity_project(self):
        self.cli("--agent", "antigravity", *self.one)
        self.assertTrue((self.skill / "SKILL.md").is_file())
        self.assertFalse((self.home / ".gemini").exists())

    def test_link_propagation(self):
        source = self.home / "checkout"
        package = source / "backend"
        package.mkdir(parents=True)
        entry = package / "SKILL.md"
        entry.write_text("before")
        with patch.object(install, "SKILLS", source):
            self.cli(*self.one, "--mode", "junction" if os.name == "nt" else "link")
            self.assertEqual((self.skill / "SKILL.md").read_text(), "before")
            entry.write_text("after")
            self.assertEqual((self.skill / "SKILL.md").read_text(), "after")
            self.cli(action="doctor")
            self.cli(action="uninstall")
            self.assertEqual(entry.read_text(), "after")

    def test_rollback_across_roots(self):
        self.cli(*self.one)
        old = self.manifest.read_bytes()
        conflict = self.home / ".claude/skills/frontend"
        conflict.mkdir(parents=True)
        with self.assertRaises(SystemExit):
            self.cli("--agent", "all", "--skill", "frontend")
        self.assertEqual(old, self.manifest.read_bytes())
        self.assertFalse((self.root / "frontend").exists())
        self.assertTrue(conflict.exists())

    def test_bad_arguments(self):
        for args in [["--skill", "../x"], ["--agent", "none"], ["--profile", "bad"], ["--sync"]]:
            with self.assertRaises(SystemExit):
                self.cli(*args)
        self.assertFalse(self.root.exists())

    def test_link(self):
        target = self.home / "source"
        target.mkdir()
        try:
            (self.home / "probe").symlink_to(target, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        with patch.object(install, "SKILLS", target):
            src = target / "backend"
            src.mkdir()
            (src / "SKILL.md").touch()
            self.cli(*self.one, "--mode", "link")
            self.cli(action="doctor")
            src.rename(target / "gone")
            with self.assertRaises(SystemExit):
                self.cli(action="doctor")
            self.cli(action="uninstall")
            self.assertFalse(os.path.lexists(self.skill))

    @unittest.skipUnless(os.name == "nt", "Windows only")
    def test_junction(self):
        self.cli(*self.one, "--mode", "junction")
        self.assertEqual(self.skill.resolve(), library.SKILLS / "backend")
        self.cli(action="doctor")
        self.cli(action="uninstall")
        self.assertTrue((library.SKILLS / "backend/SKILL.md").exists())
