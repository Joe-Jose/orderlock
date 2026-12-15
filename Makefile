# OrderLock top-level Makefile
# Run `make help` for targets. All Python tools come from .venv (created by `make venv`).

SHELL      := /bin/bash
VENV       := .venv
PY         := $(VENV)/bin/python
PIP        := $(VENV)/bin/pip
ACT        := source $(VENV)/bin/activate &&

RTL_DIR    := rtl
RTL_SRCS   := $(wildcard $(RTL_DIR)/*.sv)
UNIT_TBS   := $(patsubst %/Makefile,%,$(wildcard tb/unit/*/Makefile))
SIM        ?= verilator

.PHONY: help venv env-check model-test smoke unit lint test formal pd-venv pd-smoke clean

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-12s\033[0m %s\n",$$1,$$2}'

venv:  ## Create .venv and install requirements.txt
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

env-check:  ## Print versions of every tool in the flow
	@bash scripts/check_env.sh

model-test:  ## Run pytest on the golden model
	$(ACT) pytest -q

smoke:  ## cocotb smoke test (counter) on $(SIM)
	$(ACT) $(MAKE) -C tb/smoke SIM=$(SIM)

unit:  ## Run every cocotb unit TB in tb/unit/*
	@if [ -z "$(UNIT_TBS)" ]; then echo "no unit TBs yet"; fi
	@set -e; for d in $(UNIT_TBS); do echo "== $$d"; $(ACT) $(MAKE) -C $$d SIM=$(SIM); done

lint:  ## verilator --lint-only -Wall on each rtl/*.sv (zero warnings required)
	@if [ -z "$(RTL_SRCS)" ]; then echo "no RTL yet"; exit 0; fi
	@set -e; for f in $(RTL_SRCS); do echo "lint $$f"; \
	  verilator --lint-only -Wall -I$(RTL_DIR)/include -y $(RTL_DIR) $$f; done
	@echo "lint clean"

test: model-test smoke unit lint  ## Everything CI runs

formal:  ## SymbiYosys proofs (needs `sby`; see formal/README.md)
	@command -v sby >/dev/null || { echo "sby not installed (see formal/README.md)"; exit 1; }
	@set -e; for f in $(wildcard formal/*.sby); do (cd formal && sby -f $$(basename $$f)); done

PD_VENV    := .venv-pd
LIBRELANE  := CONTAINERS_CONF_OVERRIDE=$(CURDIR)/pd/librelane/containers.conf $(PD_VENV)/bin/librelane --dockerized

pd-venv:  ## Create .venv-pd with LibreLane (kept separate from the verification venv)
	python3 -m venv $(PD_VENV)
	$(PD_VENV)/bin/pip install --upgrade pip
	$(PD_VENV)/bin/pip install librelane

pd-smoke:  ## LibreLane smoke test in a Podman container (first run downloads the image + sky130 PDK)
	$(LIBRELANE) --smoke-test

clean:  ## Remove simulation build outputs
	find . \( -path ./$(VENV) -o -path ./$(PD_VENV) \) -prune -o \( -name sim_build -o -name __pycache__ -o -name .pytest_cache \) -type d -print0 | xargs -0 rm -rf
	find . \( -path ./$(VENV) -o -path ./$(PD_VENV) \) -prune -o \( -name results.xml -o -name '*.vcd' -o -name '*.fst' \) -type f -print0 | xargs -0 rm -f
