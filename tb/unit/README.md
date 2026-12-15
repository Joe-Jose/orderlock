# tb/unit/: one cocotb TB per RTL block

Create one folder per block (`tb/unit/<module>/`) containing:
- `Makefile`: copy `tb/smoke/Makefile`, then point `VERILOG_SOURCES` at `../../../rtl/<module>.sv` and set `COCOTB_TOPLEVEL`/`COCOTB_TEST_MODULES`.
- `test_<module>.py`: drive random + directed stimulus, call the matching `model/<module>.py`, compare **bit-exactly**. Log the seed.

`make unit` runs every folder that has a Makefile.

Directed edge cases to always include: max/min input (including −32768), phase wrap, K=1, mask=0, all-ones mask, N_WIN min/max, SHAFT_INC near Nyquist.
