"""Manual classification evaluation, threshold sweeping, and ROC/AUC utilities.

All core metrics are computed explicitly from (TP, TN, FP, FN) rather than
delegating solely to black-box helpers, matching the clinical audit formulas:
- Accuracy    = (TP + TN) / (TP + TN + FP + FN)
- Sensitivity = TP / (TP + FN)   [Recall / TPR]
- Specificity = TN / (TN + FP)   [TNR]
- Precision   = TP / (TP + FP)   [PPV]
- F1-score    = 2 * (Precision * Recall) / (Precision + Recall)
- FPR         = 1 - Specificity = FP / (FP + TN)
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable

import numpy as np
import pandas as pd
from sklearn.metrics import auc, roc_curve


@dataclass(frozen=True)
class ConfusionElements:
    """Counts of a binary 2x2 confusion matrix (1 = True VT alarm, 0 = False VT alarm)."""

    tp: int
    tn: int
    fp: int
    fn: int

    @property
    def total(self) -> int:
        return self.tp + self.tn + self.fp + self.fn

    def as_matrix(self) -> np.ndarray:
        """Return 2x2 array ordered as [[TN, FP], [FN, TP]]."""
        return np.array([[self.tn, self.fp], [self.fn, self.tp]], dtype=int)


def compute_confusion_elements(
    y_true: Iterable[int], y_pred: Iterable[int]
) -> ConfusionElements:
    """Compute TP, TN, FP, FN explicitly from binary ground truth and predictions."""
    yt = np.asarray(y_true, dtype=int)
    yp = np.asarray(y_pred, dtype=int)
    if yt.shape != yp.shape:
        raise ValueError(f"Shape mismatch: y_true={yt.shape}, y_pred={yp.shape}")
    if not np.isin(yt, [0, 1]).all() or not np.isin(yp, [0, 1]).all():
        raise ValueError("y_true and y_pred must contain only binary values {0, 1}.")

    tp = int(np.sum((yt == 1) & (yp == 1)))
    tn = int(np.sum((yt == 0) & (yp == 0)))
    fp = int(np.sum((yt == 0) & (yp == 1)))
    fn = int(np.sum((yt == 1) & (yp == 0)))
    return ConfusionElements(tp=tp, tn=tn, fp=fp, fn=fn)


def _safe_div(num: float, den: float) -> float:
    return float(num / den) if den != 0 else 0.0


def compute_metrics_manual(cm: ConfusionElements) -> dict[str, float | int | str]:
    """Compute exact clinical classification metrics and readable fractions."""
    accuracy = _safe_div(cm.tp + cm.tn, cm.total)
    sensitivity = _safe_div(cm.tp, cm.tp + cm.fn)
    specificity = _safe_div(cm.tn, cm.tn + cm.fp)
    precision = _safe_div(cm.tp, cm.tp + cm.fp)
    f1 = _safe_div(2.0 * precision * sensitivity, precision + sensitivity)
    fpr = 1.0 - specificity

    return {
        **asdict(cm),
        "total": cm.total,
        "accuracy": accuracy,
        "sensitivity": sensitivity,
        "specificity": specificity,
        "precision": precision,
        "f1": f1,
        "fpr": fpr,
        "accuracy_frac": f"{cm.tp + cm.tn}/{cm.total}",
        "sensitivity_frac": f"{cm.tp}/{cm.tp + cm.fn}",
        "specificity_frac": f"{cm.tn}/{cm.tn + cm.fp}",
        "precision_frac": f"{cm.tp}/{cm.tp + cm.fp}",
    }


def evaluate_predictions(
    y_true: Iterable[int],
    y_prob: Iterable[float],
    threshold: float = 0.5,
) -> dict[str, float | int | str]:
    """Evaluate predicted probabilities at a single decision threshold."""
    probs = np.asarray(y_prob, dtype=float)
    y_pred = (probs >= threshold).astype(int)
    cm = compute_confusion_elements(y_true, y_pred)
    metrics = compute_metrics_manual(cm)
    metrics["threshold"] = float(threshold)
    return metrics


def sweep_thresholds(
    y_true: Iterable[int],
    y_prob: Iterable[float],
    thresholds: Iterable[float] | None = None,
) -> pd.DataFrame:
    """Evaluate metrics across a grid of thresholds (default: 0.05 to 0.95 step 0.05)."""
    if thresholds is None:
        thresholds = np.round(np.linspace(0.05, 0.95, 19), 2)

    rows = [evaluate_predictions(y_true, y_prob, float(t)) for t in thresholds]
    df = pd.DataFrame(rows)
    col_order = [
        "threshold",
        "tp",
        "tn",
        "fp",
        "fn",
        "accuracy",
        "sensitivity",
        "specificity",
        "precision",
        "f1",
        "fpr",
        "accuracy_frac",
        "sensitivity_frac",
        "specificity_frac",
        "precision_frac",
    ]
    return df[[c for c in col_order if c in df.columns]]


def select_high_sensitivity_threshold(
    sweep_df: pd.DataFrame,
    min_sensitivity: float = 0.95,
) -> pd.Series:
    """Select the operating point meeting `min_sensitivity` with best specificity/F1.

    If no threshold reaches `min_sensitivity`, falls back to the row with the
    highest sensitivity (breaking ties by specificity, then F1).
    """
    candidates = sweep_df[sweep_df["sensitivity"] >= min_sensitivity]
    if candidates.empty:
        return sweep_df.sort_values(
            by=["sensitivity", "specificity", "f1"], ascending=False
        ).iloc[0]
    return candidates.sort_values(
        by=["specificity", "f1", "threshold"], ascending=False
    ).iloc[0]


def compute_roc_summary(
    y_true: Iterable[int], y_prob: Iterable[float]
) -> dict[str, np.ndarray | float]:
    """Compute ROC curve arrays and scalar AUC."""
    yt = np.asarray(y_true, dtype=int)
    yp = np.asarray(y_prob, dtype=float)
    fpr, tpr, thresholds = roc_curve(yt, yp)
    roc_auc = float(auc(fpr, tpr))
    return {
        "fpr": fpr,
        "tpr": tpr,
        "thresholds": thresholds,
        "auc": roc_auc,
    }
