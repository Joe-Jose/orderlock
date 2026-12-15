# rtl/: synthesizable SystemVerilog

Planned modules (see `docs/spec.md` §6.3): `env_frontend.sv`, `nco_lut.sv`, `inc_calc.sv`, `bin_bank.sv` (+ `bin_seq`), `feature_unit.sv`, `risk_unit.sv`, `regfile.sv`, `clk_gate.sv`, `orderlock_top.sv`. Generated include files go in `include/`.

**Rules** (checked by `make lint`):
- `` `default_nettype none `` at the top of every file and `` `default_nettype wire `` at the end; one module per file; filename = module name.
- Single clock `clk`, synchronous active-high reset `rst`.
- `always_ff` for flops, `always_comb` for logic. No latches (except inside `clk_gate`), no `initial` blocks, no combinational loops.
- Explicit widths and explicit `$signed`. Every rounding or saturation mirrors a helper in `model/fxp.py`; name it in a comment.
- Header comment on each module: function, ports, latency, throughput, fixed-point format of every port.
- `verilator --lint-only -Wall` must report zero warnings.

Reference style: `tb/smoke/counter.sv`.
