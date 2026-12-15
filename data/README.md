# data/ (contents are gitignored, except this file)

| Dataset | Use | Where | Notes |
|---|---|---|---|
| **Ottawa**: Bearing Vibration Data under Time-varying Rotational Speed Conditions (Huang & Baddour) | Primary: speed-locked vs fixed bins (E1) | https://data.mendeley.com/datasets/v43hmbwxpm (use **v2**: adds ball + combined faults) | 200 kHz, 10 s/file, vibration + encoder (1024 cycles/rev). Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC6249544/ |
| **CWRU** bearing data (12 kHz drive end) | Secondary: comparison with the literature | Case Western Reserve University Bearing Data Center | Split by file/load, **never** random windows (leakage) |
| Sentinel synthetic generator | DV constrained-random stimulus | copy or import from the Sentinel repo (branch `phase2-sentinel`) | controllable RPM, order, amplitude, SNR, slip |

Suggested layout:
```
data/raw/ottawa/   data/raw/cwru/        # untouched downloads
data/prep/                               # Q1.15 int16 .npy + per-window SHAFT_INC, produced by scripts/prep_*.py
```
**TODO (P1):** take the Ottawa bearing fault orders (BPFO/BPFI/BSF/FTF multipliers) from the dataset paper. Do not guess them.
