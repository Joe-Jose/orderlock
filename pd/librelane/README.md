# pd/librelane/: physical design (SKY130 HD)

**Verified setup on this machine (2026-12-15):**
- LibreLane 3.0.17 lives in `.venv-pd/` (`make pd-venv`).
- It runs in a container through **rootless Podman 5.8.9**, which LibreLane detects as a supported engine on Fedora 44. No Docker or Nix needed.
- **SELinux note:** LibreLane bind-mounts `$HOME` and the PDK root (`~/.ciel`) into its container. With SELinux enforcing, a rootless container can't read those (error: `--pdk-root ... is not readable`).
  - Fix: `containers.conf` in this folder sets `label = false`.
  - It is applied **only to LibreLane runs**, via `CONTAINERS_CONF_OVERRIDE` in the Makefile's `LIBRELANE` variable. The system and global Podman config are untouched.
  - **Always invoke LibreLane through `$(LIBRELANE)` / make targets.**

```bash
make pd-smoke                                    # P0 tracer bullet: LibreLane smoke test (log: results/pd_smoke.log)
CONTAINERS_CONF_OVERRIDE=$PWD/pd/librelane/containers.conf .venv-pd/bin/librelane --dockerized --run-example spm   # bundled 'spm' example
```

P4 (later): `config.json` for `orderlock_top` with clock period (20 ns = 50 MHz), die/core area, pin order, and SDC. Runs land in `pd/librelane/runs/` (gitignored). Copy the final reports (area, timing, power, DRC/LVS) into `results/`.

To check in the installed version: the OpenROAD/OpenSTA command for VCD/SAIF-annotated power.
