from fixtures_home import TARGET
import subprocess
import sys
from fixtures_home import scratch
import unittest
from pathlib import Path

SKILLS = TARGET / "skills"
INIT = SKILLS / "project-init/scripts/initialize.py"
CHECK = SKILLS / "session-resume/scripts/inspect_state.py"
TEMPLATE = SKILLS / "session-handover/templates/HANDOVER.md"


class Continuity(unittest.TestCase):
    def setUp(self):
        temp = scratch("project memory ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.note = self.root / "HANDOVER.md"
        if any((p / ".git").exists() for p in self.root.parents):
            self.git("init", "-q", "-b", "fixture")

    def command(self, *args, success=True):
        result = subprocess.run(args, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(success, result.returncode == 0, result.stderr)
        return result.stdout

    def init(self, *args, **kwargs):
        return self.command(sys.executable, INIT, self.root, *args, **kwargs)

    def git(self, *args):
        return self.command("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                            "-c", "commit.gpgsign=false", *args).strip()

    def test_minimal_and_preview(self):
        self.init("--dry-run")
        self.assertEqual([p for p in self.root.iterdir() if p.name != ".git"], [])
        self.init()
        self.assertEqual({p.name for p in self.root.iterdir() if p.name != ".git"},
                         {"AGENTS.md", "README.md", "HANDOVER.md"})
        self.assertIn("unverified", self.note.read_text())

    def test_preservation_and_expansion(self):
        instructions = self.root / "AGENTS.md"
        instructions.write_bytes(b"Use the existing suite.\n")
        self.init("--mode", "standard")
        self.assertEqual(len(list(self.root.rglob("*.md"))), 7)
        self.note.write_bytes(b"Existing progress")
        self.init("--mode", "comprehensive")
        self.assertEqual(len(list(self.root.rglob("*.md"))), 11)
        self.assertEqual(self.note.read_bytes(), b"Existing progress")
        self.assertEqual(instructions.read_bytes(), b"Use the existing suite.\n")

    def test_alternate_note(self):
        docs = self.root / "docs"
        docs.mkdir()
        (docs / "HANDOVER.md").write_text("Milestone")
        self.init()
        self.assertFalse(self.note.exists())
        self.assertIn("docs/HANDOVER.md", (self.root / "AGENTS.md").read_text())

    def test_scoped_preferences(self):
        self.init("--preferences", "skill-routing")
        instructions = self.root / "AGENTS.md"
        self.assertIn("concise progress", instructions.read_text())
        self.assertIn("without tools or skills", instructions.read_text())
        self.assertIn("cloud-engineering", instructions.read_text())
        instructions.write_bytes(b"existing instructions")
        self.init("--preferences", "skill-routing")
        self.assertEqual(instructions.read_bytes(), b"existing instructions")

    def test_library_guard(self):
        (self.root / "docs").mkdir()
        (self.root / "docs/MASTER_PROMPT.md").touch()
        skill = self.root / "skills/project-init"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").touch()
        self.init(success=False)
        self.assertFalse(self.note.exists())

    def test_recovery(self):
        if (self.root / ".git").exists():
            self.git("symbolic-ref", "HEAD", "refs/heads/topic")
        else:
            self.git("init", "-b", "topic")
        self.git("commit", "--allow-empty", "-m", "start")
        rev = self.git("rev-parse", "HEAD")
        secret = "private-fixture-value"

        def check():
            output = self.command(sys.executable, CHECK, self.root)
            self.assertNotIn(secret, output)
            return output

        self.assertIn("Missing handover", check())
        note = TEMPLATE.read_text(encoding="utf-8").replace("Branch: unknown", "Branch: topic")
        note = note.replace("commit: unknown", "commit: " + rev)
        self.note.write_text(note, encoding="utf-8")
        self.assertIn("Commit matches HEAD", check())
        self.git("add", "HANDOVER.md")
        self.git("commit", "-m", "checkpoint")
        self.assertIn("HEAD advanced", check())
        self.git("branch", "-m", "changed")
        (self.root / ".env").write_text(secret)
        self.note.write_text(note.replace(rev, "a" * 40) + secret, encoding="utf-8")
        result = check()
        for signal in ["Branch changed", "Commit unavailable", "Uncommitted changes"]:
            self.assertIn(signal, result)
        self.assertEqual((self.root / ".env").read_text(), secret)
        self.note.write_text("Branch: topic\nImplementation commit: " + "1" * 40)
        self.assertIn("Commit unavailable", check())
        self.assertIn("Branch changed", check())

    def test_nested_boundaries(self):
        self.git("init", "-q")
        child = self.root / "package café"
        child.mkdir()
        self.command(sys.executable, INIT, child, success=False)
        self.command(sys.executable, INIT, child, "--package-root", success=False)
        (child / "package.json").write_text("{}")
        self.command(sys.executable, INIT, child, success=False)
        self.command(sys.executable, INIT, child, "--package-root")
        self.assertTrue((child / "HANDOVER.md").is_file())
        repo = self.root / "independent"
        self.git("init", "-q", str(repo))
        self.command(sys.executable, INIT, repo)
        self.assertTrue((repo / "AGENTS.md").is_file())
        self.assertFalse(self.note.exists())
