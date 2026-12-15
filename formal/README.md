# formal/: SymbiYosys proofs (P3)

Targets: `risk_unit` (no illegal state, hysteresis respected, IRQ only on state entry) and `regfile` (W1C behaviour). Use immediate assertions inside `` `ifdef FORMAL `` blocks; open-source Yosys handles those well.

**Install (not on this machine yet):** the simplest route is the YosysHQ **OSS CAD Suite** release tarball (it bundles sby + solvers). Or try `sudo dnf install symbiyosys yices` if Fedora packages it (check with `dnf search symbiyosys`). Then `make formal` runs every `formal/*.sby`.
