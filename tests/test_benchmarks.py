import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
import evaluate


class Benchmarks(unittest.TestCase):
    def test_positive_reads_and_abstention_are_separate(self):
        sheet = evaluate.create("m", "s", "routing")
        rows = {row["task"]: row for row in sheet["runs"]}
        rows["multi"].update(observed=True, trace=["backend", "frontend"])
        rows["frontend-1"].update(observed=True, trace=[])
        rows["frontend-2"].update(observed=True, primary="frontend")
        rows["frontend-3"].update(observed=True, trace=[])
        report = evaluate.summarize(sheet)["comprehensive"]
        self.assertEqual(report["activation"], dict(mean=0.5, n=4))
        self.assertEqual(report["lead_first"], dict(mean=1/3, n=3))
        self.assertEqual(report["lead_read"], dict(mean=0.5, n=2))
        self.assertEqual(report["abstained"], dict(mean=1, n=1))

    def test_legacy_sheet(self):
        sheet = evaluate.create("m", "s", profiles=evaluate.LEGACY)
        del sheet["plan"]
        self.assertEqual(len(sheet["runs"]), 75)
        for row in sheet["runs"]:
            for key in ("verified", "trace", "conflicting", "excess_context"):
                del row[key]
        sheet["runs"][0].update(observed=True, completed=1, correct=0)
        report = evaluate.summarize(sheet)
        self.assertNotIn("gavin", report)
        self.assertEqual(report["none"]["correct"], dict(mean=0, n=1))

    def test_smoke_pairs(self):
        sheet = evaluate.create("m", "s", "smoke")
        self.assertEqual(len(sheet["runs"]), 9)
        for row in sheet["runs"]:
            if row["task"] == "function":
                row.update(observed=True, completed=1, correct=int(row["profile"] != "none"))
        restored = json.loads(json.dumps(sheet))
        restored["runs"][-1].update(observed=True, completed=1, correct=0, verified=1)
        report = evaluate.summarize(restored)
        self.assertEqual(report["gavin"]["observations"], 2)
        self.assertEqual(report["paired_vs_none"]["gavin"]["correct"], dict(mean=1, n=1))
        self.assertNotIn("verified", report["paired_vs_none"]["gavin"])

    def test_custom_plan(self):
        sheet = evaluate.create("m", "s", profiles=["none", "gavin"], tasks=["ui", "cloud"], limit=2)
        self.assertEqual([(r["profile"], r["task"]) for r in sheet["runs"]],
                         [("none", "ui"), ("gavin", "ui")])
        evaluate.summarize(sheet)
        sheet["runs"].pop()
        with self.assertRaises(ValueError):
            evaluate.summarize(sheet)
        for options in [dict(limit=0), dict(tasks=["ui", "ui"]), dict(profiles=["other"]),
                        dict(tasks=["missing"]), dict(profiles=[])]:
            with self.assertRaises(ValueError):
                evaluate.create("m", "s", **options)

    def test_routing(self):
        sheet = evaluate.create("m", "s", "routing")
        self.assertEqual(len(sheet["runs"]), 4 * len(evaluate.installed("comprehensive")) + 2)
        rows = {r["task"]: r for r in sheet["runs"]}
        rows["multi"].update(observed=True, trace=["frontend", "frontend", "database"])
        rows["frontend-3"].update(observed=True, trace=[])
        report = evaluate.summarize(sheet)["comprehensive"]
        self.assertEqual(report["activation"]["mean"], 1)
        for key in ("duplicate", "missed", "unnecessary"):
            self.assertEqual(report[key], dict(mean=0.5, n=2))
        self.assertNotIn("conflicting", report)
        for invalid in [dict(trace=["unknown"]), dict(trace=[], primary="backend"),
                        dict(trace=[], excess_context=2)]:
            rows["multi"].update(**invalid)
            with self.assertRaises(ValueError):
                evaluate.summarize(sheet)
            rows["multi"].update(primary=None, excess_context=None)
