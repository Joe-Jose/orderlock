# pd/librelane/: physical design (SKY130 HD)

**Verified setup on this machine (2026-12-15):**
- LibreLane 3.0.17 lives in `.venv-pd/` (`make pd-venv`).
- It runs in a container through **rootless Podman 5.8.9**, which LibreLane detects as a supported engine on Fedora 44. No Docker or Nix needed.

```bash
make pd-smoke                                    # P0 tracer bullet: LibreLane smoke test (log: results/pd_smoke.log)
.venv-pd/bin/librelane --dockerized --run-example spm   # copies + runs the bundled 'spm' example
```

P4 (later): `config.json` for `orderlock_top` with clock period (20 ns = 50 MHz), die/core area, pin order, and SDC. Runs land in `pd/librelane/runs/` (gitignored). Copy the final reports (area, timing, power, DRC/LVS) into `results/`.

To check in the installed version: the OpenROAD/OpenSTA command for VCD/SAIF-annotated power.
