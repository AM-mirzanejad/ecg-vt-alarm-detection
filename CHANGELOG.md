# Changelog

All notable changes to **ecg-vt-alarm-detection** are documented in this file.

## [1.0.0] - 2026-12-31

### Added
- **Feature Extraction (`scripts/extract_features.py`):** Parallel WFDB waveform extraction (`t <= 300 s`, zero-phase Butterworth `sosfiltfilt`, Welch PSD, SQI, baseline-vs-alarm ratios, `±0.6 s` lagged cross-channel correlations) yielding `5,037 × 78` features in `15.28 s` (`0` errors, `0` infs).
- **Manual Evaluation & Plotting (`src/evaluation.py`, `src/plotting.py`):** Explicit `(TP, TN, FP, FN)` metrics, threshold sweep (`0.05–0.95`), ROC/AUC summaries, confusion matrices, tradeoff plots, and SMOTE comparison plots.
- **Baselines & SMOTE (`scripts/run_baselines.py`):** `LR`, `RF`, `LR + SMOTE`, and `RF + SMOTE` trained strictly on `train` (`4,060`) and tuned strictly on `val` (`495`).
- **1,000-Iteration CCP Decision Trees (`scripts/run_ccp_trees.py`):** `without_replacement` vs. `with_replacement` Entropy DT with inner-validation `ccp_alpha` pruning on `train + val` (`4,555`) plus Level 1–3 feature histograms.
- **Single-Unlock Final Test Audit (`scripts/run_final_test.py`):** Fair evaluation of all 5 models on untouched official `test` (`482` events, `226` patients): `RF + SMOTE` (`0.50`) reached `AUC 0.8992` / `F1 0.7203`; `RF` (`val thr=0.25`) reached `Sensitivity 92.0%` (`126/137`, `11 FN`).
- **Bilingual Documentation & Animated README:** Step-by-step Persian guides (`docs/*_FA.md`), 4 open-access reference papers & Persian guides (`docs/papers/`, `docs/papers_fa/`), 7 animated pure-SVG visuals, 10 curated matplotlib plots, and full RTL Persian README (`docs/README.fa.md`).
- **Repository Hygiene, Community Files & CI:** `LICENSE` (MIT), `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CITATION.cff`, `configs/experiment.yaml`, `.github/ISSUE_TEMPLATE/*`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/dependabot.yml`, unit tests (`tests/test_evaluation.py`), and GitHub Actions CI (`.github/workflows/ci.yml`).
