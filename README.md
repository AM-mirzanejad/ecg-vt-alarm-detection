# ECG VT Alarm Detection

Research repository for ventricular tachycardia (VT) false alarm reduction and alarm classification using ECG/ICU waveform datasets, starting with **VTaC** (PhysioNet).

## Dataset

- **Primary dataset:** [VTaC: A Benchmark Dataset of Ventricular Tachycardia Alarms from ICU Monitors v1.0](https://physionet.org/content/vtac/1.0/) (PhysioNet, Open Access, `CC BY-SA 4.0`).
- **Note:** Raw waveform files are excluded from Git via `.gitignore`. Place downloaded files locally under `data/raw/`.

## Repository Structure

```text
ecg-vt-alarm-detection/
├── configs/        # Experiment and preprocessing configs
├── data/
│   ├── raw/        # Original downloaded dataset (git-ignored)
│   ├── processed/  # Cleaned/resampled signals and features (git-ignored)
│   └── splits/     # Train/validation/test split manifests (git-ignored)
├── notebooks/      # Exploration and prototyping notebooks
├── outputs/        # Metrics, plots, and checkpoints (git-ignored)
├── scripts/        # Dataset organization, verification, and CLI scripts
└── src/            # Core library code
```

## Status

- [x] Repository initialized
- [ ] Download and place VTaC dataset in `data/raw/`
- [ ] Organize files, verify checksums, and document record/label summary
- [ ] Baseline preprocessing and modeling
