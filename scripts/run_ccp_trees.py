"""Step 5: 1,000-iteration Entropy Decision Tree + CCP pruning + Level 1/2/3 histograms.

Faithfully implements the methodology using patient-level splits on `train + val`
(4,555 events, 2,034 patients), keeping official `test` (482 events) strictly locked:
- Compares two outer 80/20 patient-level sampling modes:
  1. `without_replacement`: shuffled patient holdout (80% train / 20% test).
  2. `with_replacement`: patient bootstrap (80% count sampled with replacement;
     unseen remaining patients form the outer test set).
- Inner split of outer train patients: 80% grow / 20% inner validation (for CCP pruning).
- Model: DecisionTreeClassifier(criterion="entropy", min_samples_leaf=1).
- Tunes `ccp_alpha` strictly on inner validation (tie-break: simpler/larger alpha).
- Evaluates each pruned tree on the untouched outer test set.
- Tracks split features at Level 1 (root, depth 0), Level 2 (depth 1), Level 3 (depth 2)
  across all iterations and saves 3 separate histograms per mode.
- Reports mean, std, and 1.96 * std (95% spread / margin of error) across all iterations.
"""

from __future__ import annotations

import argparse
import os
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.metrics import roc_auc_score
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "processed" / "vtac_features.csv"
OUT_DIR = ROOT / "outputs" / "ccp_tree"
META_COLS = {"record", "event", "label", "split"}

# Shared read-only globals for fast multiprocessing (Linux fork)
_X_ALL: np.ndarray | None = None
_Y_ALL: np.ndarray | None = None
_FEATURE_COLS: list[str] = []
_PATIENT_TO_IDX: dict[str, np.ndarray] = {}
_UNIQUE_PATIENTS: np.ndarray = np.array([])
_MAX_ALPHAS: int = 24


def _init_globals(
    X_all: np.ndarray,
    y_all: np.ndarray,
    feature_cols: list[str],
    records: np.ndarray,
) -> None:
    global _X_ALL, _Y_ALL, _FEATURE_COLS, _PATIENT_TO_IDX, _UNIQUE_PATIENTS
    _X_ALL = X_all
    _Y_ALL = y_all
    _FEATURE_COLS = feature_cols
    _UNIQUE_PATIENTS = np.unique(records)
    _PATIENT_TO_IDX = {
        p: np.flatnonzero(records == p) for p in _UNIQUE_PATIENTS
    }


def _extract_level_features(tree_model: DecisionTreeClassifier) -> tuple[list[str], list[str], list[str]]:
    """Return split feature names at Level 1 (depth 0), Level 2 (depth 1), Level 3 (depth 2)."""
    t = tree_model.tree_
    levels: dict[int, list[str]] = {0: [], 1: [], 2: []}

    def walk(node_id: int, depth: int) -> None:
        if depth > 2 or node_id == -1:
            return
        left = int(t.children_left[node_id])
        right = int(t.children_right[node_id])
        if left == right:  # leaf node
            return
        feat_idx = int(t.feature[node_id])
        if feat_idx >= 0:
            levels[depth].append(_FEATURE_COLS[feat_idx])
        walk(left, depth + 1)
        walk(right, depth + 1)

    walk(0, 0)
    return levels[0], levels[1], levels[2]


def _pick_rows(patient_list: list[str] | np.ndarray) -> np.ndarray:
    chunks = [_PATIENT_TO_IDX[p] for p in patient_list]
    return np.concatenate(chunks)


def _run_one_iteration(args: tuple[int, str, int]) -> dict[str, object]:
    """Run one outer/inner patient-level split, CCP prune, evaluate, and log depth features."""
    iter_idx, mode, seed = args
    rng = np.random.default_rng(seed)

    n_pat = len(_UNIQUE_PATIENTS)
    n_outer_train = int(round(0.8 * n_pat))

    if mode == "without_replacement":
        perm = rng.permutation(_UNIQUE_PATIENTS)
        outer_train_pats = perm[:n_outer_train]
        outer_test_pats = perm[n_outer_train:]
        unique_tr_pats = outer_train_pats
    elif mode == "with_replacement":
        outer_train_pats = rng.choice(_UNIQUE_PATIENTS, size=n_outer_train, replace=True)
        seen = set(outer_train_pats.tolist())
        outer_test_pats = np.array([p for p in _UNIQUE_PATIENTS if p not in seen])
        unique_tr_pats = np.array(list(seen))
    else:
        raise ValueError(f"Unknown mode: {mode}")

    # Inner 80/20 patient-level split of unique outer-train patients
    perm_in = rng.permutation(unique_tr_pats)
    n_grow_u = max(1, int(round(0.8 * len(perm_in))))
    grow_set = set(perm_in[:n_grow_u].tolist())

    if mode == "without_replacement":
        grow_pats = perm_in[:n_grow_u]
        ival_pats = perm_in[n_grow_u:]
    else:
        # Preserve bootstrap multiplicity inside grow; keep inner val unique
        grow_pats = np.array([p for p in outer_train_pats if p in grow_set])
        ival_pats = perm_in[n_grow_u:]

    idx_grow = _pick_rows(grow_pats)
    idx_ival = _pick_rows(ival_pats)
    idx_test = _pick_rows(outer_test_pats)

    # Fit median imputer strictly on inner grow rows
    imputer = SimpleImputer(strategy="median")
    X_grow = imputer.fit_transform(_X_ALL[idx_grow])
    y_grow = _Y_ALL[idx_grow]
    X_ival = imputer.transform(_X_ALL[idx_ival])
    y_ival = _Y_ALL[idx_ival]
    X_test = imputer.transform(_X_ALL[idx_test])
    y_test = _Y_ALL[idx_test]

    # Grow full entropy tree and get pruning path
    full_tree = DecisionTreeClassifier(
        criterion="entropy", min_samples_leaf=1, random_state=seed
    )
    path = full_tree.cost_complexity_pruning_path(X_grow, y_grow)
    alphas = np.unique(np.maximum(path.ccp_alphas, 0.0))

    # Subsample candidate alphas cleanly so 2,000 runs finish quickly
    if len(alphas) > _MAX_ALPHAS:
        idx_pick = np.unique(np.linspace(0, len(alphas) - 1, _MAX_ALPHAS, dtype=int))
        cand_alphas = alphas[idx_pick]
    else:
        cand_alphas = alphas

    # Select best ccp_alpha on inner validation (tie-break: prefer larger/simpler alpha)
    best_alpha = float(cand_alphas[0])
    best_val_acc = -1.0
    for alpha in cand_alphas:
        clf = DecisionTreeClassifier(
            criterion="entropy",
            min_samples_leaf=1,
            ccp_alpha=float(alpha),
            random_state=seed,
        )
        clf.fit(X_grow, y_grow)
        val_acc = float(np.mean(clf.predict(X_ival) == y_ival))
        if val_acc > best_val_acc or (val_acc == best_val_acc and float(alpha) > best_alpha):
            best_val_acc = val_acc
            best_alpha = float(alpha)

    # Refit final pruned tree on grow and evaluate ONCE on untouched outer test
    best_clf = DecisionTreeClassifier(
        criterion="entropy",
        min_samples_leaf=1,
        ccp_alpha=best_alpha,
        random_state=seed,
    )
    best_clf.fit(X_grow, y_grow)

    y_pred = best_clf.predict(X_test)
    y_prob = best_clf.predict_proba(X_test)[:, 1]

    tp = int(np.sum((y_test == 1) & (y_pred == 1)))
    tn = int(np.sum((y_test == 0) & (y_pred == 0)))
    fp = int(np.sum((y_test == 0) & (y_pred == 1)))
    fn = int(np.sum((y_test == 1) & (y_pred == 0)))
    total = tp + tn + fp + fn

    acc = (tp + tn) / total if total else 0.0
    sens = tp / (tp + fn) if (tp + fn) else 0.0
    spec = tn / (tn + fp) if (tn + fp) else 0.0
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    f1 = (2.0 * prec * sens / (prec + sens)) if (prec + sens) else 0.0
    try:
        auc = float(roc_auc_score(y_test, y_prob))
    except ValueError:
        auc = np.nan

    lvl1, lvl2, lvl3 = _extract_level_features(best_clf)
    return {
        "iter": iter_idx,
        "mode": mode,
        "best_alpha": best_alpha,
        "val_acc": best_val_acc,
        "tree_depth": int(best_clf.get_depth()),
        "n_leaves": int(best_clf.get_n_leaves()),
        "n_test_events": total,
        "n_test_patients": int(len(outer_test_pats)),
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "accuracy": acc,
        "sensitivity": sens,
        "specificity": spec,
        "precision": prec,
        "f1": f1,
        "auc": auc,
        "lvl1": lvl1,
        "lvl2": lvl2,
        "lvl3": lvl3,
    }


def _plot_level_histogram(
    counter: Counter[str],
    title: str,
    save_path: Path,
    top_k: int = 12,
    color: str = "#2563eb",
) -> None:
    items = counter.most_common(top_k)
    if not items:
        return
    names = [k for k, _ in items][::-1]
    counts = [v for _, v in items][::-1]

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    bars = ax.barh(names, counts, color=color, alpha=0.9)
    total = sum(counter.values())
    for bar, c in zip(bars, counts):
        pct = 100.0 * c / total if total else 0.0
        ax.text(
            bar.get_width() + max(counts) * 0.015,
            bar.get_y() + bar.get_height() / 2.0,
            f"{c} ({pct:.1f}%)",
            va="center",
            fontsize=8.5,
        )
    ax.set_xlim(0, max(counts) * 1.22)
    ax.set_xlabel("Split Count Across Pruned Trees")
    ax.set_title(title, fontsize=11.5, fontweight="bold")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(save_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def _plot_mode_comparison(summary_df: pd.DataFrame, save_path: Path) -> None:
    metrics = ["accuracy", "sensitivity", "specificity", "precision", "f1", "auc"]
    modes = summary_df["mode"].unique().tolist()
    x = np.arange(len(metrics))
    width = 0.36

    fig, ax = plt.subplots(figsize=(8.6, 5.0))
    colors = ["#2563eb", "#059669"]
    for i, mode in enumerate(modes):
        sub = summary_df[summary_df["mode"] == mode].set_index("metric")
        means = [float(sub.loc[m, "mean"]) for m in metrics]
        errs = [float(sub.loc[m, "ci95_half"]) for m in metrics]
        offset = (i - (len(modes) - 1) / 2.0) * width
        label = "Without Replacement (Holdout)" if mode == "without_replacement" else "With Replacement (Bootstrap)"
        bars = ax.bar(
            x + offset,
            means,
            width=width,
            yerr=errs,
            capsize=4,
            color=colors[i % len(colors)],
            alpha=0.9,
            label=label,
        )
        for bar, val in zip(bars, means):
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                val + 0.012,
                f"{val:.3f}",
                ha="center",
                va="bottom",
                fontsize=7.5,
            )

    ax.set_xticks(x, labels=[m.upper() if m == "auc" else m.capitalize() for m in metrics])
    ax.set_ylim(0.0, 1.08)
    ax.set_ylabel("Mean Score (± 1.96 × std)")
    ax.set_title("1,000-Iteration Pruned Decision Tree (Entropy + CCP)")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.18), ncol=2, fontsize=9)
    fig.tight_layout()
    fig.savefig(save_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def run_mode(
    mode: str,
    n_iter: int,
    workers: int,
    base_seed: int,
    init_args: tuple[np.ndarray, np.ndarray, list[str], np.ndarray],
) -> tuple[pd.DataFrame, dict[str, Counter[str]]]:
    t0 = time.perf_counter()
    tasks = [(i, mode, base_seed + i * 31) for i in range(n_iter)]
    results: list[dict[str, object]] = []
    counters = {"level1": Counter(), "level2": Counter(), "level3": Counter()}

    if workers <= 1 or n_iter <= 10:
        for task in tasks:
            results.append(_run_one_iteration(task))
    else:
        with ProcessPoolExecutor(
            max_workers=workers,
            initializer=_init_globals,
            initargs=init_args,
        ) as pool:
            for idx, res in enumerate(pool.map(_run_one_iteration, tasks, chunksize=8), 1):
                results.append(res)
                if idx % 200 == 0 or idx == n_iter:
                    print(f"[{mode}] {idx}/{n_iter} done in {time.perf_counter() - t0:.1f}s", flush=True)

    for r in results:
        counters["level1"].update(r.pop("lvl1"))
        counters["level2"].update(r.pop("lvl2"))
        counters["level3"].update(r.pop("lvl3"))

    res_df = pd.DataFrame(results)
    res_df.to_csv(OUT_DIR / f"results_{mode}.csv", index=False)

    level_colors = {"level1": "#1d4ed8", "level2": "#059669", "level3": "#d97706"}
    level_labels = {"level1": "Level 1 (Root)", "level2": "Level 2", "level3": "Level 3"}
    for lvl in ("level1", "level2", "level3"):
        c = counters[lvl]
        lvl_df = pd.DataFrame(c.most_common(), columns=["feature", "count"])
        total = sum(c.values())
        lvl_df["percent"] = (100.0 * lvl_df["count"] / total) if total else 0.0
        lvl_df.to_csv(OUT_DIR / f"feature_counts_{lvl}_{mode}.csv", index=False)
        _plot_level_histogram(
            c,
            title=f"{level_labels[lvl]} Features — {mode} ({n_iter} pruned trees)",
            save_path=OUT_DIR / f"hist_{lvl}_{mode}.png",
            color=level_colors[lvl],
        )

    return res_df, counters


def main() -> None:
    global OUT_DIR, _MAX_ALPHAS
    parser = argparse.ArgumentParser(description="Run 1,000-iteration Entropy DT + CCP pruning")
    parser.add_argument("--n-iter", type=int, default=1000)
    parser.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    parser.add_argument("--max-alphas", type=int, default=24)
    args = parser.parse_args()

    OUT_DIR = args.out_dir
    _MAX_ALPHAS = args.max_alphas
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    # STRICTLY exclude locked official test set!
    dev_df = df[df["split"].isin(["train", "val"])].reset_index(drop=True)
    feature_cols = [c for c in dev_df.columns if c not in META_COLS]

    X_all = dev_df[feature_cols].to_numpy(dtype=float)
    y_all = dev_df["label"].to_numpy(dtype=int)
    records = dev_df["record"].to_numpy(dtype=str)

    print(
        f"Dev pool (train + val): {len(dev_df)} events, {len(np.unique(records))} patients "
        f"(False={int((y_all==0).sum())}, True={int((y_all==1).sum())})"
    )
    print("Official test (482 events): LOCKED (not loaded!)")
    _init_globals(X_all, y_all, feature_cols, records)

    summary_rows: list[dict[str, object]] = []
    metrics_to_sum = [
        "accuracy", "sensitivity", "specificity", "precision", "f1", "auc",
        "best_alpha", "tree_depth", "n_leaves",
    ]
    for mode, base_seed in [("without_replacement", 10000), ("with_replacement", 50000)]:
        res_df, counters = run_mode(
            mode,
            args.n_iter,
            args.workers,
            base_seed,
            init_args=(X_all, y_all, feature_cols, records),
        )
        print(f"\n=== Summary: {mode} (n_iter={args.n_iter}) ===")
        for m in metrics_to_sum:
            vals = res_df[m].dropna().to_numpy(dtype=float)
            mean = float(np.mean(vals))
            std = float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0
            ci95 = 1.96 * std
            summary_rows.append({
                "mode": mode,
                "metric": m,
                "mean": mean,
                "std": std,
                "ci95_half": ci95,
                "ci95_low": mean - ci95,
                "ci95_high": mean + ci95,
            })
            print(f"  {m:12s}: {mean:.4f} ± {ci95:.4f} (std={std:.4f})")
        for lvl in ("level1", "level2", "level3"):
            top3 = counters[lvl].most_common(3)
            print(f"  Top {lvl}: {top3}")

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(OUT_DIR / "summary_metrics.csv", index=False)
    _plot_mode_comparison(summary_df, OUT_DIR / "sampling_comparison_ci.png")
    print(f"\nSaved all tables and 6 histograms to: {OUT_DIR}")


if __name__ == "__main__":
    main()
