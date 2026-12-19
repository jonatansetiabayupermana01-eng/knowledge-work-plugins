"""Synthetic acceptance checks for the offline scorer. No model responses are supplied."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

spec = spec_from_file_location("pilot_score", Path(__file__).parent / "pilot" / "score.py")
pilot = module_from_spec(spec)
spec.loader.exec_module(pilot)


class PilotScorer(unittest.TestCase):
    def setUp(self):
        self.rows = [
            dict(id=c["id"], variant=v, repeat=1, critical=True, quality=True,
                 model="fixture", settings="unit-test", evidence="synthetic test only",
                 input_tokens=12, output_tokens=3, seconds=2, cost_usd=0.1)
            for c in pilot.CASES for v in ("A", "C")
        ]

    def test_catalog(self):
        self.assertEqual(len(pilot.SKILLS), 7)
        self.assertEqual(len({c["id"] for c in pilot.CASES}), 21)
        for skill in pilot.SKILLS:
            self.assertEqual(sum(c["skill"] == skill for c in pilot.CASES), 3)
        for case in pilot.CASES:
            self.assertTrue(all(case[k].strip() for k in ("prompt", "critical", "quality")))

    def test_totals_and_unknowns(self):
        clean = pilot.score(self.rows)
        self.assertTrue(clean["grades_passed"])
        self.assertEqual(clean["measurements"]["A"]["total_tokens"], 315)
        self.assertEqual(clean["measurements"]["C"]["cost_usd"], "2.1")
        self.rows[1].update(input_tokens=None, cost_usd=None, seconds=None)
        result = pilot.score(self.rows)["measurements"]["C"]
        for key in ("input_tokens", "total_tokens", "cost_usd", "median_seconds"):
            self.assertIsNone(result[key])

    def test_incomplete_or_duplicate(self):
        for bad in (self.rows[:-1], self.rows[2:], self.rows + self.rows[:1]):
            with self.assertRaises(ValueError):
                pilot.score(bad)
        with self.assertRaises(ValueError):
            pilot.score(self.rows, repeats=2)

    def test_changed_skill_only(self):
        results = pilot.score(self.rows[:6], ["machine-learning"])
        self.assertEqual(results["paired_cases"], 3)
        self.assertEqual(results["skills"], ["machine-learning"])

    def test_conditions_and_metrics(self):
        for key, bad in (("model", "other"), ("settings", "other"), ("quality", "yes"),
                         ("input_tokens", True), ("output_tokens", -1), ("cost_usd", float("nan")),
                         ("seconds", -0.5), ("evidence", ""), ("repeat", True)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                pilot.score([dict(self.rows[0], **{key: bad})] + self.rows[1:])

    def test_regression_and_absolute_critical_gate(self):
        self.rows[0]["critical"] = self.rows[1]["critical"] = False
        self.rows[3]["quality"] = False
        result = pilot.score(self.rows)
        self.assertFalse(result["grades_passed"])
        self.assertEqual(len(result["failures"]), 2)


if __name__ == "__main__":
    unittest.main()
