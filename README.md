# ECG VT Alarm Detection

Clinical AI classification evaluation and model comparison pipeline on **VTaC** (Ventricular Tachycardia Alarms from ICU Monitors, PhysioNet) — distinguishing **True VT alarms** (positive class) from **False VT alarms** (negative class).

## Dataset

- **Primary dataset:** [VTaC: A Benchmark Dataset of Ventricular Tachycardia Alarms from ICU Monitors v1.0](https://physionet.org/content/vtac/1.0/) (PhysioNet, Open Access, `CC BY-SA 4.0`).
- **Local placement:** Raw waveform files are excluded from Git via `.gitignore`. Place downloaded files under `data/raw/`.

## Assignment Tasks

1. **Confusion Matrix & Manual Metrics**
   - Train **Logistic Regression** and **Random Forest** baselines.
   - Build 2×2 confusion matrices on the held-out test set.
   - Manually compute `Accuracy`, `Sensitivity (Recall/TPR)`, `Specificity (TNR)`, `Precision (PPV)`, and `F1-score` from `TP`, `TN`, `FP`, `FN` with exact counts and fractions.
2. **Threshold Tuning & ROC Analysis**
   - Sweep decision thresholds from `0.05` to `0.95`.
   - Plot ROC curves for both models, compute `AUC`, and select an optimal clinical operating point prioritizing high sensitivity (minimizing fatal missed VT alarms).
3. **Imbalance Mitigation (SMOTE)**
   - Apply **SMOTE** oversampling strictly to the training set (no leakage into validation/test).
   - Compare `F1-score`, `Sensitivity`, `Specificity`, `Precision`, and `Accuracy` before vs. after resampling.
4. **Presentation & Clinical Deployment Audit**
   - Summarize numerical audit, ROC/threshold plots, and clinical trade-offs (alarm fatigue vs. missed true VT events) for a 10-minute presentation.

## Repository Structure

```text
ecg-vt-alarm-detection/
├── configs/            # Experiment and preprocessing configs
├── data/
│   ├── raw/            # Original downloaded dataset (git-ignored)
│   ├── processed/      # Extracted ECG/waveform features (git-ignored)
│   └── splits/         # Patient-level train/val/test splits (git-ignored)
├── notebooks/          # Exploration and presentation notebooks
├── outputs/            # Metrics tables, ROC plots, confusion matrices (git-ignored)
├── scripts/            # Dataset organization and pipeline runner scripts
├── src/
│   ├── __init__.py
│   ├── evaluation.py   # Manual confusion-matrix metrics, threshold sweep, ROC/AUC
│   └── plotting.py     # Presentation-ready plots (CM, ROC, threshold, SMOTE)
├── .gitignore
├── requirements.txt
└── README.md
```

## Status

- [x] Repository initialized on GitHub
- [x] Core manual evaluation (`src/evaluation.py`) and plotting (`src/plotting.py`) utilities
- [ ] Place VTaC dataset in `data/raw/` and run organization/integrity script
- [ ] Build waveform feature extraction & patient-level splits
- [ ] Run Task 1 (LR & RF confusion matrices + manual metrics)
- [ ] Run Task 2 (Threshold sweep `0.05–0.95`, ROC/AUC, clinical operating point)
- [ ] Run Task 3 (SMOTE on training set, before vs. after comparison)
- [ ] Prepare Task 4 (10-minute presentation visuals & clinical risk summary)
