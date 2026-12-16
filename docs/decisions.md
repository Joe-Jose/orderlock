# Design decision log (ADR-style)

One entry per decision: date, decision, alternatives considered, reason. Every design "why?" should have an answer here.

---

### D001 — 2026-12-15 — Pivot to a digital ASIC IP block (OrderLock)
- **Decision:** Turn an existing edge-PdM DSP pipeline (virtual tachometer, order-band features, risk FSM) into a digital IP block, taken RTL → GDS in an open-source flow. Evaluate on public datasets; no mechanical rig.
- **Alternatives:**
  - Full FFT accelerator.
  - int8 CNN accelerator.
  - AI-DV study as the main project.
  - Analog front end.
  - Building the rig.
- **Reason:** Fits a single-engineer, one-semester budget with real RTL, verification and PD depth: no SRAM, one multiplier, and every block a well-understood primitive. It reuses the existing physics and Python tooling. Analog work and a mechanical rig were judged too risky for the timeline.

### D002 — 2026-12-15 — NCO + single-bin DFT instead of Goertzel or FFT
- **Decision:** K order-locked DFT bins, each fed by an NCO whose phase increment is ORDER_k × SHAFT_INC, all sharing one 18×18 MAC.
- **Alternatives:**
  - Goertzel bank: a 2nd-order IIR, numerically sensitive in fixed point, and it assumes a fixed frequency per window.
  - Full FFT: needs RAM and twiddles, and computes far more bins than are needed.
- **Reason:**
  - The design is feed-forward, so it cannot go unstable.
  - Accumulator growth is exactly log2(N).
  - It can be retuned per sub-window as speed varies.
  - Cost scales with K, not N.

### D003 — 2026-12-15 — Datasets: Ottawa (primary), CWRU (secondary)
- **Decision:** Ottawa time-varying-speed data (with encoder) for the headline physics-gating experiment; CWRU for comparison with the literature.
- **Reason:** Speed varies inside each Ottawa recording, which is what speed-locked bins are designed for. Splits go by file or bearing to avoid leakage.

### D004 — 2026-12-15 — Toolchain
- **Decision:**
  - Simulation: Verilator (main) + Icarus (gate-level).
  - Verification: cocotb 2.1 + pyuvm 5.0 + cocotb-coverage 2.0, SymbiYosys for formal.
  - Implementation: Yosys, LibreLane on SKY130 HD.
- **Reason:** All open-source (₹0). Python reuse for the golden model. pyuvm teaches the UVM vocabulary.
- **Verified:** smoke test passes on Verilator 5.046 and Icarus with Python 3.14, and Yosys 0.67 synthesises the RTL style.

### D005 — 2026-12-15 — RTL conventions
- **Decision:**
  - `` `default_nettype none ``, one module per file.
  - Single clock, synchronous active-high reset `rst`.
  - Synthesizable SV subset (`logic`, `always_ff`, `always_comb`, `int` parameters).
  - Drive TB inputs on the falling edge and sample after the rising edge in ReadOnly.
- **Reason:** Accepted by Verilator, Icarus (`-g2012`) and Yosys. Sync reset maps to `$_SDFFE_` cells cleanly. A single clock means no CDC.
- **Open:** confirm that `enum` in FSMs is accepted by Yosys when `risk_unit` is written (fallback: `localparam` states).

### D006 — 2026-12-16 — Run LibreLane in rootless Podman with a scoped SELinux override
- **Decision:**
  - Run LibreLane 3.0.x in its own venv (`.venv-pd`) using `--dockerized` with rootless Podman.
  - Disable SELinux labeling **only for these containers**, via `pd/librelane/containers.conf` passed through `CONTAINERS_CONF_OVERRIDE` (the Makefile's `LIBRELANE` variable).
- **Alternatives:**
  - Nix install: needs a system-wide daemon and root.
  - Docker: not installed, and it would need a root daemon.
  - Relabeling home-directory folders for container access: a broader and longer-lived change.
  - Disabling SELinux labeling globally in the user's Podman config: affects every container.
- **Reason:** LibreLane bind-mounts `$HOME` and the PDK root into its container. On SELinux-enforcing hosts, rootless containers can't read those files (`--pdk-root ... is not readable`). The scoped override fixes that without changing system policy or other containers.
- **Rule:** always invoke LibreLane through `$(LIBRELANE)` / make targets so the override applies.
- **Open:** the first full smoke test still needs the sky130 PDK download (via ciel) to complete on a stable network.

<!-- Next decisions to freeze in P1: E_tot definition (Σenv² vs Σenv), the SHAFT_INC latch rule, and the FSM transition table. -->
