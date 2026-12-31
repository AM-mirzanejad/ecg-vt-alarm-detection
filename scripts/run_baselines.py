"""Step 4: Course assignment baselines (LR, RF), threshold sweep, and SMOTE.

Strict zero-leakage design:
- Uses ONLY official `train` (4,060) and `val` (495) splits.
- Official `test` (482) stays completely locked until Step 6 (final comparison).
- Imputer, scaler, and SMOTE are fit strictly on `train`.
- Reuses `src/evaluation.py` (exact manual TP/TN/FP/FN formulas) and `src/plotting.py`.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from imblearn.over_sampling import SMOTE
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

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
from src.plotting import (
    plot_confusion_matrices,
    plot_roc_comparison,
    plot_smote_comparison,
    plot_threshold_tradeoffs,
)

DATA_PATH = ROOT / "data" / "processed" / "vtac_features.csv"
OUT_DIR = ROOT / "outputs" / "baselines"
RANDOM_STATE = 42
META_COLS = {"record", "event", "label", "split"}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    feature_cols = [c for c in df.columns if c not in META_COLS]

    train_df = df[df["split"] == "train"].reset_index(drop=True)
    val_df = df[df["split"] == "val"].reset_index(drop=True)

    X_train_raw = train_df[feature_cols].to_numpy(dtype=float)
    y_train = train_df["label"].to_numpy(dtype=int)
    X_val_raw = val_df[feature_cols].to_numpy(dtype=float)
    y_val = val_df["label"].to_numpy(dtype=int)

    print(f"Train: {len(train_df)} rows (False={int((y_train==0).sum())}, True={int((y_train==1).sum())})")
    print(f"Val  : {len(val_df)} rows (False={int((y_val==0).sum())}, True={int((y_val==1).sum())})")
    print("Test : LOCKED (not loaded here!)")

    # Fit imputer and scaler STRICTLY on train
    imputer = SimpleImputer(strategy="median")
    X_train_imp = imputer.fit_transform(X_train_raw)
    X_val_imp = imputer.transform(X_val_raw)

    scaler = StandardScaler()
    X_train_sc = scaler.fit_transform(X_train_imp)
    X_val_sc = scaler.transform(X_val_imp)

    # Fit SMOTE STRICTLY on train (never touch val or test)
    smote = SMOTE(random_state=RANDOM_STATE)
    X_train_sc_sm, y_train_sc_sm = smote.fit_resample(X_train_sc, y_train)
    X_train_imp_sm, y_train_imp_sm = smote.fit_resample(X_train_imp, y_train)
    print(
        f"After SMOTE (train only): {len(y_train_sc_sm)} rows "
        f"(False={int((y_train_sc_sm==0).sum())}, True={int((y_train_sc_sm==1).sum())})"
    )

    # Train 4 models
    models = {
        "LR": (
            LogisticRegression(max_iter=2000, random_state=RANDOM_STATE),
            X_train_sc,
            y_train,
            X_val_sc,
        ),
        "RF": (
            RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
            X_train_imp,
            y_train,
            X_val_imp,
        ),
        "LR + SMOTE": (
            LogisticRegression(max_iter=2000, random_state=RANDOM_STATE),
            X_train_sc_sm,
            y_train_sc_sm,
            X_val_sc,
        ),
        "RF + SMOTE": (
            RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
            X_train_imp_sm,
            y_train_imp_sm,
            X_val_imp,
        ),
    }

    summary_rows: list[dict[str, object]] = []
    roc_data: dict[str, dict[str, np.ndarray | float]] = {}
    cms_default: dict[str, ConfusionElements] = {}
    cms_high_sens: dict[str, ConfusionElements] = {}
    op_points: dict[str, tuple[float, float, float]] = {}
    prob_table = val_df[["record", "event", "label"]].copy()

    for name, (clf, X_tr, y_tr, X_va) in models.items():
        clf.fit(X_tr, y_tr)
        y_prob = clf.predict_proba(X_va)[:, 1]
        safe_name = name.replace(" + ", "_").replace(" ", "_")
        prob_table[f"prob_{safe_name}"] = y_prob

        roc = compute_roc_summary(y_val, y_prob)
        roc_data[name] = roc

        # Default threshold 0.50
        m_def = evaluate_predictions(y_val, y_prob, threshold=0.50)
        m_def["model"] = name
        m_def["mode"] = "default_0.50"
        m_def["auc"] = roc["auc"]
        summary_rows.append(m_def)
        cms_default[f"{name}\n(thr=0.50)"] = ConfusionElements(
            tp=int(m_def["tp"]), tn=int(m_def["tn"]), fp=int(m_def["fp"]), fn=int(m_def["fn"])
        )

        # Threshold sweep 0.05..0.95
        sweep_df = sweep_thresholds(y_val, y_prob)
        sweep_df.to_csv(OUT_DIR / f"sweep_{safe_name}.csv", index=False)

        # High-sensitivity operating point (target >= 0.90)
        op90 = select_high_sensitivity_threshold(sweep_df, min_sensitivity=0.90)
        thr90 = float(op90["threshold"])
        m_op = evaluate_predictions(y_val, y_prob, threshold=thr90)
        m_op["model"] = name
        m_op["mode"] = "high_sens_90"
        m_op["auc"] = roc["auc"]
        summary_rows.append(m_op)
        cms_high_sens[f"{name}\n(thr={thr90:.2f})"] = ConfusionElements(
            tp=int(m_op["tp"]), tn=int(m_op["tn"]), fp=int(m_op["fp"]), fn=int(m_op["fn"])
        )
        op_points[name] = (float(m_op["fpr"]), float(m_op["sensitivity"]), thr90)

        if name in ("LR", "RF"):
            plot_threshold_tradeoffs(
                sweep_df,
                model_name=name,
                save_path=OUT_DIR / f"threshold_tradeoffs_{safe_name}.png",
                selected_threshold=thr90,
            )

    summary_df = pd.DataFrame(summary_rows)
    col_order = [
        "model", "mode", "threshold", "auc", "tp", "tn", "fp", "fn",
        "accuracy", "sensitivity", "specificity", "precision", "f1", "fpr",
        "accuracy_frac", "sensitivity_frac", "specificity_frac", "precision_frac",
    ]
    summary_df = summary_df[col_order]
    summary_df.to_csv(OUT_DIR / "val_summary.csv", index=False)
    prob_table.to_csv(OUT_DIR / "val_probabilities.csv", index=False)

    # Plots
    plot_confusion_matrices(cms_default, OUT_DIR / "confusion_matrices_default.png")
    plot_confusion_matrices(cms_high_sens, OUT_DIR / "confusion_matrices_high_sens.png")
    plot_roc_comparison(roc_data, OUT_DIR / "roc_comparison.png", operating_points=op_points)

    def_df = summary_df[summary_df["mode"] == "default_0.50"].set_index("model")
    plot_smote_comparison(def_df, OUT_DIR / "smote_comparison.png")

    print("\n=== Validation Results (Exact Manual Metrics) ===")
    for _, r in summary_df.iterrows():
        print(
            f"{r['model']:11s} | {r['mode']:12s} | thr={r['threshold']:.2f} | AUC={r['auc']:.3f} | "
            f"TP={r['tp']:3d} TN={r['tn']:3d} FP={r['fp']:3d} FN={r['fn']:3d} | "
            f"Acc={r['accuracy']:.3f} ({r['accuracy_frac']}) "
            f"Sens={r['sensitivity']:.3f} ({r['sensitivity_frac']}) "
            f"Spec={r['specificity']:.3f} ({r['specificity_frac']}) "
            f"Prec={r['precision']:.3f} ({r['precision_frac']}) "
            f"F1={r['f1']:.3f}"
        )
    print(f"\nSaved all tables and plots to: {OUT_DIR}")


if __name__ == "__main__":
    main()
