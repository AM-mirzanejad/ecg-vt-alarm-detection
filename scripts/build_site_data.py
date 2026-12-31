"""Build strictly anonymized static JSON data for the GitHub Pages interactive lab.

Reads verified experiment outputs under outputs/ (no raw waveforms, no record/event IDs)
and writes site/data.json for client-side simulation, ROC inspection, clinical shift
cost optimization, and 1,000-iteration CCP tree stability exploration.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT_FINAL = ROOT / "outputs" / "final_test"
OUT_BASE = ROOT / "outputs" / "baselines"
OUT_CCP = ROOT / "outputs" / "ccp_tree"
SITE_DATA = ROOT / "site" / "data.json"


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _round_probs(rows: list[dict[str, str]], col: str) -> list[float]:
    return [round(float(r[col]), 4) for r in rows]


def _load_split_probs(path: Path, model_cols: dict[str, str]) -> dict[str, Any]:
    rows = _read_csv(path)
    # Deliberately drop `record` and `event` identifiers to keep published data anonymous.
    y = [int(r["label"]) for r in rows]
    probs = {key: _round_probs(rows, col) for key, col in model_cols.items()}
    pos = sum(y)
    neg = len(y) - pos
    return {
        "n": len(y),
        "pos": pos,
        "neg": neg,
        "y": y,
        "probs": probs,
    }


def _load_ccp_summary(path: Path) -> dict[str, dict[str, dict[str, float]]]:
    out: dict[str, dict[str, dict[str, float]]] = {}
    for row in _read_csv(path):
        mode = row["mode"]
        metric = row["metric"]
        out.setdefault(mode, {})[metric] = {
            "mean": round(float(row["mean"]), 4),
            "std": round(float(row["std"]), 4),
            "ci95_half": round(float(row["ci95_half"]), 4),
            "ci95_low": round(float(row["ci95_low"]), 4),
            "ci95_high": round(float(row["ci95_high"]), 4),
        }
    return out


def _load_feature_counts(mode: str, level: int, top_k: int = 8) -> dict[str, Any]:
    path = OUT_CCP / f"feature_counts_level{level}_{mode}.csv"
    rows = _read_csv(path)
    total = sum(int(r["count"]) for r in rows)
    items = [
        {
            "feature": r["feature"],
            "count": int(r["count"]),
            "percent": round(float(r["percent"]), 2),
        }
        for r in rows[:top_k]
    ]
    return {"total_splits": total, "items": items}


def _load_test_summary(path: Path) -> list[dict[str, Any]]:
    name_to_key = {
        "LR": "lr",
        "RF": "rf",
        "LR + SMOTE": "lr_smote",
        "RF + SMOTE": "rf_smote",
        "Entropy DT (CCP)": "dt_ccp",
    }
    rows: list[dict[str, Any]] = []
    for r in _read_csv(path):
        rows.append(
            {
                "model_key": name_to_key[r["model"]],
                "model": r["model"],
                "mode": r["mode"],
                "threshold": float(r["threshold"]),
                "auc": round(float(r["auc"]), 4),
                "tp": int(r["tp"]),
                "tn": int(r["tn"]),
                "fp": int(r["fp"]),
                "fn": int(r["fn"]),
                "accuracy": round(float(r["accuracy"]), 4),
                "sensitivity": round(float(r["sensitivity"]), 4),
                "specificity": round(float(r["specificity"]), 4),
                "precision": round(float(r["precision"]), 4),
                "f1": round(float(r["f1"]), 4),
                "fpr": round(float(r["fpr"]), 4),
                "accuracy_frac": r["accuracy_frac"],
                "sensitivity_frac": r["sensitivity_frac"],
                "specificity_frac": r["specificity_frac"],
                "precision_frac": r["precision_frac"],
            }
        )
    return rows


def main() -> None:
    ccp_info_row = _read_csv(OUT_FINAL / "ccp_selected_info.csv")[0]
    ccp_info = {
        "best_alpha": round(float(ccp_info_row["best_alpha"]), 6),
        "n_alphas_tested": int(ccp_info_row["n_alphas_tested"]),
        "tree_depth": int(ccp_info_row["tree_depth"]),
        "n_leaves": int(ccp_info_row["n_leaves"]),
        "val_auc": round(float(ccp_info_row["val_auc"]), 4),
        "val_accuracy": round(float(ccp_info_row["val_accuracy"]), 4),
        "val_sensitivity": round(float(ccp_info_row["val_sensitivity"]), 4),
        "val_specificity": round(float(ccp_info_row["val_specificity"]), 4),
        "val_f1": round(float(ccp_info_row["val_f1"]), 4),
    }

    test_split = _load_split_probs(
        OUT_FINAL / "test_predictions.csv",
        {
            "rf_smote": "prob_RF_SMOTE",
            "rf": "prob_RF",
            "lr": "prob_LR",
            "lr_smote": "prob_LR_SMOTE",
            "dt_ccp": "prob_Entropy_DT_CCP",
        },
    )
    test_split["patients"] = 226

    val_split = _load_split_probs(
        OUT_BASE / "val_probabilities.csv",
        {
            "rf_smote": "prob_RF_SMOTE",
            "rf": "prob_RF",
            "lr": "prob_LR",
            "lr_smote": "prob_LR_SMOTE",
        },
    )
    val_split["patients"] = 226

    payload = {
        "meta": {
            "dataset": "PhysioNet VTaC v1.1",
            "pre_alarm_window_s": 300,
            "total_events": 5037,
            "total_patients": 2260,
            "train_events": 4060,
            "train_patients": 1808,
            "val_events": 495,
            "val_patients": 226,
            "test_events": 482,
            "test_patients": 226,
            "patient_overlap": 0,
            "ccp_iterations": 1000,
            "ccp_selected": ccp_info,
        },
        "models": [
            {
                "key": "rf_smote",
                "name": "RF + SMOTE",
                "val_thr_90": 0.30,
                "color": "#10f5a0",
                "has_val": True,
                "winner": True,
            },
            {
                "key": "rf",
                "name": "RF",
                "val_thr_90": 0.25,
                "color": "#22d3ee",
                "has_val": True,
                "winner": False,
            },
            {
                "key": "lr",
                "name": "LR",
                "val_thr_90": 0.15,
                "color": "#fbbf24",
                "has_val": True,
                "winner": False,
            },
            {
                "key": "lr_smote",
                "name": "LR + SMOTE",
                "val_thr_90": 0.30,
                "color": "#60a5fa",
                "has_val": True,
                "winner": False,
            },
            {
                "key": "dt_ccp",
                "name": "Entropy DT (CCP)",
                "val_thr_90": 0.10,
                "color": "#c084fc",
                "has_val": False,
                "winner": False,
            },
        ],
        "splits": {
            "test": test_split,
            "val": val_split,
        },
        "test_summary": _load_test_summary(OUT_FINAL / "test_summary.csv"),
        "ccp_summary": _load_ccp_summary(OUT_CCP / "summary_metrics.csv"),
        "ccp_features": {
            mode: {f"level{lvl}": _load_feature_counts(mode, lvl) for lvl in (1, 2, 3)}
            for mode in ("without_replacement", "with_replacement")
        },
    }

    SITE_DATA.parent.mkdir(parents=True, exist_ok=True)
    SITE_DATA.write_text(
        json.dumps(payload, separators=(",", ":"), ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Wrote {SITE_DATA.relative_to(ROOT)} ({SITE_DATA.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
