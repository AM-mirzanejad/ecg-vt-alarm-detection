"""Extract clinically meaningful tabular features from VTaC v1.1 waveforms.

Option 2 pipeline (classic, interpretable signal processing, no deep learning):
1. Read WFDB event (.hea/.dat) via wfdb.read_record.
2. Track channel presence flags (has_II, has_V, has_pleth, has_abp).
3. Clean NaNs/infs safely and compute raw signal-quality checks (flatline / clipping).
4. Apply zero-phase Butterworth bandpass filters (ECG: 0.5-40 Hz, PLETH/ABP: 0.5-8 Hz).
5. Split strictly before alarm onset (t = 300 s):
   - Baseline window: 0..240 s
   - Alarm window: 270..300 s
6. Compute time-domain stats, Welch PSD frequency stats (including VT 2-5 Hz band),
   baseline-vs-alarm change ratios, and lagged cross-channel correlations.
7. Join with event_labels.csv and benchmark_data_split.csv -> data/processed/vtac_features.csv.
"""

from __future__ import annotations

import argparse
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd
import wfdb
from scipy.signal import butter, correlate, sosfiltfilt, welch
from scipy.stats import kurtosis, skew

TARGET_CHANNELS = ("II", "V", "PLETH", "ABP")
ECG_CHANNELS = {"II", "V"}
EPS = 1e-8

# Default VTaC timing (250 Hz, 360 s total, alarm onset at 300 s)
BASELINE_START_S = 0.0
BASELINE_END_S = 240.0
ALARM_START_S = 270.0
ALARM_END_S = 300.0
MAX_LAG_S = 0.6


def _clean_signal(x: np.ndarray) -> tuple[np.ndarray, float]:
    """Replace non-finite values with linear interpolation (or 0 if all invalid)."""
    x = np.asarray(x, dtype=np.float64)
    finite = np.isfinite(x)
    invalid_frac = float(1.0 - finite.mean()) if x.size else 1.0
    if not finite.any():
        return np.zeros_like(x), 1.0
    if invalid_frac > 0.0:
        idx = np.arange(x.size)
        x = np.interp(idx, idx[finite], x[finite])
    return x, invalid_frac


def _bandpass(x: np.ndarray, fs: float, low_hz: float, high_hz: float) -> np.ndarray:
    """Apply zero-phase Butterworth bandpass filter using SOS for stability."""
    nyq = 0.5 * fs
    high = min(high_hz, nyq - 0.5)
    if low_hz <= 0 or high <= low_hz or x.size < 30:
        return x - np.mean(x)
    sos = butter(3, [low_hz / nyq, high / nyq], btype="bandpass", output="sos")
    try:
        return sosfiltfilt(sos, x - np.mean(x))
    except ValueError:
        return x - np.mean(x)


def _compute_sqi(raw_alarm: np.ndarray) -> dict[str, float]:
    """Simple raw signal-quality indicators to catch disconnected leads / flatlines."""
    if raw_alarm.size < 2:
        return {"flatline_frac": 1.0, "clip_frac": 0.0}
    diffs = np.abs(np.diff(raw_alarm))
    flatline_frac = float(np.mean(diffs < 1e-5))
    lo, hi = np.percentile(raw_alarm, [0.5, 99.5])
    if hi - lo < EPS:
        clip_frac = 1.0
    else:
        clip_frac = float(np.mean((raw_alarm <= lo) | (raw_alarm >= hi)))
    return {"flatline_frac": flatline_frac, "clip_frac": clip_frac}


def _compute_psd_features(x: np.ndarray, fs: float, is_ecg: bool) -> dict[str, float]:
    """Compute Welch PSD dominant frequency, spectral entropy, and clinical band ratios."""
    if x.size < int(fs * 2):
        out = {"dom_freq": np.nan, "spec_entropy": np.nan, "band_2_5_ratio": np.nan}
        if is_ecg:
            out["band_5_15_ratio"] = np.nan
        return out

    nperseg = min(x.size, int(fs * 4))
    freqs, psd = welch(x, fs=fs, nperseg=nperseg)
    total_mask = (freqs >= 0.5) & (freqs <= (40.0 if is_ecg else 8.0))
    freqs_b = freqs[total_mask]
    psd_b = psd[total_mask]
    total_power = float(np.sum(psd_b))

    if total_power <= EPS or psd_b.size == 0:
        out = {"dom_freq": 0.0, "spec_entropy": 0.0, "band_2_5_ratio": 0.0}
        if is_ecg:
            out["band_5_15_ratio"] = 0.0
        return out

    dom_freq = float(freqs_b[np.argmax(psd_b)])
    probs = psd_b / total_power
    probs = probs[probs > 0]
    spec_entropy = float(-np.sum(probs * np.log2(probs)) / max(np.log2(psd_b.size), 1.0))

    vt_mask = (freqs >= 2.0) & (freqs <= 5.0)
    band_2_5_ratio = float(np.sum(psd[vt_mask]) / total_power)

    out = {
        "dom_freq": dom_freq,
        "spec_entropy": spec_entropy,
        "band_2_5_ratio": band_2_5_ratio,
    }
    if is_ecg:
        qrs_mask = (freqs >= 5.0) & (freqs <= 15.0)
        out["band_5_15_ratio"] = float(np.sum(psd[qrs_mask]) / total_power)
    return out


def _channel_features(prefix: str, raw_sig: np.ndarray, fs: float, is_ecg: bool) -> tuple[dict[str, float], np.ndarray]:
    """Compute time, SQI, frequency, and baseline-vs-alarm features for one channel."""
    clean_sig, invalid_frac = _clean_signal(raw_sig)

    b0, b1 = int(BASELINE_START_S * fs), int(BASELINE_END_S * fs)
    a0, a1 = int(ALARM_START_S * fs), int(ALARM_END_S * fs)
    n = clean_sig.size

    raw_alarm = clean_sig[min(a0, n) : min(a1, n)]
    low_hz, high_hz = (0.5, 40.0) if is_ecg else (0.5, 8.0)
    filt = _bandpass(clean_sig, fs, low_hz, high_hz)

    base = filt[min(b0, n) : min(b1, n)]
    alarm = filt[min(a0, n) : min(a1, n)]

    feats: dict[str, float] = {f"{prefix}_invalid_frac": invalid_frac}
    sqi = _compute_sqi(raw_alarm)
    feats[f"{prefix}_flatline_frac"] = sqi["flatline_frac"]
    feats[f"{prefix}_clip_frac"] = sqi["clip_frac"]

    if alarm.size < int(fs):
        return feats, alarm

    a_std = float(np.std(alarm))
    a_rms = float(np.sqrt(np.mean(alarm ** 2)))
    a_p5, a_p95 = np.percentile(alarm, [5.0, 95.0])
    a_rob_range = float(a_p95 - a_p5)
    a_zcr = float(np.mean(np.diff(np.signbit(alarm)))) if alarm.size > 1 else 0.0

    feats[f"{prefix}_alarm_std"] = a_std
    feats[f"{prefix}_alarm_rms"] = a_rms
    feats[f"{prefix}_alarm_p95p5"] = a_rob_range
    feats[f"{prefix}_alarm_skew"] = float(skew(alarm)) if a_std > EPS else 0.0
    feats[f"{prefix}_alarm_kurt"] = float(kurtosis(alarm)) if a_std > EPS else 0.0
    feats[f"{prefix}_alarm_zcr"] = a_zcr

    a_psd = _compute_psd_features(alarm, fs, is_ecg)
    for k, v in a_psd.items():
        feats[f"{prefix}_alarm_{k}"] = v

    # Baseline vs Alarm contrast (how much did this patient change right before the alarm?)
    if base.size >= int(fs * 2):
        b_std = float(np.std(base))
        b_rms = float(np.sqrt(np.mean(base ** 2)))
        b_p5, b_p95 = np.percentile(base, [5.0, 95.0])
        b_rob_range = float(b_p95 - b_p5)
        b_psd = _compute_psd_features(base, fs, is_ecg)

        feats[f"{prefix}_std_ratio"] = a_std / (b_std + EPS)
        feats[f"{prefix}_rms_ratio"] = a_rms / (b_rms + EPS)
        feats[f"{prefix}_p95p5_ratio"] = a_rob_range / (b_rob_range + EPS)
        feats[f"{prefix}_dom_freq_diff"] = (
            a_psd["dom_freq"] - b_psd["dom_freq"]
            if np.isfinite(a_psd["dom_freq"]) and np.isfinite(b_psd["dom_freq"])
            else np.nan
        )

    return feats, alarm


def _max_lagged_corr(x: np.ndarray, y: np.ndarray, fs: float, max_lag_s: float = MAX_LAG_S) -> float:
    """Max absolute normalized cross-correlation within [-max_lag_s, +max_lag_s]."""
    n = min(x.size, y.size)
    if n < int(fs * 2):
        return np.nan
    x = x[:n] - np.mean(x[:n])
    y = y[:n] - np.mean(y[:n])
    denom = float(np.linalg.norm(x) * np.linalg.norm(y))
    if denom <= EPS:
        return 0.0
    # Downsample by 5x (250 Hz -> 50 Hz) for fast and clean correlation
    step = max(1, int(round(fs / 50.0)))
    xd = x[::step]
    yd = y[::step]
    denom_d = float(np.linalg.norm(xd) * np.linalg.norm(yd))
    if denom_d <= EPS:
        return 0.0
    c = correlate(xd, yd, mode="full", method="fft") / denom_d
    mid = xd.size - 1
    max_lag = int(round(max_lag_s * (fs / step)))
    window = c[max(0, mid - max_lag) : min(c.size, mid + max_lag + 1)]
    return float(np.max(np.abs(window))) if window.size else 0.0


def extract_one(args: tuple[str, str, str, int, str]) -> dict[str, object]:
    """Worker function to extract features for a single VTaC event."""
    wf_root, record, event, label, split = args
    rec_path = os.path.join(wf_root, record, event)

    row: dict[str, object] = {
        "record": record,
        "event": event,
        "label": int(label),
        "split": split,
    }
    try:
        rec = wfdb.read_record(rec_path, layout="uniform")
    except Exception as exc:  # pragma: no cover - defensive for corrupted files
        row["read_error"] = str(exc)
        return row

    fs = float(rec.metadata.fs)
    sig_names = [s.name.strip() for s in rec.metadata.signals]
    name_to_idx = {name: i for i, name in enumerate(sig_names)}
    values = rec.signals.values
    alarm_sigs: dict[str, np.ndarray] = {}

    for ch in TARGET_CHANNELS:
        flag_name = f"has_{ch.lower()}"
        if ch in name_to_idx:
            row[flag_name] = 1
            col = values[:, name_to_idx[ch]]
            ch_feats, alarm_seg = _channel_features(ch, col, fs, is_ecg=(ch in ECG_CHANNELS))
            row.update(ch_feats)
            alarm_sigs[ch] = alarm_seg
        else:
            row[flag_name] = 0

    # Cross-channel ECG vs pulse/pressure coherence (lagged correlation)
    for ecg_ch in ("II", "V"):
        for pul_ch in ("PLETH", "ABP"):
            key = f"corr_{ecg_ch}_{pul_ch}_max"
            if ecg_ch in alarm_sigs and pul_ch in alarm_sigs:
                row[key] = _max_lagged_corr(alarm_sigs[ecg_ch], alarm_sigs[pul_ch], fs)
            else:
                row[key] = np.nan

    return row


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract Option 2 clinical features from VTaC v1.1")
    parser.add_argument("--raw-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--out", type=Path, default=Path("data/processed/vtac_features.csv"))
    parser.add_argument("--limit", type=int, default=0, help="Process only first N events (0 = all)")
    parser.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    args = parser.parse_args()

    labels = pd.read_csv(args.raw_dir / "event_labels.csv")
    splits = pd.read_csv(args.raw_dir / "benchmark_data_split.csv")
    meta = labels.merge(splits, on=["record", "event"], how="inner")
    meta["label"] = meta["decision"].astype(int)

    if args.limit > 0:
        meta = meta.head(args.limit).copy()

    wf_root = str(args.raw_dir / "annotated_waveforms")
    tasks = [
        (wf_root, r.record, r.event, int(r.label), r.split)
        for r in meta.itertuples(index=False)
    ]

    t0 = time.perf_counter()
    rows: list[dict[str, object]] = []
    if args.workers <= 1 or len(tasks) <= 20:
        for task in tasks:
            rows.append(extract_one(task))
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(extract_one, t) for t in tasks]
            done = 0
            total = len(futures)
            for fut in as_completed(futures):
                rows.append(fut.result())
                done += 1
                if done % 500 == 0 or done == total:
                    elapsed = time.perf_counter() - t0
                    print(f"Processed {done}/{total} events in {elapsed:.1f}s", flush=True)

    df = pd.DataFrame(rows)
    # Preserve canonical order
    df = df.sort_values(["record", "event"]).reset_index(drop=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out, index=False)

    elapsed = time.perf_counter() - t0
    n_err = int(df["read_error"].notna().sum()) if "read_error" in df.columns else 0
    size_mb = args.out.stat().st_size / (1024 * 1024)
    print(f"Saved {len(df)} rows x {df.shape[1]} cols -> {args.out} ({size_mb:.2f} MB) in {elapsed:.2f}s (errors={n_err})")


if __name__ == "__main__":
    main()
