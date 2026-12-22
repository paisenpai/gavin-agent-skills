import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import context_cost
import validate


class ResourceChecks(unittest.TestCase):
    def test_relative_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve() / "package"
            root.mkdir()
            entry = root / "SKILL.md"
            (root.parent / "outside.md").touch()
            for target in ["missing.md", "../outside.md", "C:/outside.md", "/absolute.md", r".\file.md"]:
                entry.write_text(f"[guide]({target})")
                with self.assertRaises(ValueError):
                    validate.packages(root)
            entry.write_text("# No guide")
            (root / "orphan.md").touch()
            with self.assertRaisesRegex(ValueError, "Unlinked resource"):
                validate.packages(root)

    def test_discovery_regression(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills = Path(tmp).resolve() / "skills"
            shutil.copytree(ROOT / "skills", skills)
            path = skills / "backend/SKILL.md"
            lines = validate.read(path).splitlines()
            with patch.object(validate, "SKILLS", skills):
                lines[2] = validate.read(skills / "frontend/SKILL.md").splitlines()[2]
                path.write_text("\n".join(lines), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Repeated trigger"):
                    validate.catalog()
                lines[2] = "description: " + "Long " * 198
                path.write_text("\n".join(lines), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "discovery cost"):
                    validate.catalog()

    def test_estimates(self):
        self.assertEqual(validate.tokens("éé"), 1)
        self.assertEqual(len(context_cost.TASKS), 10)
        for name in context_cost.PROFILES:
            report = context_cost.report(name)
            for title in context_cost.TASKS:
                self.assertIn(title + " | ", report)
