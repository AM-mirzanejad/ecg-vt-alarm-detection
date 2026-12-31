"""Step 6: Final fair evaluation on the locked official VTaC v1.1 `test` split.

Strict zero-leakage protocol:
- Official `test` (482 events, 226 patients) is evaluated ONCE here.
- Imputer, scaler, and SMOTE are fit strictly on `train` (4,060 events).
- All high-sensitivity thresholds (`Sens >= 0.90`) are chosen strictly on `val` (495 events).
- CCP pruning parameter (`ccp_alpha`) for the Entropy Decision Tree is chosen strictly
  on `val` (495 events), never on `test`.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from imblearn.over_sampling import SMOTE
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.evaluation import (
    ConfusionElements,
    compute_roc_summary,
    evaluate_predictions,
    select_high_sensitivity_threshold,
    sweep_thresholds,
)
from src.plotting import plot_confusion_matrices, plot_roc_comparison

DATA_PATH = ROOT / "data" / "processed" / "vtac_features.csv"
OUT_DIR = ROOT / "outputs" / "final_test"
RANDOM_STATE = 42
META_COLS = {"record", "event", "label", "split"}


def select_best_ccp_alpha(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_val: np.ndarray,
    y_val: np.ndarray,
    max_candidates: int = 32,
) -> tuple[DecisionTreeClassifier, dict[str, float | int]]:
    """Tune `ccp_alpha` strictly on `val` using Entropy DT (min_samples_leaf=1)."""
    base = DecisionTreeClassifier(
        criterion="entropy",
        min_samples_leaf=1,
        random_state=RANDOM_STATE,
    )
    path = base.cost_complexity_pruning_path(X_train, y_train)
    alphas = np.unique(path.ccp_alphas)
    alphas = alphas[alphas >= 0.0]

    if len(alphas) > max_candidates:
        idx = np.linspace(0, len(alphas) - 1, max_candidates, dtype=int)
        alphas = np.unique(alphas[idx])

    best_score = (-1.0, -1.0, -1.0)
    best_tree: DecisionTreeClassifier | None = None
    best_info: dict[str, float | int] = {}

    for alpha in alphas:
        clf = DecisionTreeClassifier(
            criterion="entropy",
            min_samples_leaf=1,
            ccp_alpha=float(alpha),
            random_state=RANDOM_STATE,
        )
        clf.fit(X_train, y_train)
        prob_val = clf.predict_proba(X_val)[:, 1]
        m_val = evaluate_predictions(y_val, prob_val, threshold=0.50)
        roc_val = compute_roc_summary(y_val, prob_val)

        # Primary criterion: val F1 (tie-break by val AUC, then larger alpha = simpler tree)
        score = (float(m_val["f1"]), float(roc_val["auc"]), float(alpha))
        if score > best_score:
            best_score = score
            best_tree = clf
            best_info = {
                "best_alpha": float(alpha),
                "n_alphas_tested": int(len(alphas)),
                "val_accuracy": float(m_val["accuracy"]),
                "val_sensitivity": float(m_val["sensitivity"]),
                "val_specificity": float(m_val["specificity"]),
                "val_precision": float(m_val["precision"]),
                "val_f1": float(m_val["f1"]),
                "val_auc": float(roc_val["auc"]),
                "tree_depth": int(clf.get_depth()),
                "n_leaves": int(clf.get_n_leaves()),
            }

    assert best_tree is not None
    return best_tree, best_info


def plot_model_comparison_bars(summary_default: pd.DataFrame, save_path: Path) -> None:
    """Create grouped bar chart comparing key metrics across all 5 models on test."""
    metrics = ["auc", "accuracy", "sensitivity", "specificity", "f1"]
    labels = ["AUC", "Accuracy", "Sensitivity", "Specificity", "F1"]
    models = summary_default["model"].tolist()

    x = np.arange(len(models))
    width = 0.16
    fig, ax = plt.subplots(figsize=(11, 5.5))

    colors = ["#1f77b4", "#2ca02c", "#d62728", "#9467bd", "#ff7f0e"]
    for i, (m, lbl, col) in enumerate(zip(metrics, labels, colors)):
        vals = summary_default[m].to_numpy(dtype=float)
        bars = ax.bar(x + (i - 2) * width, vals, width, label=lbl, color=col, alpha=0.9)
        for b in bars:
            h = b.get_height()
            ax.text(
                b.get_x() + b.get_width() / 2,
                h + 0.012,
                f"{h:.2f}",
                ha="center",
                va="bottom",
                fontsize=7.5,
                rotation=0,
            )

    ax.set_ylim(0, 1.08)
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=10)
    ax.set_ylabel("Score on Official Test Set (n=482)")
    ax.set_title("Final Fair Comparison on Locked VTaC v1.1 Test Set (threshold=0.50)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.10), frameon=False)
    fig.tight_layout()
    fig.savefig(save_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    feature_cols = [c for c in df.columns if c not in META_COLS]

    train_df = df[df["split"] == "train"].reset_index(drop=True)
    val_df = df[df["split"] == "val"].reset_index(drop=True)
    test_df = df[df["split"] == "test"].reset_index(drop=True)

    # Verify zero patient leakage
    p_tr = set(train_df["record"])
    p_va = set(val_df["record"])
    p_te = set(test_df["record"])
    assert len(p_tr & p_va) == 0 and len(p_tr & p_te) == 0 and len(p_va & p_te) == 0

    X_train_raw = train_df[feature_cols].to_numpy(dtype=float)
    y_train = train_df["label"].to_numpy(dtype=int)
    X_val_raw = val_df[feature_cols].to_numpy(dtype=float)
    y_val = val_df["label"].to_numpy(dtype=int)
    X_test_raw = test_df[feature_cols].to_numpy(dtype=float)
    y_test = test_df["label"].to_numpy(dtype=int)

    print(f"Train: {len(train_df)} events, {len(p_tr)} patients (True={int(y_train.sum())}, False={int((y_train==0).sum())})")
    print(f"Val  : {len(val_df)} events, {len(p_va)} patients (True={int(y_val.sum())}, False={int((y_val==0).sum())})")
    print(f"Test : {len(test_df)} events, {len(p_te)} patients (True={int(y_test.sum())}, False={int((y_test==0).sum())}) [UNLOCKED ONCE]")

    # Fit imputer, scaler, SMOTE strictly on train
    imputer = SimpleImputer(strategy="median")
    X_train_imp = imputer.fit_transform(X_train_raw)
    X_val_imp = imputer.transform(X_val_raw)
    X_test_imp = imputer.transform(X_test_raw)

    scaler = StandardScaler()
    X_train_sc = scaler.fit_transform(X_train_imp)
    X_val_sc = scaler.transform(X_val_imp)
    X_test_sc = scaler.transform(X_test_imp)

    smote = SMOTE(random_state=RANDOM_STATE)
    X_train_sc_sm, y_train_sc_sm = smote.fit_resample(X_train_sc, y_train)
    X_train_imp_sm, y_train_imp_sm = smote.fit_resample(X_train_imp, y_train)

    # Tune CCP Entropy Decision Tree strictly on val
    ccp_tree, ccp_info = select_best_ccp_alpha(X_train_imp, y_train, X_val_imp, y_val, max_candidates=32)
    pd.DataFrame([ccp_info]).to_csv(OUT_DIR / "ccp_selected_info.csv", index=False)
    print(
        f"Selected Entropy DT (CCP) on val: alpha={ccp_info['best_alpha']:.6f}, "
        f"depth={ccp_info['tree_depth']}, leaves={ccp_info['n_leaves']}, "
        f"val_F1={ccp_info['val_f1']:.4f}, val_AUC={ccp_info['val_auc']:.4f}"
    )

    # Fit remaining 4 models on train
    models = {
        "LR": (
            LogisticRegression(max_iter=2000, random_state=RANDOM_STATE),
            X_train_sc, y_train, X_val_sc, X_test_sc,
        ),
        "RF": (
            RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
            X_train_imp, y_train, X_val_imp, X_test_imp,
        ),
        "LR + SMOTE": (
            LogisticRegression(max_iter=2000, random_state=RANDOM_STATE),
            X_train_sc_sm, y_train_sc_sm, X_val_sc, X_test_sc,
        ),
        "RF + SMOTE": (
            RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
            X_train_imp_sm, y_train_imp_sm, X_val_imp, X_test_imp,
        ),
        "Entropy DT (CCP)": (
            ccp_tree,
            None, None, X_val_imp, X_test_imp,
        ),
    }

    summary_rows: list[dict[str, object]] = []
    roc_data: dict[str, dict[str, np.ndarray | float]] = {}
    cms_default: dict[str, ConfusionElements] = {}
    cms_high_sens: dict[str, ConfusionElements] = {}
    op_points: dict[str, tuple[float, float, float]] = {}
    pred_table = test_df[["record", "event", "label"]].copy()

    for name, (clf, X_tr, y_tr, X_va, X_te) in models.items():
        if X_tr is not None and y_tr is not None:
            clf.fit(X_tr, y_tr)

        # Select high-sensitivity threshold STRICTLY on val
        val_prob = clf.predict_proba(X_va)[:, 1]
        val_sweep = sweep_thresholds(y_val, val_prob)
        op90 = select_high_sensitivity_threshold(val_sweep, min_sensitivity=0.90)
        thr90 = float(op90["threshold"])

        # Evaluate ONCE on official test
        test_prob = clf.predict_proba(X_te)[:, 1]
        safe_name = name.replace(" + ", "_").replace(" ", "_").replace("(", "").replace(")", "")
        pred_table[f"prob_{safe_name}"] = test_prob

        roc = compute_roc_summary(y_test, test_prob)
        roc_data[name] = roc

        # Default threshold 0.50
        m_def = evaluate_predictions(y_test, test_prob, threshold=0.50)
        m_def["model"] = name
        m_def["mode"] = "default_0.50"
        m_def["auc"] = roc["auc"]
        summary_rows.append(m_def)
        cms_default[f"{name}\n(thr=0.50)"] = ConfusionElements(
            tp=int(m_def["tp"]), tn=int(m_def["tn"]), fp=int(m_def["fp"]), fn=int(m_def["fn"])
        )

        # Val-selected high-sensitivity threshold
        m_op = evaluate_predictions(y_test, test_prob, threshold=thr90)
        m_op["model"] = name
        m_op["mode"] = "val_high_sens_90"
        m_op["auc"] = roc["auc"]
        summary_rows.append(m_op)
        cms_high_sens[f"{name}\n(val thr={thr90:.2f})"] = ConfusionElements(
            tp=int(m_op["tp"]), tn=int(m_op["tn"]), fp=int(m_op["fp"]), fn=int(m_op["fn"])
        )
        op_points[name] = (float(m_op["fpr"]), float(m_op["sensitivity"]), thr90)

    summary_df = pd.DataFrame(summary_rows)
    col_order = [
        "model", "mode", "threshold", "auc", "tp", "tn", "fp", "fn",
        "accuracy", "sensitivity", "specificity", "precision", "f1", "fpr",
        "accuracy_frac", "sensitivity_frac", "specificity_frac", "precision_frac",
    ]
    summary_df = summary_df[col_order]
    summary_df.to_csv(OUT_DIR / "test_summary.csv", index=False)
    pred_table.to_csv(OUT_DIR / "test_predictions.csv", index=False)

    # Plots
    plot_confusion_matrices(
        cms_default,
        save_path=OUT_DIR / "confusion_matrices_default.png",
    )
    plot_confusion_matrices(
        cms_high_sens,
        save_path=OUT_DIR / "confusion_matrices_high_sens.png",
    )
    plot_roc_comparison(
        roc_data,
        save_path=OUT_DIR / "roc_comparison_test.png",
        operating_points=op_points,
    )
    plot_model_comparison_bars(
        summary_df[summary_df["mode"] == "default_0.50"].reset_index(drop=True),
        save_path=OUT_DIR / "model_comparison_bars.png",
    )

    print("\n=== FINAL OFFICIAL TEST SUMMARY (n=482) ===")
    print(
        summary_df[
            ["model", "mode", "threshold", "auc", "accuracy", "sensitivity", "specificity", "precision", "f1", "tp", "tn", "fp", "fn"]
        ].to_string(index=False, float_format=lambda v: f"{v:.4f}")
    )
    print(f"\nSaved all outputs to: {OUT_DIR}")


if __name__ == "__main__":
    main()
