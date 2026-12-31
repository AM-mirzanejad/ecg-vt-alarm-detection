# Contributing

Thank you for contributing to **ecg-vt-alarm-detection**. This repository is a
reproducible academic/clinical ML project built on **PhysioNet VTaC v1.1**.

## Core Rules (Non-Negotiable)

1. **Zero Data Leakage**
   - Read waveform segments strictly before alarm onset (`t <= 300 s`).
   - Keep zero patient overlap (`record` ID) across `train`, `val`, and `test`.
   - Fit `SimpleImputer`, `StandardScaler`, and `SMOTE` strictly on `train`.
   - Tune decision thresholds and `ccp_alpha` strictly on `val` — never on `test`.
2. **Privacy & Git Hygiene**
   - Never commit `data/raw/*`, `data/processed/*`, `outputs/*`, `*.zip`, or
     audio/private files (`*.m4a`, `*.mp3`, `*.wav`, `private/`).
   - Always review `git diff --cached --name-only` before committing.
3. **Truthful Metrics & Bilingual Docs**
   - Every number quoted in `README.md` or `docs/` must come directly from an
     executed script output.
   - Keep Persian guides natural, beginner-friendly, and properly right-aligned
     (`dir="rtl"` with `dir="ltr"` spans around code and metrics).

## Development Workflow

1. Fork or create a branch from `main` (e.g. `git checkout -b feat/lr-1000-iter`).
2. Make focused, well-documented changes.
3. Run local checks before opening a pull request:

```bash
python -m py_compile src/*.py scripts/*.py
python -m unittest discover -s tests -v
```

4. Open a pull request using the repository PR template.

## Reporting Bugs or Suggesting Experiments

Use the structured templates under **Issues**:
- **Bug Report** for pipeline errors, wrong metrics, or formatting bugs.
- **Feature / Experiment** for new models, visualizations, or Persian guides.

For questions and team study discussions, use **GitHub Discussions**.
