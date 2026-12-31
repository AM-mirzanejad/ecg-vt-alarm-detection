<div align="center">

<!-- Animated Live ICU Monitor Hero Banner -->
<img src="assets/readme/hero-ecg-banner.svg" alt="ECG VT Alarm Detection — Animated ICU Monitor Banner" width="100%"/>

<br/><br/>

<!-- Language Switcher & Verified Status Badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Language-English_(Active)-10f5a0?style=for-the-badge&labelColor=0a1120" alt="English Active"/>
  <a href="docs/README.fa.md"><img src="https://img.shields.io/badge/%D8%B2%D8%A8%D8%A7%D9%86-%D9%81%D8%A7%D8%B1%D8%B3%DB%8C_(%DA%A9%D9%84%DB%8C%DA%A9)-22d3ee?style=for-the-badge&labelColor=0a1120" alt="نسخه فارسی"/></a>
  <img src="https://img.shields.io/badge/Test_AUC-0.899_(RF%2BSMOTE)-10f5a0?style=for-the-badge&labelColor=0a1120" alt="Test AUC 0.899"/>
  <img src="https://img.shields.io/badge/Clinical_Sens-92.0%25_(thr%3D0.25)-ff4d6d?style=for-the-badge&labelColor=0a1120" alt="Clinical Sensitivity 92.0%"/>
  <img src="https://img.shields.io/badge/Data_Leakage-ZERO-fbbf24?style=for-the-badge&labelColor=0a1120" alt="Zero Data Leakage"/>
</p>

<p align="center">
  <a href="https://physionet.org/content/vtac/1.1/"><img src="https://img.shields.io/badge/Dataset-PhysioNet_VTaC_v1.1-22d3ee?style=flat-square&labelColor=0a1120" alt="Dataset VTaC v1.1"/></a>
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
  <a href="#-animated-pipeline--architecture"><b>⚡ Pipeline</b></a> •
  <a href="#-dataset--zero-leakage-split"><b>🫀 Dataset</b></a> •
  <a href="#-1000-iteration-ccp-decision-trees"><b>🌳 CCP Trees</b></a> •
  <a href="#-visual-gallery"><b>📈 Charts</b></a> •
  <a href="#-persian-documentation-hub"><b>📚 Docs</b></a> •
  <a href="#-quick-start"><b>🚀 Quick Start</b></a> •
  <a href="#-ai-agent-navigation-guide"><b>🤖 AI Map</b></a> •
  <a href="#-نسخه-فارسی"><b>🇮🇷 فارسی</b></a>
</p>

</div>

> **Clinical Problem:** Roughly **71.4%** (`3,596 / 5,037`) of Ventricular Tachycardia (`VT`) monitor alarms in ICUs are **false alarms**, fueling alarm fatigue among clinicians. This reproducible pipeline uses strictly **pre-alarm (`t ≤ 300 s`)** physiological waveforms (`II`, `V`, `PLETH`, `ABP`) to separate **True VT (`1`)** from **False VT (`0`)** — with **zero patient overlap** across splits and a **single-unlock official test audit**.

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 📊 Final Test Results

<p align="center">
  <img src="assets/readme/metrics-showcase.svg" alt="Animated Official Test Set Scoreboard" width="100%"/>
</p>

All five models were evaluated **once** on the untouched official **VTaC v1.1 `test` split (`n = 482` events, `226` patients, `137` True VT, `345` False VT)**. Imputers, scalers, and `SMOTE` were fit strictly on `train` (`4,060`); high-sensitivity thresholds and `ccp_alpha` (`0.003341`, depth `10`, `33` leaves) were tuned strictly on `val` (`495`).

### Default Operating Threshold (`0.50`)

<table>
  <thead>
    <tr>
      <th align="left">Model</th>
      <th align="center">AUC</th>
      <th align="center">Accuracy</th>
      <th align="center">Sensitivity</th>
      <th align="center">Specificity</th>
      <th align="center">F1 / Prec</th>
      <th align="center">2×2 Counts</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><b>RF + SMOTE ★</b></td>
      <td align="center"><b>0.8992</b></td>
      <td align="center"><b>84.9%</b><br/><sub>409/482</sub></td>
      <td align="center">68.6%<br/><sub>94/137</sub></td>
      <td align="center">91.3%<br/><sub>315/345</sub></td>
      <td align="center"><b>0.720</b><br/><sub>P: 75.8%</sub></td>
      <td align="center"><sub>TP 94 · TN 315<br/>FP 30 · FN 43</sub></td>
    </tr>
    <tr>
      <td align="left"><code>RF</code></td>
      <td align="center">0.8920</td>
      <td align="center">82.4%<br/><sub>397/482</sub></td>
      <td align="center">48.9%<br/><sub>67/137</sub></td>
      <td align="center"><b>95.7%</b><br/><sub>330/345</sub></td>
      <td align="center">0.612<br/><sub>P: 81.7%</sub></td>
      <td align="center"><sub>TP 67 · TN 330<br/>FP 15 · FN 70</sub></td>
    </tr>
    <tr>
      <td align="left"><code>LR</code></td>
      <td align="center">0.8255</td>
      <td align="center">77.4%<br/><sub>373/482</sub></td>
      <td align="center">43.1%<br/><sub>59/137</sub></td>
      <td align="center">91.0%<br/><sub>314/345</sub></td>
      <td align="center">0.520<br/><sub>P: 65.6%</sub></td>
      <td align="center"><sub>TP 59 · TN 314<br/>FP 31 · FN 78</sub></td>
    </tr>
    <tr>
      <td align="left"><code>LR + SMOTE</code></td>
      <td align="center">0.8175</td>
      <td align="center">74.3%<br/><sub>358/482</sub></td>
      <td align="center"><b>79.6%</b><br/><sub>109/137</sub></td>
      <td align="center">72.2%<br/><sub>249/345</sub></td>
      <td align="center">0.637<br/><sub>P: 53.2%</sub></td>
      <td align="center"><sub>TP 109 · TN 249<br/>FP 96 · FN 28</sub></td>
    </tr>
    <tr>
      <td align="left"><code>Entropy DT (CCP)</code></td>
      <td align="center">0.7162</td>
      <td align="center">73.9%<br/><sub>356/482</sub></td>
      <td align="center">52.6%<br/><sub>72/137</sub></td>
      <td align="center">82.3%<br/><sub>284/345</sub></td>
      <td align="center">0.533<br/><sub>P: 54.1%</sub></td>
      <td align="center"><sub>TP 72 · TN 284<br/>FP 61 · FN 65</sub></td>
    </tr>
  </tbody>
</table>

### Clinical Safety Mode (`val`-Selected Thresholds, target `Sens ≥ 0.90` on `val`)

<table>
  <thead>
    <tr>
      <th align="left">Model (<code>val</code> thr)</th>
      <th align="center">AUC</th>
      <th align="center">Accuracy</th>
      <th align="center">Sensitivity</th>
      <th align="center">Specificity</th>
      <th align="center">F1 / Prec</th>
      <th align="center">2×2 Counts</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><b>RF ★</b><br/><sub>thr = 0.25</sub></td>
      <td align="center">0.8920</td>
      <td align="center"><b>72.6%</b><br/><sub>350/482</sub></td>
      <td align="center">92.0%<br/><sub>126/137</sub></td>
      <td align="center"><b>64.9%</b><br/><sub>224/345</sub></td>
      <td align="center"><b>0.656</b><br/><sub>P: 51.0%</sub></td>
      <td align="center"><sub>TP 126 · TN 224<br/>FP 121 · FN 11</sub></td>
    </tr>
    <tr>
      <td align="left"><code>RF + SMOTE</code><br/><sub>thr = 0.30</sub></td>
      <td align="center"><b>0.8992</b></td>
      <td align="center">71.6%<br/><sub>345/482</sub></td>
      <td align="center">91.2%<br/><sub>125/137</sub></td>
      <td align="center">63.8%<br/><sub>220/345</sub></td>
      <td align="center">0.646<br/><sub>P: 50.0%</sub></td>
      <td align="center"><sub>TP 125 · TN 220<br/>FP 125 · FN 12</sub></td>
    </tr>
    <tr>
      <td align="left"><code>LR + SMOTE</code><br/><sub>thr = 0.30</sub></td>
      <td align="center">0.8175</td>
      <td align="center">60.4%<br/><sub>291/482</sub></td>
      <td align="center">92.7%<br/><sub>127/137</sub></td>
      <td align="center">47.5%<br/><sub>164/345</sub></td>
      <td align="center">0.571<br/><sub>P: 41.2%</sub></td>
      <td align="center"><sub>TP 127 · TN 164<br/>FP 181 · FN 10</sub></td>
    </tr>
    <tr>
      <td align="left"><code>LR</code><br/><sub>thr = 0.15</sub></td>
      <td align="center">0.8255</td>
      <td align="center">58.9%<br/><sub>284/482</sub></td>
      <td align="center"><b>96.4%</b><br/><sub>132/137</sub></td>
      <td align="center">44.1%<br/><sub>152/345</sub></td>
      <td align="center">0.571<br/><sub>P: 40.6%</sub></td>
      <td align="center"><sub>TP 132 · TN 152<br/>FP 193 · FN 5</sub></td>
    </tr>
    <tr>
      <td align="left"><code>Entropy DT (CCP)</code><br/><sub>thr = 0.10</sub></td>
      <td align="center">0.7162</td>
      <td align="center">51.5%<br/><sub>248/482</sub></td>
      <td align="center">80.3%<br/><sub>110/137</sub></td>
      <td align="center">40.0%<br/><sub>138/345</sub></td>
      <td align="center">0.485<br/><sub>P: 34.7%</sub></td>
      <td align="center"><sub>TP 110 · TN 138<br/>FP 207 · FN 27</sub></td>
    </tr>
  </tbody>
</table>

<details>
<summary><b>🔎 Expand: Validation Split Results (`val`, `n = 495`) & Real `test` Event Case Studies</b></summary>

#### Validation Set (`val`: `495` events, `141` True VT, `354` False VT)

<table>
  <thead>
    <tr>
      <th align="left">Model (Mode)</th>
      <th align="center">Thr</th>
      <th align="center">AUC</th>
      <th align="center">Accuracy</th>
      <th align="center">Sensitivity</th>
      <th align="center">Specificity</th>
      <th align="center">F1</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left"><code>LR</code> <sub>default</sub></td><td align="center">0.50</td><td align="center">0.771</td><td align="center">76.8%<br/><sub>380/495</sub></td><td align="center">36.9%<br/><sub>52/141</sub></td><td align="center">92.7%<br/><sub>328/354</sub></td><td align="center">0.475</td></tr>
    <tr><td align="left"><code>LR</code> <sub>high_sens</sub></td><td align="center">0.15</td><td align="center">0.771</td><td align="center">57.8%<br/><sub>286/495</sub></td><td align="center">90.1%<br/><sub>127/141</sub></td><td align="center">44.9%<br/><sub>159/354</sub></td><td align="center">0.549</td></tr>
    <tr><td align="left"><b>RF</b> <sub>default</sub></td><td align="center">0.50</td><td align="center"><b>0.882</b></td><td align="center"><b>83.6%</b><br/><sub>414/495</sub></td><td align="center">51.8%<br/><sub>73/141</sub></td><td align="center"><b>96.3%</b><br/><sub>341/354</sub></td><td align="center">0.643</td></tr>
    <tr><td align="left"><b>RF</b> <sub>high_sens</sub></td><td align="center">0.25</td><td align="center"><b>0.882</b></td><td align="center">73.5%<br/><sub>364/495</sub></td><td align="center"><b>90.8%</b><br/><sub>128/141</sub></td><td align="center">66.7%<br/><sub>236/354</sub></td><td align="center"><b>0.661</b></td></tr>
    <tr><td align="left"><code>LR + SMOTE</code> <sub>default</sub></td><td align="center">0.50</td><td align="center">0.773</td><td align="center">73.1%<br/><sub>362/495</sub></td><td align="center">73.0%<br/><sub>103/141</sub></td><td align="center">73.2%<br/><sub>259/354</sub></td><td align="center">0.608</td></tr>
    <tr><td align="left"><code>LR + SMOTE</code> <sub>high_sens</sub></td><td align="center">0.30</td><td align="center">0.773</td><td align="center">59.2%<br/><sub>293/495</sub></td><td align="center">90.1%<br/><sub>127/141</sub></td><td align="center">46.9%<br/><sub>166/354</sub></td><td align="center">0.557</td></tr>
    <tr><td align="left"><code>RF + SMOTE</code> <sub>default</sub></td><td align="center">0.50</td><td align="center">0.865</td><td align="center">80.4%<br/><sub>398/495</sub></td><td align="center">63.8%<br/><sub>90/141</sub></td><td align="center">87.0%<br/><sub>308/354</sub></td><td align="center">0.650</td></tr>
    <tr><td align="left"><code>RF + SMOTE</code> <sub>high_sens</sub></td><td align="center">0.30</td><td align="center">0.865</td><td align="center">72.9%<br/><sub>361/495</sub></td><td align="center">90.1%<br/><sub>127/141</sub></td><td align="center">66.1%<br/><sub>234/354</sub></td><td align="center">0.655</td></tr>
  </tbody>
</table>

#### Three Concrete Official `test` Predictions (from [FINAL_TEST_COMPARISON_FA.md](docs/FINAL_TEST_COMPARISON_FA.md))

<table>
  <thead>
    <tr>
      <th align="left">Event</th>
      <th align="center">Label</th>
      <th align="center">LR / RF</th>
      <th align="center">LR+SM / RF+SM</th>
      <th align="center">DT (CCP)</th>
      <th align="left">Takeaway</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><code>105bad_0007</code></td>
      <td align="center"><b>True VT (1)</b></td>
      <td align="center">0.553 / 0.587</td>
      <td align="center">0.774 / <b>0.930</b></td>
      <td align="center">0.241</td>
      <td align="left">Ensemble beats single pruned tree</td>
    </tr>
    <tr>
      <td align="left"><code>195fb9_0053</code></td>
      <td align="center"><b>False VT (0)</b></td>
      <td align="center">0.073 / 0.047</td>
      <td align="center">0.132 / 0.067</td>
      <td align="center">0.024</td>
      <td align="left">All 5 models suppress noise</td>
    </tr>
    <tr>
      <td align="left"><code>0613e6_0314</code></td>
      <td align="center"><b>True VT (1)</b></td>
      <td align="center">0.302 / 0.360</td>
      <td align="center">0.507 / 0.380</td>
      <td align="center">0.571</td>
      <td align="left">Saved by <code>val</code> safety thresholds</td>
    </tr>
  </tbody>
</table>

</details>

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## ⚡ Animated Pipeline & Architecture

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

<table>
  <thead>
    <tr>
      <th align="left">Metric</th>
      <th align="center"><code>without_replacement</code><br/><sub>mean ± 1.96×std</sub></th>
      <th align="center"><code>with_replacement</code><br/><sub>mean ± 1.96×std</sub></th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left"><b>AUC</b></td><td align="center"><b>0.7331 ± 0.0805</b></td><td align="center">0.6953 ± 0.1347</td></tr>
    <tr><td align="left"><b>Accuracy</b></td><td align="center"><b>0.7413 ± 0.0408</b></td><td align="center">0.7302 ± 0.0325</td></tr>
    <tr><td align="left"><b>Sensitivity</b></td><td align="center"><b>0.4593 ± 0.1877</b></td><td align="center">0.4015 ± 0.2979</td></tr>
    <tr><td align="left"><b>Specificity</b></td><td align="center">0.8549 ± 0.0765</td><td align="center"><b>0.8630 ± 0.1147</b></td></tr>
    <tr><td align="left"><b>Precision</b></td><td align="center"><b>0.5528 ± 0.1678</b></td><td align="center">0.4919 ± 0.3258</td></tr>
    <tr><td align="left"><b>F1-score</b></td><td align="center"><b>0.4968 ± 0.1584</b></td><td align="center">0.4364 ± 0.2957</td></tr>
    <tr><td align="left"><code>best_alpha</code></td><td align="center">0.0051 ± 0.0113</td><td align="center">0.0110 ± 0.0266</td></tr>
    <tr><td align="left">Depth / Leaves (mean)</td><td align="center">11.00 / 47.79</td><td align="center">9.21 / 34.82</td></tr>
  </tbody>
</table>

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

## 📚 Persian Documentation Hub

All steps are documented from zero to hero in plain, beginner-friendly Persian with verified numbers and real dataset examples (see also the standalone RTL page [docs/README.fa.md](docs/README.fa.md)):

<table>
  <thead>
    <tr>
      <th align="left">Step</th>
      <th align="left">Persian Guide</th>
      <th align="left">What It Covers</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left"><b>Dataset</b></td><td align="left"><a href="docs/DATASET_GUIDE_FA.md">DATASET_GUIDE_FA.md</a></td><td align="left"><code>VTaC v1.1</code> structure, splits, labels &amp; waveform files</td></tr>
    <tr><td align="left"><b>Feature Extraction</b></td><td align="left"><a href="docs/FEATURE_EXTRACTION_GUIDE_FA.md">FEATURE_EXTRACTION_GUIDE_FA.md</a></td><td align="left">All <code>78</code> columns, DSP pipeline &amp; 3 real examples</td></tr>
    <tr><td align="left"><b>Baselines &amp; SMOTE</b></td><td align="left"><a href="docs/BASELINES_AND_SMOTE_GUIDE_FA.md">BASELINES_AND_SMOTE_GUIDE_FA.md</a></td><td align="left"><code>LR</code>, <code>RF</code>, manual metrics, sweep, <code>SMOTE</code> &amp; 3 <code>val</code> cases</td></tr>
    <tr><td align="left"><b>1,000× CCP Trees</b></td><td align="left"><a href="docs/CCP_TREE_1000_GUIDE_FA.md">CCP_TREE_1000_GUIDE_FA.md</a></td><td align="left">Holdout vs. bootstrap, <code>std</code> vs. variance, Level 1–3 histograms</td></tr>
    <tr><td align="left"><b>Final Test Audit</b></td><td align="left"><a href="docs/FINAL_TEST_COMPARISON_FA.md">FINAL_TEST_COMPARISON_FA.md</a></td><td align="left">Locked <code>test</code> comparison across 5 models &amp; 3 real cases</td></tr>
    <tr><td align="left"><b>Papers Index</b></td><td align="left"><a href="docs/papers_fa/README.md">docs/papers_fa/README.md</a></td><td align="left">Guided index for the 4 reference papers &amp; translations</td></tr>
  </tbody>
</table>

<details>
<summary><b>📄 Reference Papers & Persian Translations (4 Open-Access Papers)</b></summary>

<table>
  <thead>
    <tr>
      <th align="center">#</th>
      <th align="left">Original PDF</th>
      <th align="left">Persian Guide</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="left"><a href="docs/papers/01_Lehman_2023_VTaC_NeurIPS.pdf">01_Lehman_2023_VTaC_NeurIPS.pdf</a></td><td align="left"><a href="docs/papers_fa/01_Lehman_2023_VTaC_NeurIPS_FA.md">01_Lehman_2023_VTaC_NeurIPS_FA.md</a></td></tr>
    <tr><td align="center">2</td><td align="left"><a href="docs/papers/02_Farayola_2025_Reducing_False_VT_Alarms_ML.pdf">02_Farayola_2025_Reducing_False_VT_Alarms_ML.pdf</a></td><td align="left"><a href="docs/papers_fa/02_Farayola_2025_Reducing_False_VT_Alarms_ML_FA.md">02_Farayola_2025_Reducing_False_VT_Alarms_ML_FA.md</a></td></tr>
    <tr><td align="center">3</td><td align="left"><a href="docs/papers/03_Papastathopoulos_2026_Physics_Informed_DL_VT.pdf">03_Papastathopoulos_2026_Physics_Informed_DL_VT.pdf</a></td><td align="left"><a href="docs/papers_fa/03_Papastathopoulos_2026_Physics_Informed_DL_VT_FA.md">03_Papastathopoulos_2026_Physics_Informed_DL_VT_FA.md</a></td></tr>
    <tr><td align="center">4</td><td align="left"><a href="docs/papers/04_Wu_2026_SL_S4Wave_TMLR.pdf">04_Wu_2026_SL_S4Wave_TMLR.pdf</a></td><td align="left"><a href="docs/papers_fa/04_Wu_2026_SL_S4Wave_TMLR_FA.md">04_Wu_2026_SL_S4Wave_TMLR_FA.md</a></td></tr>
  </tbody>
</table>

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

## 📁 Repository Structure

```text
ecg-vt-alarm-detection/
├── assets/readme/
│   ├── *.svg                 # 7 animated pure-SVG visuals (ICU hero, pipeline, metrics, trees)
│   └── charts/               # 10 curated matplotlib result plots displayed in this README
├── configs/                  # Reserved config directory (.gitkeep)
├── data/                     # Git-ignored local datasets (raw/, processed/, splits/)
├── docs/
│   ├── README.fa.md          # Standalone RTL Persian README twin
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

<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 🇮🇷 نسخه فارسی

<details>
<summary><b>برای نمایش خلاصه فارسی کامل و راست‌چین اینجا کلیک کنید (Persian Version — Click to Expand)</b></summary>

<div dir="rtl">

### هدف پروژه به زبان ساده
حدود **۷۱.۴٪** (`3,596` از `5,037`) از آلارم‌های تاکی‌کاردی بطنی (`VT`) در بخش `ICU` **کاذب** هستند. این پروژه با بررسی سیگنال‌های **فقط قبل از ثانیه `300`** (`II`، `V`، `PLETH`، `ABP`) روی دیتاست رسمی **`VTaC v1.1`**، آلارم واقعی (`1`) را از کاذب (`0`) تشخیص می‌دهد — بدون هیچ بیمار مشترک بین `train` (`4,060`)، `val` (`495`) و `test` (`482`).

### خلاصه نتایج نهایی روی داده رسمی `test` (`n = 482`: `137` واقعی، `345` کاذب)

<table>
  <thead>
    <tr>
      <th align="right">مدل (آستانه)</th>
      <th align="center">AUC</th>
      <th align="center">دقت کل</th>
      <th align="center">حساسیت</th>
      <th align="center">ویژگی</th>
      <th align="center">F1</th>
      <th align="center">TP / TN / FP / FN</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right"><b>RF + SMOTE ★</b> <sub>(0.50)</sub></td><td align="center"><b>0.899</b></td><td align="center"><b>84.9%</b></td><td align="center">68.6%</td><td align="center">91.3%</td><td align="center"><b>0.720</b></td><td align="center"><sub>94 / 315 / 30 / 43</sub></td></tr>
    <tr><td align="right"><b>RF ایمنی بالینی ★</b> <sub>(0.25)</sub></td><td align="center">0.892</td><td align="center">72.6%</td><td align="center"><b>92.0%</b></td><td align="center">64.9%</td><td align="center">0.656</td><td align="center"><sub>126 / 224 / 121 / 11</sub></td></tr>
    <tr><td align="right"><code>RF</code> <sub>(0.50)</sub></td><td align="center">0.892</td><td align="center">82.4%</td><td align="center">48.9%</td><td align="center"><b>95.7%</b></td><td align="center">0.612</td><td align="center"><sub>67 / 330 / 15 / 70</sub></td></tr>
    <tr><td align="right"><code>LR</code> <sub>(0.15)</sub></td><td align="center">0.825</td><td align="center">58.9%</td><td align="center"><b>96.4%</b></td><td align="center">44.1%</td><td align="center">0.571</td><td align="center"><sub>132 / 152 / 193 / 5</sub></td></tr>
    <tr><td align="right"><code>LR + SMOTE</code> <sub>(0.50)</sub></td><td align="center">0.817</td><td align="center">74.3%</td><td align="center">79.6%</td><td align="center">72.2%</td><td align="center">0.637</td><td align="center"><sub>109 / 249 / 96 / 28</sub></td></tr>
    <tr><td align="right"><code>Entropy DT (CCP)</code> <sub>(0.50)</sub></td><td align="center">0.716</td><td align="center">73.9%</td><td align="center">52.6%</td><td align="center">82.3%</td><td align="center">0.533</td><td align="center"><sub>72 / 284 / 61 / 65</sub></td></tr>
  </tbody>
</table>

### نتایج کلیدی درخت تصمیم ۱٬۰۰۰ باره (`CCP`)
- روش **بدون جایگذاری** (`AUC = 0.7331 ± 0.0805`) پایدارتر و قوی‌تر از **با جایگذاری** (`AUC = 0.6953 ± 0.1347`) بود. *(مقدار `±` برابر `1.96 × std` است.)*
- مهم‌ترین ویژگی‌ها: سطح ۱ `II_alarm_dom_freq` (`80.3%`)، سطح ۲ `II_alarm_zcr` (`43.5%`) و `corr_II_PLETH_max` (`21.4%`)، سطح ۳ `II_alarm_kurt` (`33.8%`).

### صفحه مستقل و کامل فارسی
برای مشاهده نسخه کامل و راست‌چین فارسی همراه با همه انیمیشن‌ها و لینک‌های راهنما، روی [docs/README.fa.md](docs/README.fa.md) کلیک کنید.

</div>

</details>

---

<p align="center">
  <img src="assets/readme/footer-wave.svg" alt="Animated ECG Footer Wave" width="100%"/>
</p>
