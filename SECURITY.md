# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `main` / `v1.0.x` | Yes |

## Reporting a Vulnerability or Sensitive Data Leak

If you discover a security issue, broken dependency, or accidentally exposed
private/sensitive file (such as raw patient data, credentials, or private
recordings):

1. **Do not** open a public issue containing sensitive content.
2. Report it privately using **GitHub Security Advisories** on this repository
   (`Security` → `Report a vulnerability`), or contact the repository
   maintainer via [github.com/AM-mirzanejad](https://github.com/AM-mirzanejad).

## Data & Privacy Boundaries

- **PhysioNet VTaC v1.1** waveforms and derived CSVs (`data/raw/`,
  `data/processed/`, `outputs/`) are excluded via `.gitignore` and must not be
  redistributed inside this repository or pull requests.
- Private audio recordings and meeting notes (`*.m4a`, `*.mp3`, `*.wav`,
  `private/`) are blocked by `.gitignore` and must never be committed.
- This code is for **educational and research purposes only** and is **not** a
  certified medical device or clinical diagnostic system.
