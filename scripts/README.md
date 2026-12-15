# scripts/

| Script | Phase | Purpose |
|---|---|---|
| `check_env.sh` | P0 ✅ | print versions of every tool (`make env-check`) |
| `prep_ottawa.py` | P1 | anti-alias decimate 200 kHz → 25.6 kHz, encoder → shaft frequency → SHAFT_INC per sub-window, quantise to Q1.15 |
| `prep_cwru.py` | P1 | load .mat, quantise to Q1.15, constant SHAFT_INC from metadata RPM |
| `gen_sin_lut.py` | P1/P2 | generate the quarter-wave sine ROM **once**, into both `model/` and `rtl/include/sin_lut.svh` |
| `train_classifier.py` | P1 | logistic regression on fixed-point features → int8 weights + bias + thresholds |
| `plots/*.py` | P1–P4 | error analysis, accuracy, K-sweep, power-by-mode figures → `docs/figures/` |
