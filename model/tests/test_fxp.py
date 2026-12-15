"""Tests for model/fxp.py. These helpers underpin bit-exactness, so they must be right."""

import numpy as np
import pytest

from model.fxp import from_fixed, max_val, min_val, rnd_shift, sat, to_fixed, trunc_shift, wrap


def test_ranges():
    assert (min_val(16), max_val(16)) == (-32768, 32767)
    assert (min_val(16, False), max_val(16, False)) == (0, 65535)


@pytest.mark.parametrize(
    "x,bits,signed,expect",
    [
        (32767, 16, True, 32767),
        (32768, 16, True, -32768),   # overflow wraps to most-negative
        (-32769, 16, True, 32767),
        (65536, 16, False, 0),
        (-1, 16, False, 65535),
        (0x1234_5678, 16, True, 0x5678),
    ],
)
def test_wrap(x, bits, signed, expect):
    assert wrap(x, bits, signed) == expect


def test_sat_scalar_and_array():
    assert sat(40000, 16) == 32767
    assert sat(-40000, 16) == -32768
    assert sat(-5, 8, signed=False) == 0
    arr = np.array([-40000, 0, 40000], dtype=np.int64)
    assert sat(arr, 16).tolist() == [-32768, 0, 32767]


@pytest.mark.parametrize(
    "x,s,expect",
    [
        (5, 1, 3),     # 2.5  -> 3   (half rounds up)
        (4, 1, 2),     # 2.0  -> 2
        (-3, 1, -1),   # -1.5 -> -1  (half up, toward +inf)
        (-5, 1, -2),   # -2.5 -> -2
        (-6, 2, -1),   # -1.5 -> -1
        (7, 0, 7),
    ],
)
def test_rnd_shift(x, s, expect):
    assert rnd_shift(x, s) == expect


def test_trunc_shift_is_floor():
    assert trunc_shift(-3, 1) == -2   # matches Verilog >>> on signed values
    assert trunc_shift(3, 1) == 1


def test_rnd_shift_matches_float_definition_randomly():
    rng = np.random.default_rng(0)
    x = rng.integers(-(1 << 40), 1 << 40, size=10_000, dtype=np.int64)
    for s in (1, 3, 10):
        expect = np.floor(x / (1 << s) + 0.5).astype(np.int64)
        assert np.array_equal(rnd_shift(x, s), expect)


def test_wrap_array_matches_scalar():
    rng = np.random.default_rng(1)
    x = rng.integers(-(1 << 30), 1 << 30, size=1000, dtype=np.int64)
    assert wrap(x, 12).tolist() == [wrap(int(v), 12) for v in x]


def test_to_fixed_q15():
    assert to_fixed(0.5, 15, 16) == 16384
    assert to_fixed(1.0, 15, 16) == 32767        # saturates: Q1.15 can't hold +1.0
    assert to_fixed(-1.0, 15, 16) == -32768
    q = to_fixed(np.array([0.25, -0.25]), 15, 16)
    assert q.tolist() == [8192, -8192]
    assert np.allclose(from_fixed(q, 15), [0.25, -0.25])


def test_bad_args():
    with pytest.raises(ValueError):
        wrap(1, 0)
    with pytest.raises(ValueError):
        rnd_shift(1, -1)
