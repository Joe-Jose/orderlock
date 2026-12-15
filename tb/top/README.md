# tb/top/: full-chain pyuvm environment (P3)

UVM-style structure in Python (pyuvm), using the standard UVM component vocabulary:
- `seq_item`: one input sample, or one register write.
- `sequences`: dataset windows (Ottawa/CWRU), synthetic constrained-random (RPM/order/amplitude/SNR/slip), random register configs, random valid gaps.
- `driver` → DUT valid/ready and register bus.
- `monitor` → captures FEAT/SCORE/STATE/IRQ.
- `scoreboard` → compares against `model/top.py` bit-exactly.
- `coverage`: cocotb-coverage (FSM transitions, masks, N_WIN, saturation hits, score near thresholds).

Stretch S2 (AI-DV): an Optuna-driven sequence that tunes the stimulus knobs to hit uncovered bins, compared against pure random.
