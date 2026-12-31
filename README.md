<div align="center">

<!-- Animated Live ICU Monitor Hero Banner -->
<img src="assets/readme/hero-ecg-banner.svg" alt="ECG VT Alarm Detection — Animated ICU Monitor Banner" width="100%"/>

<br/><br/>

<!-- Verified Status & Tech Badges -->
<p align="center">
  <a href="https://physionet.org/content/vtac/1.1/"><img src="https://img.shields.io/badge/Dataset-PhysioNet_VTaC_v1.1-22d3ee?style=for-the-badge&labelColor=0a1120" alt="Dataset VTaC v1.1"/></a>
  <img src="https://img.shields.io/badge/Events-5%2C037_(2%2C260_pts)-10f5a0?style=for-the-badge&labelColor=0a1120" alt="5,037 events"/>
  <img src="https://img.shields.io/badge/Test_AUC-0.899_(RF%2BSMOTE)-10f5a0?style=for-the-badge&labelColor=0a1120" alt="Test AUC 0.899"/>
  <img src="https://img.shields.io/badge/Clinical_Sens-92.0%25_(thr%3D0.25)-ff4d6d?style=for-the-badge&labelColor=0a1120" alt="Clinical Sensitivity 92.0%"/>
  <img src="https://img.shields.io/badge/Data_Leakage-ZERO-fbbf24?style=for-the-badge&labelColor=0a1120" alt="Zero Data Leakage"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-3776ab?style=flat-square&logo=python&logoColor=white&labelColor=0a1120" alt="Python"/>
  <img src="https://img.shields.io/badge/scikit--learn-1.10-f7931e?style=flat-square&logo=scikitlearn&logoColor=white&labelColor=0a1120" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/imbalanced--learn-0.14-10b981?style=flat-square&labelColor=0a1120" alt="imbalanced-learn"/>
  <img src="https://img.shields.io/badge/wfdb-7.2-22d3ee?style=flat-square&labelColor=0a1120" alt="wfdb"/>
  <img src="https://img.shields.io/badge/SciPy-1.18-60a5fa?style=flat-square&logo=scipy&logoColor=white&labelColor=0a1120" alt="SciPy"/>
  <img src="https://img.shields.io/badge/VTaC_License-CC_BY--SA_4.0-a78bfa?style=flat-square&labelColor=0a1120" alt="Dataset License CC BY-SA 4.0"/>
</p>

<!-- Quick Jump Navigation -->
<p align="center">
  <a href="#-final-test-results"><b>📊 Results</b></a> •
  <a href="#-animated-pipeline--architecture"><b>⚙️ Pipeline</b></a> •
  <a href="#-dataset--zero-leakage-split"><b>🫀 Dataset</b></a> •
  <a href="#-1000-iteration-ccp-decision-trees"><b>🌳 CCP Trees</b></a> •
  <a href="#-visual-gallery"><b>📈 Charts</b></a> •
  <a href="#-persian-documentation-hub-راهنمای-فارسی"><b>📚 Docs (FA)</b></a> •
  <a href="#-quick-start"><b>🚀 Quick Start</b></a> •
  <a href="#-ai-agent-navigation-guide"><b>🤖 AI Map</b></a>
</p>

</div>

> **Clinical Problem:** Roughly **71.4%** (`3,596 / 5,037`) of Ventricular Tachycardia (`VT`) monitor alarms in ICUs are **false alarms**, fueling alarm fatigue among clinicians. This reproducible pipeline uses strictly **pre-alarm (`t ≤ 300 s`)** physiological waveforms (`II`, `V`, `PLETH`, `ABP`) to separate **True VT (`1`)** from **False VT (`0`)** — with **zero patient overlap** across splits and a **single-unlock official test audit**.

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 📊 Final Test Results

<!-- Animated Radial Gauges & Bar Scoreboard -->
<p align="center">
  <img src="assets/readme/metrics-showcase.svg" alt="Animated Official Test Set Scoreboard" width="100%"/>
</p>

All five models were evaluated **once** on the untouched official **VTaC v1.1 `test` split (`n = 482` events, `226` patients, `137` True VT, `345` False VT)**. Imputers, scalers, and `SMOTE` were fit strictly on `train` (`4,060`); high-sensitivity operating thresholds and `ccp_alpha` (`0.003341`, depth `10`, `33` leaves) were tuned strictly on `val` (`495`).

### Default Operating Threshold (`0.50`)

| Model | AUC | Accuracy | Sensitivity | Specificity | Precision | F1 | `TP / TN / FP / FN` |
|---|---:|---:|---:|---:|---:|---:|:---:|
| **`RF + SMOTE`** ★ | **`0.8992`** | **`0.8485`** (`409/482`) | `0.6861` (`94/137`) | `0.9130` (`315/345`) | `0.7581` (`94/124`) | **`0.7203`** | `94 / 315 / 30 / 43` |
| `RF` | `0.8920` | `0.8237` (`397/482`) | `0.4891` (`67/137`) | **`0.9565`** (`330/345`) | **`0.8171`** (`67/82`) | `0.6119` | `67 / 330 / 15 / 70` |
| `LR` | `0.8255` | `0.7739` (`373/482`) | `0.4307` (`59/137`) | `0.9101` (`314/345`) | `0.6556` (`59/90`) | `0.5198` | `59 / 314 / 31 / 78` |
| `LR + SMOTE` | `0.8175` | `0.7427` (`358/482`) | **`0.7956`** (`109/137`) | `0.7217` (`249/345`) | `0.5317` (`109/205`) | `0.6374` | `109 / 249 / 96 / 28` |
| `Entropy DT (CCP)` | `0.7162` | `0.7386` (`356/482`) | `0.5255` (`72/137`) | `0.8232` (`284/345`) | `0.5414` (`72/133`) | `0.5333` | `72 / 284 / 61 / 65` |

### Clinical Safety Mode (`val`-Selected High-Sensitivity Thresholds, target `Sens ≥ 0.90` on `val`)

| Model | Threshold (`val`) | AUC | Accuracy | Sensitivity | Specificity | Precision | F1 | `TP / TN / FP / FN` |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| **`RF`** ★ | **`0.25`** | `0.8920` | **`0.7261`** (`350/482`) | `0.9197` (`126/137`) | **`0.6493`** (`224/345`) | **`0.5101`** (`126/247`) | **`0.6562`** | `126 / 224 / 121 / 11` |
| `RF + SMOTE` | `0.30` | **`0.8992`** | `0.7158` (`345/482`) | `0.9124` (`125/137`) | `0.6377` (`220/345`) | `0.5000` (`125/250`) | `0.6460` | `125 / 220 / 125 / 12` |
| `LR + SMOTE` | `0.30` | `0.8175` | `0.6037` (`291/482`) | `0.9270` (`127/137`) | `0.4754` (`164/345`) | `0.4123` (`127/308`) | `0.5708` | `127 / 164 / 181 / 10` |
| `LR` | `0.15` | `0.8255` | `0.5892` (`284/482`) | **`0.9635`** (`132/137`) | `0.4406` (`152/345`) | `0.4062` (`132/325`) | `0.5714` | `132 / 152 / 193 / 5` |
| `Entropy DT (CCP)` | `0.10` | `0.7162` | `0.5145` (`248/482`) | `0.8029` (`110/137`) | `0.4000` (`138/345`) | `0.3470` (`110/317`) | `0.4846` | `110 / 138 / 207 / 27` |

<details>
<summary><b>🔎 Expand: Validation Split Results (`val`, `n = 495`) & Real `test` Event Case Studies</b></summary>

#### Validation Set (`val`: `495` events, `141` True VT, `354` False VT)

| Model | Mode | Threshold | AUC | Accuracy | Sensitivity | Specificity | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| `LR` | `default_0.50` | `0.50` | `0.771` | `0.768` (`380/495`) | `0.369` (`52/141`) | `0.927` (`328/354`) | `0.475` |
| `LR` | `high_sens_90` | `0.15` | `0.771` | `0.578` (`286/495`) | `0.901` (`127/141`) | `0.449` (`159/354`) | `0.549` |
| `RF` | `default_0.50` | `0.50` | **`0.882`** | **`0.836`** (`414/495`) | `0.518` (`73/141`) | **`0.963`** (`341/354`) | `0.643` |
| `RF` | `high_sens_90` | `0.25` | **`0.882`** | `0.735` (`364/495`) | **`0.908`** (`128/141`) | `0.667` (`236/354`) | **`0.661`** |
| `LR + SMOTE` | `default_0.50` | `0.50` | `0.773` | `0.731` (`362/495`) | `0.730` (`103/141`) | `0.732` (`259/354`) | `0.608` |
| `LR + SMOTE` | `high_sens_90` | `0.30` | `0.773` | `0.592` (`293/495`) | `0.901` (`127/141`) | `0.469` (`166/354`) | `0.557` |
| `RF + SMOTE` | `default_0.50` | `0.50` | `0.865` | `0.804` (`398/495`) | `0.638` (`90/141`) | `0.870` (`308/354`) | `0.650` |
| `RF + SMOTE` | `high_sens_90` | `0.30` | `0.865` | `0.729` (`361/495`) | `0.901` (`127/141`) | `0.661` (`234/354`) | `0.655` |

#### Three Concrete Official `test` Predictions (from `FINAL_TEST_COMPARISON_FA.md`)

| Event | Ground Truth | `LR` | `RF` | `LR+SMOTE` | `RF+SMOTE` | `DT (CCP)` | Takeaway |
|---|:---:|---:|---:|---:|---:|---:|---|
| `105bad_0007` | **True VT (`1`)** | `0.553` | `0.587` | `0.774` | **`0.930`** | `0.241` | Ensemble beats single pruned tree |
| `195fb9_0053` | **False VT (`0`)** | `0.073` | `0.047` | `0.132` | `0.067` | `0.024` | All 5 models confidently suppress noise |
| `0613e6_0314` | **True VT (`1`)** | `0.302` | `0.360` | `0.507` | `0.380` | `0.571` | Saved by `val`-tuned thresholds (`0.15 / 0.25 / 0.30`) |

</details>

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## ⚙️ Animated Pipeline & Architecture

<p align="center">
  <img src="assets/readme/pipeline-flow.svg" alt="Animated End-to-End Pipeline Flow" width="100%"/>
</p>

```mermaid
flowchart LR
    RAW["data/raw/ VTaC v1.1\n(WFDB waveforms, git-ignored)"] --> EXT["scripts/extract_features.py\n(t <= 300s, Butterworth, Welch PSD)"]
    EXT --> FEAT["data/processed/vtac_features.csv\n(5,037 x 78, git-ignored)"]
    FEAT --> BASE["scripts/run_baselines.py\n(Train 4,060 + Val 495 only)"]
    FEAT --> CCP["scripts/run_ccp_trees.py\n(Train+Val 4,555 • 2 x 1,000 iters)"]
    FEAT --> FIN["scripts/run_final_test.py\n(Locked Test 482 evaluated ONCE)"]
    EVAL["src/evaluation.py\n(Manual TP/TN/FP/FN, ROC, Sweep)"] --> BASE & CCP & FIN
    PLOT["src/plotting.py\n(CM, ROC, Tradeoff, SMOTE)"] --> BASE & FIN
```

**Why this pipeline is strictly leak-free:**
- **Temporal causality:** Only pre-alarm segments (`t ≤ 300 s`) are read (`baseline: 0–240 s`, `alarm: 270–300 s`).
- **Patient-level isolation:** Zero overlapping patient IDs across `train`, `val`, and `test` (asserted in code).
- **Train-only fitting:** `SimpleImputer(strategy="median")`, `StandardScaler()`, and `SMOTE(random_state=42)` (`train`: `4,060 → 5,794`) fit exclusively on `train`.
- **Single-unlock test audit:** Thresholds and `ccp_alpha` are tuned strictly on `val`, then applied unchanged to `test`.

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 🫀 Dataset & Zero-Leakage Split

<p align="center">
  <img src="assets/readme/dataset-split-pulse.svg" alt="VTaC v1.1 Split and Channel Availability" width="100%"/>
</p>

- **Source:** [PhysioNet VTaC v1.1 — Ventricular Tachycardia Alarms from ICU Monitors](https://physionet.org/content/vtac/1.1/) (Open Access, `CC BY-SA 4.0`).
- **Extracted table:** `5,037` events × `78` columns (`4` metadata + `74` engineered signal features), `4.7 MB`, built in **`15.28 s`** with **`0` errors**, **`0` infs**, and **`0` NaNs inside present channels**.
- **Signal preprocessing:** `wfdb.read_record(..., layout="uniform")`, zero-phase Butterworth `sosfiltfilt` (`0.5–40 Hz` ECG `II`/`V`, `0.5–8 Hz` `PLETH`/`ABP`), SQI (`flatline_frac`, `clip_frac`), Welch PSD (`dom_freq`, `spec_entropy`, `band_2_5_ratio`, `band_5_15_ratio`), baseline-vs-alarm ratios, and `±0.6 s` lagged cross-channel correlations.

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 🌳 1,000-Iteration CCP Decision Trees

<p align="center">
  <img src="assets/readme/tree-features-pulse.svg" alt="1,000-Iteration CCP Decision Tree Feature Hierarchy" width="100%"/>
</p>

On `train + val` (`4,555` events, `2,034` patients; `test` remained locked), `scripts/run_ccp_trees.py` ran **1,000 patient-level repetitions** comparing **without-replacement (holdout)** vs. **with-replacement (bootstrap)** sampling with `DecisionTreeClassifier(criterion="entropy", min_samples_leaf=1)` and inner-validation `CCP` pruning (`ccp_alpha`).

| Metric | `without_replacement` (`mean ± 1.96×std`) | `with_replacement` (`mean ± 1.96×std`) |
|---|---:|---:|
| **AUC** | **`0.7331 ± 0.0805`** | `0.6953 ± 0.1347` |
| **Accuracy** | **`0.7413 ± 0.0408`** | `0.7302 ± 0.0325` |
| **Sensitivity** | **`0.4593 ± 0.1877`** | `0.4015 ± 0.2979` |
| **Specificity** | `0.8549 ± 0.0765` | **`0.8630 ± 0.1147`** |
| **Precision** | **`0.5528 ± 0.1678`** | `0.4919 ± 0.3258` |
| **F1-score** | **`0.4968 ± 0.1584`** | `0.4364 ± 0.2957` |
| `best_alpha` | `0.0051 ± 0.0113` | `0.0110 ± 0.0266` |
| Depth / Leaves (mean) | `11.00 / 47.79` | `9.21 / 34.82` |

> **Interpretability insight:** While an ensemble (`RF + SMOTE`, `AUC 0.899`) dominates raw accuracy, a single pruned Entropy DT reveals the dominant physiological cues: **dominant frequency (`II_alarm_dom_freq`, 80.3% of roots)**, **waveform oscillation rate (`II_alarm_zcr`, 43.5% of Level 2)**, **ECG–PLETH coupling (`corr_II_PLETH_max`, 21.4% of Level 2)**, and **morphology kurtosis (`II_alarm_kurt`, 33.8% of Level 3)**. Note: `±` values above are `1.96 × std` (not variance).

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 📈 Visual Gallery

<details open>
<summary><b>🏆 Official Test Set: ROC Curves & 5-Model Comparison (`n = 482`)</b></summary>
<p align="center">
  <img src="assets/readme/charts/roc_comparison_test.png" width="49%" alt="ROC Curves on Locked Official Test Set"/>
  <img src="assets/readme/charts/model_comparison_bars.png" width="49%" alt="Grouped Bar Comparison on Official Test Set"/>
</p>
</details>

<details>
<summary><b>🧩 Confusion Matrices: Default (`0.50`) vs. Clinical Safety (`val`-Selected)</b></summary>
<p align="center"><b>Default Threshold (`0.50`)</b></p>
<p align="center"><img src="assets/readme/charts/confusion_matrices_default.png" width="100%" alt="Official Test Confusion Matrices Default"/></p>
<p align="center"><b>High-Sensitivity Thresholds (tuned strictly on `val`)</b></p>
<p align="center"><img src="assets/readme/charts/confusion_matrices_high_sens.png" width="100%" alt="Official Test Confusion Matrices High Sensitivity"/></p>
</details>

<details>
<summary><b>🌳 1,000-Iteration CCP Trees: Confidence Intervals & Level 1–3 Histograms</b></summary>
<p align="center"><img src="assets/readme/charts/sampling_comparison_ci.png" width="88%" alt="Sampling Comparison CI"/></p>
<p align="center">
  <img src="assets/readme/charts/hist_level1_without_replacement.png" width="32%" alt="Level 1 Root Features"/>
  <img src="assets/readme/charts/hist_level2_without_replacement.png" width="32%" alt="Level 2 Sub-root Features"/>
  <img src="assets/readme/charts/hist_level3_without_replacement.png" width="32%" alt="Level 3 Deep Features"/>
</p>
</details>

<details>
<summary><b>⚖️ Validation Trade-offs: RF Threshold Sweep & SMOTE Effect (`val`, `n = 495`)</b></summary>
<p align="center">
  <img src="assets/readme/charts/threshold_tradeoffs_RF.png" width="49%" alt="RF Threshold Tradeoffs"/>
  <img src="assets/readme/charts/smote_comparison.png" width="49%" alt="SMOTE Comparison on Validation"/>
</p>
</details>

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 📚 Persian Documentation Hub (راهنمای فارسی)

All steps are documented from zero to hero in plain, beginner-friendly Persian with verified numbers and real dataset examples:

| Step | Persian Guide | What It Covers |
|---|---|---|
| **Dataset** | [DATASET_GUIDE_FA.md](docs/DATASET_GUIDE_FA.md) | `VTaC v1.1` structure, splits, labels & waveform files |
| **Feature Extraction** | [FEATURE_EXTRACTION_GUIDE_FA.md](docs/FEATURE_EXTRACTION_GUIDE_FA.md) | All `78` columns, DSP pipeline & 3 real examples |
| **Baselines & SMOTE** | [BASELINES_AND_SMOTE_GUIDE_FA.md](docs/BASELINES_AND_SMOTE_GUIDE_FA.md) | `LR`, `RF`, manual metrics, threshold sweep, `SMOTE` & 3 `val` examples |
| **1,000× CCP Trees** | [CCP_TREE_1000_GUIDE_FA.md](docs/CCP_TREE_1000_GUIDE_FA.md) | Holdout vs. bootstrap, `std` vs. variance, Level 1–3 histograms |
| **Final Test Audit** | [FINAL_TEST_COMPARISON_FA.md](docs/FINAL_TEST_COMPARISON_FA.md) | Locked `test` comparison across all 5 models & 3 real cases |
| **Papers Index** | [docs/papers_fa/README.md](docs/papers_fa/README.md) | Guided index for the 4 reference papers & Persian translations |

<details>
<summary><b>📄 Reference Papers & Persian Translations (4 Open-Access Papers)</b></summary>

| # | Original PDF | Beginner-Friendly Persian Guide |
|---|---|---|
| 1 | [01_Lehman_2023_VTaC_NeurIPS.pdf](docs/papers/01_Lehman_2023_VTaC_NeurIPS.pdf) | [01_Lehman_2023_VTaC_NeurIPS_FA.md](docs/papers_fa/01_Lehman_2023_VTaC_NeurIPS_FA.md) |
| 2 | [02_Farayola_2025_Reducing_False_VT_Alarms_ML.pdf](docs/papers/02_Farayola_2025_Reducing_False_VT_Alarms_ML.pdf) | [02_Farayola_2025_Reducing_False_VT_Alarms_ML_FA.md](docs/papers_fa/02_Farayola_2025_Reducing_False_VT_Alarms_ML_FA.md) |
| 3 | [03_Papastathopoulos_2026_Physics_Informed_DL_VT.pdf](docs/papers/03_Papastathopoulos_2026_Physics_Informed_DL_VT.pdf) | [03_Papastathopoulos_2026_Physics_Informed_DL_VT_FA.md](docs/papers_fa/03_Papastathopoulos_2026_Physics_Informed_DL_VT_FA.md) |
| 4 | [04_Wu_2026_SL_S4Wave_TMLR.pdf](docs/papers/04_Wu_2026_SL_S4Wave_TMLR.pdf) | [04_Wu_2026_SL_S4Wave_TMLR_FA.md](docs/papers_fa/04_Wu_2026_SL_S4Wave_TMLR_FA.md) |

</details>

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 🚀 Quick Start

### 1. Install Dependencies

Requirements are declared in [requirements.txt](requirements.txt) (`numpy>=1.26`, `pandas>=2.1`, `scipy>=1.11`, `scikit-learn>=1.4`, `imbalanced-learn>=0.12`, `matplotlib>=3.8`, `seaborn>=0.13`, `wfdb>=4.1`, `pyyaml>=6.0`).

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Place Dataset (Git-Ignored)

Download [VTaC v1.1](https://physionet.org/content/vtac/1.1/) and extract it into `data/raw/` (raw waveform data and `data/processed/` are ignored via `.gitignore`).

### 3. Run the Full Pipeline

```bash
# Step 3: Extract 74 pre-alarm features from raw WFDB signals
# Verified flags: --raw-dir, --out, --limit (0 = all), --workers
python scripts/extract_features.py --raw-dir data/raw --out data/processed/vtac_features.csv

# Step 4: Train LR, RF, LR+SMOTE, RF+SMOTE on train & sweep thresholds on val (test locked)
python scripts/run_baselines.py

# Step 5: Run 2 x 1,000-iteration Entropy DT (CCP) on train+val (test locked)
# Verified flags: --n-iter, --workers, --out-dir, --max-alphas
python scripts/run_ccp_trees.py --n-iter 1000 --max-alphas 16 --out-dir outputs/ccp_tree

# Step 6: Unlock official test (n=482) once for the final 5-model comparison
python scripts/run_final_test.py
```

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 🗂️ Repository Structure

```text
ecg-vt-alarm-detection/
├── assets/readme/
│   ├── *.svg                 # 7 animated pure-SVG visuals (ICU hero, pipeline, metrics, trees)
│   └── charts/               # 10 curated matplotlib result plots displayed in this README
├── configs/                  # Reserved config directory (.gitkeep)
├── data/                     # Git-ignored local datasets (raw/, processed/, splits/)
├── docs/
│   ├── *_FA.md               # 5 beginner-friendly Persian step-by-step guides
│   ├── papers/               # 4 open-access reference PDFs
│   └── papers_fa/            # Persian guides & index for all 4 papers
├── notebooks/                # Reserved notebooks directory (.gitkeep)
├── outputs/                  # Git-ignored experiment outputs (baselines/, ccp_tree/, final_test/)
├── scripts/
│   ├── extract_features.py   # Parallel WFDB signal -> 5,037 x 78 feature CSV
│   ├── run_baselines.py      # Step 4: LR, RF, threshold sweep, SMOTE (train/val only)
│   ├── run_ccp_trees.py      # Step 5: 1,000-iter Entropy DT + CCP pruning (train+val only)
│   └── run_final_test.py     # Step 6: Final single-unlock official test comparison
├── src/
│   ├── __init__.py
│   ├── evaluation.py         # Manual TP/TN/FP/FN metrics, threshold sweep, ROC/AUC
│   └── plotting.py           # Confusion matrices, ROC, tradeoff & SMOTE plotting helpers
├── .gitignore                # Ignores raw/processed data, outputs, archives & private audio
├── requirements.txt          # Python package constraints
└── README.md
```

## 🤖 AI-Agent Navigation Guide

- **Core evaluation & plotting abstractions:** [src/evaluation.py](src/evaluation.py) (explicit `ConfusionElements` + manual `Accuracy`/`Sensitivity`/`Specificity`/`Precision`/`F1`/`FPR`, `sweep_thresholds`, `select_high_sensitivity_threshold`, `compute_roc_summary`) and [src/plotting.py](src/plotting.py).
- **Pipeline entrypoints (in execution order):** [scripts/extract_features.py](scripts/extract_features.py) → [scripts/run_baselines.py](scripts/run_baselines.py) → [scripts/run_ccp_trees.py](scripts/run_ccp_trees.py) → [scripts/run_final_test.py](scripts/run_final_test.py).
- **Leakage invariants to preserve:** Never read waveform data past `t = 300 s`; never share `record` (patient ID) across `train`/`val`/`test`; fit `SimpleImputer`, `StandardScaler`, and `SMOTE` strictly on `train`; tune thresholds and `ccp_alpha` strictly on `val` before touching `test`.
- **Privacy & Git hygiene:** Raw/processed data (`data/raw/*`, `data/processed/*`), experiment artifacts (`outputs/*`), archives (`*.zip`), and private recordings (`*.m4a`, `*.mp3`, `*.wav`, `private/`) are excluded by `.gitignore`. Never stage them.
- **Fast smoke check:** Run `python scripts/extract_features.py --limit 10` (requires `data/raw/`) or verify `src/evaluation.py` formulas against `outputs/final_test/test_summary.csv` when modifying metrics.

## 📌 Project Status

- [x] Repository setup, `.gitignore` privacy hardening & manual evaluation/plotting utilities
- [x] 4 open-access VTaC papers & Persian guides (`docs/papers/`, `docs/papers_fa/`)
- [x] Pre-alarm feature extraction (`5,037 × 78`, `0` errors, `15.28 s`) & Persian guide
- [x] Course baselines (`LR`, `RF`), threshold sweep (`0.05–0.95`), `ROC/AUC`, and `SMOTE` (`val`)
- [x] 2 × 1,000-iteration Entropy DT (`CCP` pruning) with holdout vs. bootstrap & Level 1–3 histograms
- [x] Final fair single-unlock evaluation across all 5 models on official `test` (`n = 482`)

---

<p align="center">
  <img src="assets/readme/footer-wave.svg" alt="Animated ECG Footer Wave" width="100%"/>
</p>
