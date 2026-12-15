# OrderLock 🔒⚙️

**A speed-locked spectral engine for always-on bearing fault screening.**

OrderLock is a digital ASIC IP block for edge predictive maintenance. It skips the full FFT and computes only the handful of DFT bins where physics says bearing faults appear. Those frequencies are BPFO, BPFI, BSF, FTF and their harmonics.

Each bin is driven by an NCO that is **phase-locked to the shaft speed**, so it stays on its fault order even while the machine speeds up or slows down *within* a window. A tiny int8 classifier scores every window. A GREEN / AMBER / RED risk FSM then gates bins and clocks so that power scales with machine health. AMBER raises an interrupt telling the host to defer to the cloud.

```
vibration ─► HPF ─► |x| ─► ↓D ─► [ K order-locked DFT bins ] ─► log2 features ─► int8 score ─► risk FSM ─► state / irq
                                    ▲  NCO phase_k += ORDER_k · SHAFT_INC                         │
shaft speed (encoder / vtach) ──────┘                         bin mask + clock gating ◄───────────┘
```

| | |
|---|---|
| **Flow** | Python bit-exact golden model → SystemVerilog RTL → cocotb/pyuvm verification → Yosys + LibreLane/OpenROAD → SKY130 GDS |
| **Datasets** | Ottawa time-varying-speed bearing set (primary), CWRU (secondary) |
| **Status** | 🟡 **P0: setup.** Repo skeleton is in place; no design RTL yet. See the roadmap below. |

## Quick start

```bash
make venv         # create .venv with cocotb, pyuvm, numpy, ... (already done once)
make env-check    # print versions of every tool in the flow
make model-test   # pytest on the Python golden model
make smoke        # cocotb + Verilator smoke test (proves the sim toolchain works)
make lint         # verilator --lint-only -Wall on rtl/
make help         # list all targets
```

## Repo map

| Path | What lives there |
|---|---|
| `docs/` | Specification, decision log, figures. **Start with [`docs/spec.md`](docs/spec.md).** |
| `model/` | Integer-only, bit-exact Python golden model (one file per RTL block) plus pytest |
| `scripts/` | Dataset prep, LUT generation, classifier training, plotting, env check |
| `data/` | Raw and prepared datasets (gitignored; see `data/README.md`) |
| `rtl/` | Synthesizable SystemVerilog, one module per file |
| `tb/smoke/` | Toolchain smoke test (a counter; not part of the design) |
| `tb/unit/` | One cocotb testbench per RTL block, bit-exact against `model/` |
| `tb/top/` | pyuvm full-chain environment, sequences, coverage |
| `formal/` | SymbiYosys proofs (risk FSM, regfile) |
| `pd/librelane/` | LibreLane configs for SKY130 place-and-route |
| `baseline/fft/` | FFT baseline for the area/power comparison |
| `results/` | PPA tables, coverage reports, plots |

## Roadmap

| Phase | Target | Deliverable | Gate |
|---|---|---|---|
| P0 | Dec 2026 | Toolchain, repo, LibreLane tracer bullet | example design reaches GDS |
| P1 | early Jan 2027 | Dataset prep, float pipeline, bit-exact golden model, frozen spec | fixed-point accuracy within ~1 pt of float |
| P2 | mid Jan 2027 | Core RTL (front end, NCO, bin bank, features) + unit TBs | bin bank bit-exact on ≥1000 random windows |
| P3 | end Jan 2027 | Risk FSM, regfile, top; pyuvm full-chain TB, coverage, formal | full test split bit-exact; **feature freeze** |
| P4 | Feb 2027 | LibreLane GDS, STA, power per mode, FFT baseline | DRC/LVS clean, timing met |
| P5 | Feb 2027 | Report and results | — |

## Working rules
1. **Golden model first, bit-exact always.** Order of work: model, then pytest, then cocotb TB, then RTL.
2. **Lint-clean RTL.** `verilator --lint-only -Wall` must report zero warnings.
3. **Log decisions** in `docs/decisions.md`.
4. **Feature freeze: 1 Feb 2027.** After that date, only verification, PD and write-up.
