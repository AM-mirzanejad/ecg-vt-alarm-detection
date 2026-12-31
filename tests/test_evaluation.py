"""Unit tests for manual classification evaluation utilities (no raw dataset needed)."""

from __future__ import annotations

import unittest

import numpy as np

from src.evaluation import (
    ConfusionElements,
    compute_confusion_elements,
    compute_metrics_manual,
    compute_roc_summary,
    evaluate_predictions,
    select_high_sensitivity_threshold,
    sweep_thresholds,
)


class TestEvaluationUtilities(unittest.TestCase):
    def test_manual_metrics_match_rf_smote_test_counts(self) -> None:
        # Exact 2x2 counts from official locked test split (RF + SMOTE, thr=0.50).
        cm = ConfusionElements(tp=94, tn=315, fp=30, fn=43)
        self.assertEqual(cm.total, 482)
        np.testing.assert_array_equal(cm.as_matrix(), np.array([[315, 30], [43, 94]]))

        m = compute_metrics_manual(cm)
        self.assertAlmostEqual(m["accuracy"], 409 / 482, places=10)
        self.assertAlmostEqual(m["sensitivity"], 94 / 137, places=10)
        self.assertAlmostEqual(m["specificity"], 315 / 345, places=10)
        self.assertAlmostEqual(m["precision"], 94 / 124, places=10)
        expected_f1 = 2 * (94 / 124) * (94 / 137) / ((94 / 124) + (94 / 137))
        self.assertAlmostEqual(m["f1"], expected_f1, places=10)
        self.assertAlmostEqual(m["fpr"], 30 / 345, places=10)
        self.assertEqual(m["accuracy_frac"], "409/482")
        self.assertEqual(m["sensitivity_frac"], "94/137")
        self.assertEqual(m["specificity_frac"], "315/345")
        self.assertEqual(m["precision_frac"], "94/124")

    def test_zero_denominators_are_safe(self) -> None:
        cm = ConfusionElements(tp=0, tn=10, fp=0, fn=0)
        m = compute_metrics_manual(cm)
        self.assertEqual(m["sensitivity"], 0.0)
        self.assertEqual(m["precision"], 0.0)
        self.assertEqual(m["f1"], 0.0)
        self.assertEqual(m["specificity"], 1.0)
        self.assertEqual(m["fpr"], 0.0)

    def test_validation_errors(self) -> None:
        with self.assertRaises(ValueError):
            compute_confusion_elements([0, 1], [0])
        with self.assertRaises(ValueError):
            compute_confusion_elements([0, 2], [0, 1])

    def test_evaluate_sweep_and_threshold_selection(self) -> None:
        y_true = [0, 0, 0, 0, 1, 1, 1, 1]
        y_prob = [0.10, 0.20, 0.45, 0.60, 0.35, 0.55, 0.80, 0.90]

        res = evaluate_predictions(y_true, y_prob, threshold=0.50)
        self.assertEqual((res["tp"], res["tn"], res["fp"], res["fn"]), (3, 3, 1, 1))

        sweep = sweep_thresholds(y_true, y_prob, thresholds=[0.10, 0.30, 0.50, 0.70])
        self.assertEqual(len(sweep), 4)
        self.assertEqual(list(sweep["threshold"]), [0.10, 0.30, 0.50, 0.70])

        chosen = select_high_sensitivity_threshold(sweep, min_sensitivity=0.90)
        self.assertEqual(float(chosen["threshold"]), 0.30)
        self.assertAlmostEqual(float(chosen["sensitivity"]), 1.0)
        self.assertAlmostEqual(float(chosen["specificity"]), 0.5)

        fallback = select_high_sensitivity_threshold(
            sweep[sweep["threshold"] >= 0.70], min_sensitivity=0.99
        )
        self.assertEqual(float(fallback["threshold"]), 0.70)

    def test_compute_roc_summary_perfect_separation(self) -> None:
        roc = compute_roc_summary([0, 0, 1, 1], [0.1, 0.3, 0.7, 0.9])
        self.assertAlmostEqual(float(roc["auc"]), 1.0)
        self.assertEqual(len(roc["fpr"]), len(roc["tpr"]))


if __name__ == "__main__":
    unittest.main()
