## Summary

Briefly describe what this PR changes and why.

## Checklist

- [ ] **Zero data leakage preserved:** `t <= 300 s`, zero patient overlap, `Imputer`/`Scaler`/`SMOTE` fit on `train` only, thresholds & `ccp_alpha` tuned on `val` only.
- [ ] **Privacy & Git hygiene:** No `data/raw/*`, `data/processed/*`, `outputs/*`, `*.zip`, `*.m4a`, `*.mp3`, `*.wav`, or `private/` files staged.
- [ ] **Truthful docs:** Any metrics quoted in `README.md` or `docs/` match executed outputs exactly.
- [ ] **Checks passed:** `python -m py_compile src/*.py scripts/*.py` and `python -m unittest discover -s tests -v`.
