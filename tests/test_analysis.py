import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from scienceloop_analysis import Run, brier_decomposition, brier_score, brier_skill, cost_per_correct, declaration_precision, matched_spend_pairs


class AnalysisTests(unittest.TestCase):
    def test_precision_and_cost(self):
        runs = [Run("a", "p", 14, 13, 2, 0), Run("b", "p", 14, 12, 1, 1)]
        self.assertEqual(declaration_precision(runs), 0.75)
        self.assertAlmostEqual(cost_per_correct(runs), 25 / 3)

    def test_brier_contract(self):
        self.assertAlmostEqual(brier_score([0.8, 0.2], [1, 0]), 0.04)
        self.assertAlmostEqual(brier_skill(0.2, 0.25), 0.2)
        parts = brier_decomposition([0.8, 0.2], [1, 0], bins=2)
        self.assertAlmostEqual(parts["score"], parts["reliability"] - parts["resolution"] + parts["uncertainty"])

    def test_matched_spend_requires_same_world(self):
        left = [Run("a", "x", 14, 10, 1, 0), Run("b", "x", 14, 12, 1, 0)]
        right = [Run("a", "y", 14, 10.5, 1, 0), Run("c", "y", 14, 12, 1, 0)]
        self.assertEqual(len(matched_spend_pairs(left, right, tolerance=0.5)), 1)

    def test_nonfinite_rejected(self):
        with self.assertRaises(ValueError):
            Run("a", "p", 14, float("nan"), 0, 0)


if __name__ == "__main__":
    unittest.main()
