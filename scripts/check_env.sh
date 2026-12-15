#!/usr/bin/env bash
# Print versions of every tool in the OrderLock flow; mark missing ones.
# Usage: bash scripts/check_env.sh   (or: make env-check)

here="$(cd "$(dirname "$0")/.." && pwd)"
py="$here/.venv/bin/python"

check() {  # name, version command
  local name="$1"; shift
  if command -v "$name" >/dev/null 2>&1; then
    printf "  %-12s %s\n" "$name" "$("$@" 2>&1 | head -1)"
  else
    printf "  %-12s \033[31mMISSING\033[0m\n" "$name"
  fi
}

echo "== Simulation / lint"
check verilator  verilator --version
check iverilog   iverilog -V
check gtkwave    gtkwave --version
echo "== Synthesis / formal"
check yosys      yosys -V
check sby        sby --help
echo "== Physical design (LibreLane runs in a container or via Nix)"
check podman     podman --version
check docker     docker --version
check nix        nix --version
if [ -x "$here/.venv-pd/bin/librelane" ]; then printf "  %-12s %s\n" librelane "$("$here/.venv-pd/bin/librelane" --version 2>&1 | head -1)"; else printf "  %-12s \033[31mMISSING\033[0m (make pd-venv)\n" librelane; fi
echo "== Python (.venv)"
if [ -x "$py" ]; then
  "$py" - <<'EOF'
import importlib, sys
print(f"  {'python':12s} {sys.version.split()[0]}")
for m in ["cocotb", "pyuvm", "cocotb_coverage", "numpy", "scipy", "sklearn", "matplotlib", "pytest"]:
    try:
        mod = importlib.import_module(m)
        print(f"  {m:12s} {getattr(mod, '__version__', 'ok')}")
    except Exception as e:
        print(f"  {m:12s} MISSING ({e.__class__.__name__})")
EOF
else
  echo "  .venv missing: run 'make venv'"
fi
