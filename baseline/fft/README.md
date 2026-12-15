# baseline/fft/: FFT comparison (P4)

Generate a pipelined FFT with ZipCPU **dblclockfft** (GPL, used for comparison only; do not ship it in the design) at an N giving similar frequency resolution. Synthesise it with the same Yosys + sky130_fd_sc_hd flow, and report area and estimated power next to OrderLock's.
**State clearly in the report that this is a synthesis-level comparison.**
