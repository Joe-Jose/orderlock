"""Fixed-point helpers shared by every block of the golden model.

Every rounding, saturation or wrap in the RTL must have exactly one matching
helper here. Bit-exactness depends on the model and the RTL doing the *same*
thing, and getting "close enough" does not count.

All helpers accept a Python int or a numpy integer array (int64). Widths must
stay below 63 bits so int64 never overflows.

RTL equivalents (SystemVerilog):
    wrap(x, n, signed=True)  -> simply truncate to n bits: logic signed [n-1:0] y = x[n-1:0];
    sat(x, n, signed=True)   -> clamp to [-2^(n-1), 2^(n-1)-1] (comparators + mux)
    rnd_shift(x, s)          -> (x + (1 << (s-1))) >>> s   (round half up, arithmetic shift)
    trunc_shift(x, s)        -> x >>> s                    (floor; Python >> also floors)
"""

from __future__ import annotations

import numpy as np

IntLike = int | np.ndarray


def _check_bits(bits: int) -> None:
    if not (1 <= bits <= 62):
        raise ValueError(f"bits must be in 1..62, got {bits}")


def min_val(bits: int, signed: bool = True) -> int:
    """Smallest representable value of an n-bit integer."""
    _check_bits(bits)
    return -(1 << (bits - 1)) if signed else 0


def max_val(bits: int, signed: bool = True) -> int:
    """Largest representable value of an n-bit integer."""
    _check_bits(bits)
    return (1 << (bits - 1)) - 1 if signed else (1 << bits) - 1


def wrap(x: IntLike, bits: int, signed: bool = True) -> IntLike:
    """Two's-complement wrap-around to `bits` bits (what truncating MSBs does in RTL)."""
    _check_bits(bits)
    mask = (1 << bits) - 1
    if signed:
        half = 1 << (bits - 1)
        return ((x + half) & mask) - half
    return x & mask


def sat(x: IntLike, bits: int, signed: bool = True) -> IntLike:
    """Saturate (clamp) to the `bits`-bit range."""
    lo, hi = min_val(bits, signed), max_val(bits, signed)
    if isinstance(x, np.ndarray):
        return np.clip(x, lo, hi)
    return min(max(x, lo), hi)


def trunc_shift(x: IntLike, s: int) -> IntLike:
    """Arithmetic right shift by s (floor division by 2**s), same as RTL `>>>`."""
    if s < 0:
        raise ValueError("shift must be >= 0")
    return x >> s


def rnd_shift(x: IntLike, s: int) -> IntLike:
    """Right shift by s with round-half-up: floor(x / 2**s + 0.5).

    RTL: (x + (1 << (s-1))) >>> s. Note that the adder needs 1 extra bit of
    headroom, or it can overflow at the positive max.
    """
    if s < 0:
        raise ValueError("shift must be >= 0")
    if s == 0:
        return x
    return (x + (1 << (s - 1))) >> s


def to_fixed(v, frac_bits: int, bits: int, signed: bool = True) -> IntLike:
    """Quantise a float (or float array) to an integer with `frac_bits` fractional bits.

    Uses round-half-up, then saturates. Example: Q1.15 is to_fixed(v, 15, 16).
    Used ONLY at the model boundary (dataset to input samples, trained
    weights to int8). The datapath itself never touches floats.
    """
    scaled = np.floor(np.asarray(v, dtype=np.float64) * (1 << frac_bits) + 0.5).astype(np.int64)
    out = sat(scaled, bits, signed)
    return int(out) if np.ndim(out) == 0 else out


def from_fixed(x: IntLike, frac_bits: int):
    """Integer to float, for plotting and error analysis only."""
    return np.asarray(x, dtype=np.float64) / (1 << frac_bits)
