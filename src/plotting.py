"""Presentation-ready plotting utilities for classification audit and comparison."""

from __future__ import annotations

from pathlib import Path
from typing import Mapping

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .evaluation import ConfusionElements


def _ensure_parent(path: str | Path) -> Path:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


def plot_confusion_matrices(
    cms: Mapping[str, ConfusionElements],
    save_path: str | Path,
    class_names: tuple[str, str] = ("False VT (0)", "True VT (1)"),
) -> Path:
    """Plot side-by-side 2x2 confusion matrices with exact counts and row rates."""
    out = _ensure_parent(save_path)
    n = len(cms)
    fig, axes = plt.subplots(1, n, figsize=(5.2 * n, 4.4), squeeze=False)

    for ax, (name, cm) in zip(axes[0], cms.items()):
        mat = cm.as_matrix()
        row_sums = mat.sum(axis=1, keepdims=True)
        rates = np.divide(mat, row_sums, out=np.zeros_like(mat, dtype=float), where=row_sums != 0)

        im = ax.imshow(rates, cmap="Blues", vmin=0.0, vmax=1.0)
        labels = [["TN", "FP"], ["FN", "TP"]]
        for i in range(2):
            for j in range(2):
                color = "white" if rates[i, j] > 0.55 else "#111827"
                ax.text(
                    j,
                    i,
                    f"{labels[i][j]}\n{mat[i, j]}\n({rates[i, j]*100:.1f}%)",
                    ha="center",
                    va="center",
                    fontsize=11,
                    fontweight="bold",
                    color=color,
                )

        ax.set_xticks([0, 1], labels=class_names)
        ax.set_yticks([0, 1], labels=class_names)
        ax.set_xlabel("Predicted Label")
        ax.set_ylabel("True Label")
        ax.set_title(name, fontsize=12, fontweight="bold")
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    fig.tight_layout()
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return out


def plot_roc_comparison(
    roc_data: Mapping[str, dict[str, np.ndarray | float]],
    save_path: str | Path,
    operating_points: Mapping[str, tuple[float, float, float]] | None = None,
) -> Path:
    """Plot ROC curves for multiple models with optional (fpr, tpr, threshold) markers."""
    out = _ensure_parent(save_path)
    fig, ax = plt.subplots(figsize=(6.8, 5.4))

    ax.plot([0, 1], [0, 1], linestyle="--", color="#6b7280", linewidth=1.2, label="Random (AUC = 0.500)")

    for name, data in roc_data.items():
        line = ax.plot(
            data["fpr"],
            data["tpr"],
            linewidth=2.2,
            label=f"{name} (AUC = {float(data['auc']):.3f})",
        )[0]
        if operating_points and name in operating_points:
            op_fpr, op_tpr, op_thr = operating_points[name]
            ax.scatter(
                [op_fpr],
                [op_tpr],
                s=75,
                zorder=5,
                color=line.get_color(),
                edgecolor="white",
                linewidth=1.2,
                label=f"{name} op. point (thr={op_thr:.2f})",
            )

    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(-0.01, 1.02)
    ax.set_xlabel("False Positive Rate (1 - Specificity)")
    ax.set_ylabel("True Positive Rate (Sensitivity)")
    ax.set_title("ROC Curve Comparison")
    ax.grid(alpha=0.25)
    ax.legend(loc="lower right", fontsize=9)

    fig.tight_layout()
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return out


def plot_threshold_tradeoffs(
    sweep_df: pd.DataFrame,
    model_name: str,
    save_path: str | Path,
    selected_threshold: float | None = None,
) -> Path:
    """Plot Sensitivity, Specificity, Precision, and F1 across decision thresholds."""
    out = _ensure_parent(save_path)
    fig, ax = plt.subplots(figsize=(7.4, 4.8))

    for col, label in [
        ("sensitivity", "Sensitivity (Recall)"),
        ("specificity", "Specificity"),
        ("precision", "Precision (PPV)"),
        ("f1", "F1-Score"),
    ]:
        ax.plot(sweep_df["threshold"], sweep_df[col], marker="o", markersize=4, linewidth=2.0, label=label)

    if selected_threshold is not None:
        ax.axvline(
            selected_threshold,
            color="#dc2626",
            linestyle="--",
            linewidth=1.4,
            label=f"Selected thr = {selected_threshold:.2f}",
        )

    ax.set_xlabel("Decision Threshold")
    ax.set_ylabel("Metric Value")
    ax.set_ylim(0.0, 1.03)
    ax.set_title(f"Threshold Trade-offs — {model_name}")
    ax.grid(alpha=0.25)
    ax.legend(loc="best", fontsize=9)

    fig.tight_layout()
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return out


def plot_smote_comparison(
    comparison_df: pd.DataFrame,
    save_path: str | Path,
    metrics: tuple[str, ...] = ("sensitivity", "specificity", "precision", "f1", "accuracy"),
) -> Path:
    """Grouped bar chart comparing model metrics before vs. after SMOTE."""
    out = _ensure_parent(save_path)
    fig, ax = plt.subplots(figsize=(8.0, 4.8))

    x = np.arange(len(metrics))
    labels = list(comparison_df.index)
    width = 0.8 / max(len(labels), 1)

    for idx, label in enumerate(labels):
        values = [float(comparison_df.loc[label, m]) for m in metrics]
        offset = (idx - (len(labels) - 1) / 2.0) * width
        bars = ax.bar(x + offset, values, width=width, label=label)
        for bar, val in zip(bars, values):
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                val + 0.015,
                f"{val:.2f}",
                ha="center",
                va="bottom",
                fontsize=7.5,
            )

    ax.set_xticks(x, labels=[m.capitalize() for m in metrics])
    ax.set_ylim(0.0, 1.12)
    ax.set_ylabel("Score")
    ax.set_title("Before vs. After SMOTE Comparison")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=min(len(labels), 4), fontsize=8.5)

    fig.tight_layout()
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return out
