"""Smoke test: random enable pattern, scoreboard against a 1-line Python model.

This is the pattern every OrderLock TB follows, in miniature: drive stimulus,
step a reference model, and compare bit-exactly on every cycle.

Timing convention: drive inputs on the FALLING edge and check outputs after
the RISING edge (in the ReadOnly phase). That avoids races between the TB and
the DUT sampling the same edge.
"""

import random

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, ReadOnly, RisingEdge

W = 8
SEED = 1234


@cocotb.test()
async def counter_matches_model(dut):
    random.seed(SEED)  # log the seed so failures are reproducible
    dut._log.info("seed=%d", SEED)
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

    dut.rst.value = 1
    dut.en.value = 0
    for _ in range(2):
        await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    dut.rst.value = 0

    model = 0
    for cycle in range(1000):
        en = random.random() < 0.7
        dut.en.value = int(en)          # drive (we are just after a falling edge)
        await RisingEdge(dut.clk)       # DUT samples en here
        if en:
            model = (model + 1) % (1 << W)  # wraps exactly like the RTL
        await ReadOnly()                # let the DUT outputs settle
        got = dut.q.value.to_unsigned()
        assert got == model, f"cycle {cycle}: rtl={got} model={model}"
        await FallingEdge(dut.clk)      # back to a phase where we may drive
