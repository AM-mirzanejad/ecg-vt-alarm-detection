<div align="center">

<!-- Animated Live ICU Monitor Hero Banner -->
<img src="assets/readme/hero-ecg-banner.svg" alt="ECG VT Alarm Detection — Animated ICU Monitor Banner" width="100%"/>

<br/>

<!-- Language Switcher & Verified Status Badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Language-English-10f5a0?style=for-the-badge&labelColor=0a1120" alt="English Active"/>
  <a href="docs/README.fa.md"><img src="assets/readme/badge-lang-fa.png" alt="نسخه فارسی" height="28"/></a>
  <a href="https://am-mirzanejad.github.io/ecg-vt-alarm-detection/"><img src="https://img.shields.io/badge/Live_Lab-Interactive_Demo-22d3ee?style=for-the-badge&labelColor=0a1120" alt="Open Live Interactive Workbench"/></a>
  <img src="https://img.shields.io/badge/Test_AUC-0.899-10f5a0?style=for-the-badge&labelColor=0a1120" alt="Test AUC 0.899"/>
  <img src="https://img.shields.io/badge/Clinical_Sens-92.0%25-ff4d6d?style=for-the-badge&labelColor=0a1120" alt="Clinical Sensitivity 92.0%"/>
  <img src="https://img.shields.io/badge/Leakage-ZERO-fbbf24?style=for-the-badge&labelColor=0a1120" alt="Zero Data Leakage"/>
</p>

<p align="center">
  <a href="https://physionet.org/content/vtac/1.1/"><img src="https://img.shields.io/badge/Dataset-PhysioNet_VTaC_v1.1-22d3ee?style=flat-square&labelColor=0a1120" alt="Dataset VTaC v1.1"/></a>
  <img src="https://img.shields.io/badge/Python-3.14-3776ab?style=flat-square&logo=python&logoColor=white&labelColor=0a1120" alt="Python"/>
  <img src="https://img.shields.io/badge/scikit--learn-1.10-f7931e?style=flat-square&logo=scikitlearn&logoColor=white&labelColor=0a1120" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/imbalanced--learn-0.14-10b981?style=flat-square&labelColor=0a1120" alt="imbalanced-learn"/>
  <img src="https://img.shields.io/badge/wfdb-7.2-22d3ee?style=flat-square&labelColor=0a1120" alt="wfdb"/>
  <img src="https://img.shields.io/badge/SciPy-1.18-60a5fa?style=flat-square&logo=scipy&logoColor=white&labelColor=0a1120" alt="SciPy"/>
  <a href="https://github.com/AM-mirzanejad/ecg-vt-alarm-detection/actions/workflows/ci.yml"><img src="https://github.com/AM-mirzanejad/ecg-vt-alarm-detection/actions/workflows/ci.yml/badge.svg" alt="CI Status"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Code_License-MIT-a78bfa?style=flat-square&labelColor=0a1120" alt="MIT Code License"/></a>
  <img src="https://img.shields.io/badge/VTaC_Data-CC_BY--SA_4.0-64748b?style=flat-square&labelColor=0a1120" alt="Dataset License CC BY-SA 4.0"/>
</p>

<!-- Quick Jump Navigation -->
<p align="center">
  <a href="https://am-mirzanejad.github.io/ecg-vt-alarm-detection/"><b>🖥️ Live Lab</b></a> &nbsp;·&nbsp;
  <a href="https://am-mirzanejad.github.io/ecg-vt-alarm-detection/presentation.html"><b>🎤 Slides (FA)</b></a> &nbsp;·&nbsp;
  <a href="#-final-test-results"><b>📊 Results</b></a> &nbsp;·&nbsp;
  <a href="#-animated-pipeline--architecture"><b>⚡ Pipeline</b></a> &nbsp;·&nbsp;
  <a href="#-dataset--zero-leakage-split"><b>🫀 Dataset</b></a> &nbsp;·&nbsp;
  <a href="#-1000-iteration-ccp-decision-trees"><b>🌳 CCP Trees</b></a> &nbsp;·&nbsp;
  <a href="#-visual-gallery"><b>📈 Charts</b></a> &nbsp;·&nbsp;
  <a href="#-persian-documentation-hub"><b>📚 Docs</b></a> &nbsp;·&nbsp;
  <a href="#-quick-start"><b>🚀 Quick Start</b></a> &nbsp;·&nbsp;
  <a href="#-ai-agent-navigation-guide"><b>🤖 AI Map</b></a> &nbsp;·&nbsp;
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

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="22%">Model</th>
      <th align="center" width="10%">AUC</th>
      <th align="center" width="13%">Accuracy</th>
      <th align="center" width="13%">Sensitivity</th>
      <th align="center" width="13%">Specificity</th>
      <th align="center" width="12%">F1 / Prec</th>
      <th align="center" width="17%">2×2 Counts</th>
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

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="22%">Model (<code>val</code> thr)</th>
      <th align="center" width="10%">AUC</th>
      <th align="center" width="13%">Accuracy</th>
      <th align="center" width="13%">Sensitivity</th>
      <th align="center" width="13%">Specificity</th>
      <th align="center" width="12%">F1 / Prec</th>
      <th align="center" width="17%">2×2 Counts</th>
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
<summary><b>🔎 Expand: Validation Split Results (<code>val</code>, <code>n = 495</code>) &amp; Real <code>test</code> Event Case Studies</b></summary>

<br/>

#### Validation Set (`val`: `495` events, `141` True VT, `354` False VT)

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="24%">Model (Mode)</th>
      <th align="center" width="10%">Thr</th>
      <th align="center" width="10%">AUC</th>
      <th align="center" width="14%">Accuracy</th>
      <th align="center" width="15%">Sensitivity</th>
      <th align="center" width="15%">Specificity</th>
      <th align="center" width="12%">F1</th>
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

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="16%">Event</th>
      <th align="center" width="13%">Label</th>
      <th align="center" width="16%">LR / RF</th>
      <th align="center" width="17%">LR+SM / RF+SM</th>
      <th align="center" width="11%">DT (CCP)</th>
      <th align="left" width="27%">Takeaway</th>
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

<br/>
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

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="34%">Metric</th>
      <th align="center" width="33%"><code>without_replacement</code><br/><sub>mean ± 1.96×std</sub></th>
      <th align="center" width="33%"><code>with_replacement</code><br/><sub>mean ± 1.96×std</sub></th>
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
<summary><b>🏆 Official Test Set: ROC Curves &amp; 5-Model Comparison (<code>n = 482</code>)</b></summary>
<br/>
<table width="100%">
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/charts/roc_comparison_test.png" width="100%" alt="ROC Curves on Locked Official Test Set"/><br/>
      <sub><b>ROC Curves</b> — locked official <code>test</code> split (<code>n = 482</code>)</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/charts/model_comparison_bars.png" width="100%" alt="Grouped Bar Comparison on Official Test Set"/><br/>
      <sub><b>5-Model Metric Comparison</b> — default vs. clinical safety</sub>
    </td>
  </tr>
</table>
</details>

<details>
<summary><b>🧩 Confusion Matrices: Default (<code>0.50</code>) vs. Clinical Safety (<code>val</code>-Selected)</b></summary>
<br/>
<p align="center"><b>Default Threshold (<code>0.50</code>)</b></p>
<p align="center"><img src="assets/readme/charts/confusion_matrices_default.png" width="100%" alt="Official Test Confusion Matrices Default"/></p>
<p align="center"><b>High-Sensitivity Thresholds (tuned strictly on <code>val</code>)</b></p>
<p align="center"><img src="assets/readme/charts/confusion_matrices_high_sens.png" width="100%" alt="Official Test Confusion Matrices High Sensitivity"/></p>
</details>

<details>
<summary><b>🌳 1,000-Iteration CCP Trees: Confidence Intervals &amp; Level 1–3 Histograms</b></summary>
<br/>
<p align="center"><img src="assets/readme/charts/sampling_comparison_ci.png" width="92%" alt="Sampling Comparison CI"/></p>
<table width="100%">
  <tr>
    <td align="center" width="33%">
      <img src="assets/readme/charts/hist_level1_without_replacement.png" width="100%" alt="Level 1 Root Features"/><br/>
      <sub><b>Level 1</b> — Root splits</sub>
    </td>
    <td align="center" width="34%">
      <img src="assets/readme/charts/hist_level2_without_replacement.png" width="100%" alt="Level 2 Sub-root Features"/><br/>
      <sub><b>Level 2</b> — Sub-root splits</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/readme/charts/hist_level3_without_replacement.png" width="100%" alt="Level 3 Deep Features"/><br/>
      <sub><b>Level 3</b> — Deep splits</sub>
    </td>
  </tr>
</table>
</details>

<details>
<summary><b>⚖️ Validation Trade-offs: RF Threshold Sweep &amp; SMOTE Effect (<code>val</code>, <code>n = 495</code>)</b></summary>
<br/>
<table width="100%">
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/charts/threshold_tradeoffs_RF.png" width="100%" alt="RF Threshold Tradeoffs"/><br/>
      <sub><b>RF Threshold Sweep</b> — sensitivity vs. specificity on <code>val</code></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/charts/smote_comparison.png" width="100%" alt="SMOTE Comparison on Validation"/><br/>
      <sub><b>SMOTE Effect</b> — class-balance impact on <code>val</code></sub>
    </td>
  </tr>
</table>
</details>

<br/>
<img src="assets/readme/animated-divider.svg" alt="" width="100%"/>

## 📚 Persian Documentation Hub

All steps are documented from zero to hero in plain, beginner-friendly Persian with verified numbers and real dataset examples (see also the standalone RTL page [docs/README.fa.md](docs/README.fa.md)):

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="20%">Step</th>
      <th align="left" width="33%">Persian Guide</th>
      <th align="left" width="47%">What It Covers</th>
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
<summary><b>📄 Reference Papers &amp; Persian Translations (4 Open-Access Papers)</b></summary>
<br/>
<table width="100%">
  <thead>
    <tr>
      <th align="center" width="6%">#</th>
      <th align="left" width="47%">Original PDF</th>
      <th align="left" width="47%">Persian Guide</th>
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

<br/>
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
├── .github/
│   ├── ISSUE_TEMPLATE/       # Bug report & experiment YAML forms + quick links
│   ├── workflows/ci.yml      # Syntax, unit tests, SVG/YAML & privacy CI checks
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── dependabot.yml        # Weekly pip & GitHub Actions dependency updates
├── assets/readme/
│   ├── *.svg                 # 7 animated pure-SVG visuals (ICU hero, pipeline, metrics, trees)
│   └── charts/               # 10 curated matplotlib result plots displayed in this README
├── configs/
│   └── experiment.yaml       # Reference snapshot of verified pipeline parameters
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
├── tests/
│   └── test_evaluation.py    # Zero-data unit tests for src/evaluation.py
├── .gitignore                # Ignores raw/processed data, outputs, archives & private audio
├── CHANGELOG.md              # Version history (v1.0.0)
├── CITATION.cff              # GitHub "Cite this repository" metadata (+ VTaC v1.1 ref)
├── CODE_OF_CONDUCT.md        # Contributor Covenant v2.1
├── CONTRIBUTING.md           # Zero-leakage, privacy & PR workflow guide
├── LICENSE                   # MIT License (code); VTaC v1.1 noted separately as CC BY-SA 4.0
├── SECURITY.md               # Vulnerability & sensitive data reporting policy
├── requirements.txt          # Python package constraints
└── README.md
```

---

## 🤖 AI-Agent Navigation Guide

- **Core evaluation & plotting abstractions:** [src/evaluation.py](src/evaluation.py) (explicit `ConfusionElements` + manual `Accuracy`/`Sensitivity`/`Specificity`/`Precision`/`F1`/`FPR`, `sweep_thresholds`, `select_high_sensitivity_threshold`, `compute_roc_summary`) and [src/plotting.py](src/plotting.py).
- **Pipeline entrypoints (in execution order):** [scripts/extract_features.py](scripts/extract_features.py) → [scripts/run_baselines.py](scripts/run_baselines.py) → [scripts/run_ccp_trees.py](scripts/run_ccp_trees.py) → [scripts/run_final_test.py](scripts/run_final_test.py).
- **Leakage invariants to preserve:** Never read waveform data past `t = 300 s`; never share `record` (patient ID) across `train`/`val`/`test`; fit `SimpleImputer`, `StandardScaler`, and `SMOTE` strictly on `train`; tune thresholds and `ccp_alpha` strictly on `val` before touching `test`.
- **Privacy & Git hygiene:** Raw/processed data (`data/raw/*`, `data/processed/*`), experiment artifacts (`outputs/*`), archives (`*.zip`), and private recordings (`*.m4a`, `*.mp3`, `*.wav`, `private/`) are excluded by `.gitignore`. Never stage them.
- **Fast smoke check:** Run `python -m unittest discover -s tests -v` (no dataset needed), or `python scripts/extract_features.py --limit 10` (requires `data/raw/`).

---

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
<summary dir="rtl"><b>برای نمایش خلاصه فارسی کامل و راست‌چین اینجا کلیک کنید</b> &nbsp;<sub>(Persian Version — Click to Expand)</sub></summary>

<br/>

<div dir="rtl">

<h3 dir="rtl">هدف پروژه به زبان ساده</h3>
<p dir="rtl">حدود <b>۷۱.۴٪</b> (۳٬۵۹۶ از ۵٬۰۳۷) از آلارم‌های «تاکی‌کاردی بطنی» (<span dir="ltr"><code>VT</code></span>) در بخش <span dir="ltr"><code>ICU</code></span> <b>کاذب</b> هستند. این پروژه با بررسی سیگنال‌های <b>فقط قبل از ثانیه ۳۰۰</b> (<span dir="ltr"><code>II</code></span>، <span dir="ltr"><code>V</code></span>، <span dir="ltr"><code>PLETH</code></span> و <span dir="ltr"><code>ABP</code></span>) روی دیتاست رسمی <span dir="ltr"><code>VTaC v1.1</code></span>، آلارم واقعی (<span dir="ltr"><code>1</code></span>) را از کاذب (<span dir="ltr"><code>0</code></span>) تشخیص می‌دهد، بدون هیچ بیمار مشترک بین <span dir="ltr"><code>train</code></span> (۴٬۰۶۰)، <span dir="ltr"><code>val</code></span> (۴۹۵) و <span dir="ltr"><code>test</code></span> (۴۸۲).</p>

<h3 dir="rtl">خلاصه نتایج نهایی روی داده رسمی <span dir="ltr"><code>test</code></span> (<span dir="ltr"><code>n = 482</code></span>: ۱۳۷ واقعی، ۳۴۵ کاذب)</h3>

<table dir="rtl" width="100%">
  <thead>
    <tr>
      <th align="right" width="23%">مدل (حالت)</th>
      <th align="center" width="10%">AUC</th>
      <th align="center" width="13%">دقت کل</th>
      <th align="center" width="13%">حساسیت</th>
      <th align="center" width="13%">ویژگی</th>
      <th align="center" width="11%">F1</th>
      <th align="center" width="17%">ماتریس ۲×۲</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="right"><span dir="ltr"><b>RF + SMOTE ★</b></span><br/><sub>پیش‌فرض · <span dir="ltr">0.50</span></sub></td>
      <td align="center"><span dir="ltr"><b>0.899</b></span></td>
      <td align="center"><span dir="ltr"><b>84.9%</b></span><br/><sub><span dir="ltr">409/482</span></sub></td>
      <td align="center"><span dir="ltr">68.6%</span><br/><sub><span dir="ltr">94/137</span></sub></td>
      <td align="center"><span dir="ltr">91.3%</span><br/><sub><span dir="ltr">315/345</span></sub></td>
      <td align="center"><span dir="ltr"><b>0.720</b></span><br/><sub><span dir="ltr">P: 75.8%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 94 · TN 315<br/>FP 30 · FN 43</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><b>RF ★</b></span><br/><sub>ایمنی · <span dir="ltr">0.25</span></sub></td>
      <td align="center"><span dir="ltr">0.892</span></td>
      <td align="center"><span dir="ltr">72.6%</span><br/><sub><span dir="ltr">350/482</span></sub></td>
      <td align="center"><span dir="ltr"><b>92.0%</b></span><br/><sub><span dir="ltr">126/137</span></sub></td>
      <td align="center"><span dir="ltr">64.9%</span><br/><sub><span dir="ltr">224/345</span></sub></td>
      <td align="center"><span dir="ltr">0.656</span><br/><sub><span dir="ltr">P: 51.0%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 126 · TN 224<br/>FP 121 · FN 11</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>RF</code></span><br/><sub>پیش‌فرض · <span dir="ltr">0.50</span></sub></td>
      <td align="center"><span dir="ltr">0.892</span></td>
      <td align="center"><span dir="ltr">82.4%</span><br/><sub><span dir="ltr">397/482</span></sub></td>
      <td align="center"><span dir="ltr">48.9%</span><br/><sub><span dir="ltr">67/137</span></sub></td>
      <td align="center"><span dir="ltr"><b>95.7%</b></span><br/><sub><span dir="ltr">330/345</span></sub></td>
      <td align="center"><span dir="ltr">0.612</span><br/><sub><span dir="ltr">P: 81.7%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 67 · TN 330<br/>FP 15 · FN 70</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>LR</code></span><br/><sub>ایمنی · <span dir="ltr">0.15</span></sub></td>
      <td align="center"><span dir="ltr">0.825</span></td>
      <td align="center"><span dir="ltr">58.9%</span><br/><sub><span dir="ltr">284/482</span></sub></td>
      <td align="center"><span dir="ltr"><b>96.4%</b></span><br/><sub><span dir="ltr">132/137</span></sub></td>
      <td align="center"><span dir="ltr">44.1%</span><br/><sub><span dir="ltr">152/345</span></sub></td>
      <td align="center"><span dir="ltr">0.571</span><br/><sub><span dir="ltr">P: 40.6%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 132 · TN 152<br/>FP 193 · FN 5</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>LR + SMOTE</code></span><br/><sub>پیش‌فرض · <span dir="ltr">0.50</span></sub></td>
      <td align="center"><span dir="ltr">0.817</span></td>
      <td align="center"><span dir="ltr">74.3%</span><br/><sub><span dir="ltr">358/482</span></sub></td>
      <td align="center"><span dir="ltr">79.6%</span><br/><sub><span dir="ltr">109/137</span></sub></td>
      <td align="center"><span dir="ltr">72.2%</span><br/><sub><span dir="ltr">249/345</span></sub></td>
      <td align="center"><span dir="ltr">0.637</span><br/><sub><span dir="ltr">P: 53.2%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 109 · TN 249<br/>FP 96 · FN 28</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>Entropy DT (CCP)</code></span><br/><sub>پیش‌فرض · <span dir="ltr">0.50</span></sub></td>
      <td align="center"><span dir="ltr">0.716</span></td>
      <td align="center"><span dir="ltr">73.9%</span><br/><sub><span dir="ltr">356/482</span></sub></td>
      <td align="center"><span dir="ltr">52.6%</span><br/><sub><span dir="ltr">72/137</span></sub></td>
      <td align="center"><span dir="ltr">82.3%</span><br/><sub><span dir="ltr">284/345</span></sub></td>
      <td align="center"><span dir="ltr">0.533</span><br/><sub><span dir="ltr">P: 54.1%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 72 · TN 284<br/>FP 61 · FN 65</span></sub></td>
    </tr>
  </tbody>
</table>

<h3 dir="rtl">نتایج کلیدی درخت تصمیم ۱٬۰۰۰ باره (<span dir="ltr"><code>CCP</code></span>)</h3>
<ul dir="rtl">
  <li>روش <b>بدون جایگذاری</b> (<span dir="ltr"><code>AUC = 0.7331 ± 0.0805</code></span>) پایدارتر و قوی‌تر از روش <b>با جایگذاری</b> (<span dir="ltr"><code>AUC = 0.6953 ± 0.1347</code></span>) بود. <i>(مقدار <span dir="ltr"><code>±</code></span> برابر <span dir="ltr"><code>1.96 × std</code></span> است.)</i></li>
  <li>مهم‌ترین ویژگی‌ها: سطح ۱ <span dir="ltr"><code>II_alarm_dom_freq</code></span> (۸۰.۳٪)، سطح ۲ <span dir="ltr"><code>II_alarm_zcr</code></span> (۴۳.۵٪) و <span dir="ltr"><code>corr_II_PLETH_max</code></span> (۲۱.۴٪)، و سطح ۳ <span dir="ltr"><code>II_alarm_kurt</code></span> (۳۳.۸٪).</li>
</ul>

<h3 dir="rtl">صفحه مستقل و کامل فارسی</h3>
<p dir="rtl">برای مشاهده نسخه کامل و راست‌چین فارسی همراه با همه انیمیشن‌ها، نمودارها و لینک‌های راهنما، روی <a href="docs/README.fa.md"><span dir="ltr"><code>docs/README.fa.md</code></span></a> کلیک کنید.</p>

</div>

</details>

<br/>
<p align="center">
  <img src="assets/readme/footer-wave.svg" alt="Animated ECG Footer Wave" width="100%"/>
</p>
