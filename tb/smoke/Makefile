# cocotb smoke test. Usage: make SIM=verilator   (or SIM=icarus)
SIM                 ?= verilator
TOPLEVEL_LANG       := verilog
VERILOG_SOURCES     := $(CURDIR)/counter.sv
COCOTB_TOPLEVEL     := counter
COCOTB_TEST_MODULES := test_counter

ifeq ($(SIM),icarus)
COMPILE_ARGS += -g2012
endif

include $(shell cocotb-config --makefiles)/Makefile.sim
