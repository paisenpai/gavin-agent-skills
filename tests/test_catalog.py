import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "benchmarks")]
import evaluate
import library
import maintenance
import validate


class Catalog(unittest.TestCase):
    def test_all(self):
        validate.audit()
        self.assertEqual(validate.catalog(), validate.read(ROOT / "docs/SKILL_CATALOG.md"))

    def test_frontmatter(self):
        text = validate.read(ROOT / "skills/frontend/SKILL.md")
        for malformed in [text.replace("frontend", "foo"), text.replace("description:", "invalid:"),
                          text.replace("description: ", "description: name: ")]:
            with self.assertRaises(ValueError):
                validate.metadata(malformed, "frontend")

    def test_custom_profiles(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(library, "ROOT", Path(tmp)):
            root = Path(tmp) / "profiles"
            root.mkdir()
            (root / "a.json").write_text(json.dumps(dict(extends="b", skills=["backend"],
                                                         exclude=["frontend"])))
            b = root / "b.json"
            b.write_text(json.dumps(dict(skills=["frontend"])))
            self.assertEqual(library.profile("a"), {"backend"})
            b.write_text(json.dumps(dict(extends="a", skills=[])))
            with self.assertRaises(ValueError):
                library.profile("a")

    def test_benchmarks(self):
        sheet = evaluate.create("fixture", "offline")
        self.assertEqual(len(sheet["runs"]), 75)
        result = evaluate.summarize(sheet)
        self.assertEqual(result["none"]["observations"], 0)
        row = sheet["runs"][15]
        row.update(observed=True, primary="systematic-debugging", correct=1, completed=1)
        self.assertEqual(evaluate.summarize(sheet)["minimal"]["activation"]["mean"], 1)
        row["correct"] = 2
        with self.assertRaises(ValueError):
            evaluate.summarize(sheet)

    def test_review(self):
        repo = "demo/example"
        old = dict(repository=repo, sha="a"*40, license="MIT", pushed_at="old")
        new = dict(full_name=repo, license=None, pushed_at="new", archived=False, default_branch="main")
        diff = dict(ahead_by=2, files=[dict(filename="demo/SKILL.md", status="added")])
        with patch.object(maintenance, "api", side_effect=[new, diff]):
            result = maintenance.review(old)
        self.assertTrue(result["review_license"])
        self.assertEqual(result["skills"], [("added", "demo/SKILL.md")])
