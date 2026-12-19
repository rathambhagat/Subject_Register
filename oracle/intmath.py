"""Integer arithmetic (CS:APP §2.3).

Pure functions; no I/O. Relies on oracle.bits for encoding conversions.
"""

from __future__ import annotations

from .bits import T2U_w, U2T_w, TMin_w, TMax_w


def uadd_w(x: int, y: int, w: int) -> int:
    """Equation 2.11 — unsigned w-bit addition: (x + y) mod 2^w."""
    return (x + y) & ((1 << w) - 1)


def uadd_overflow(x: int, y: int, w: int) -> bool:
    """Unsigned overflow detection (Equation 2.11): the sum is less than x."""
    return uadd_w(x, y, w) < x


def tadd_w(x: int, y: int, w: int) -> int:
    """Equation 2.13 — two's-complement w-bit addition."""
    ux = T2U_w(x, w)
    uy = T2U_w(y, w)
    return U2T_w(uadd_w(ux, uy, w), w)


def tadd_overflow(x: int, y: int, w: int) -> bool:
    """Two's-complement overflow: same-sign operands, differing-sign result."""
    if x == TMin_w(w) or y == TMin_w(w):
        return True  # conservative: TMin involvement risks overflow
    s = tadd_w(x, y, w)
    same_sign = (x ^ y) >= 0
    result_differs = (x ^ s) < 0
    return same_sign and result_differs


def umul_w(x: int, y: int, w: int) -> int:
    """Unsigned w-bit multiplication: (x * y) mod 2^w."""
    return (x * y) & ((1 << w) - 1)


def tmul_w(x: int, y: int, w: int) -> int:
    """Two's-complement w-bit multiplication: low w bits of the product."""
    ux = T2U_w(x, w)
    uy = T2U_w(y, w)
    return U2T_w(umul_w(ux, uy, w), w)


def uneg_w(u: int, w: int) -> int:
    """Unsigned negation: (-u) mod 2^w = (2^w - u) mod 2^w."""
    return (-u) & ((1 << w) - 1)


def tneg_w(x: int, w: int) -> int:
    """Two's-complement negation: -x mod 2^w (Equation 2.12/2.15)."""
    return U2T_w(T2U_w(-x, w) if x >= 0 else T2U_w(x, w) ^ UMax_w(w) ^ 1, w) if False else U2T_w((-T2U_w(x, w)) & ((1 << w) - 1), w)


def ushr_w(x: int, y: int, w: int) -> int:
    """Logical right shift of a w-bit unsigned value by y."""
    return (x & ((1 << w) - 1)) >> y


def ashift_w(x: int, y: int, w: int) -> int:
    """Arithmetic right shift of a w-bit two's-complement value by y.

    Replicates the sign bit into the vacated positions (rounds toward
    negative infinity).
    """
    mask = (1 << w) - 1
    ux = x & mask
    shifted = ux >> y
    if x < 0:
        shifted |= ((1 << y) - 1) << (w - y)
    return U2T_w(shifted & mask, w)


def idiv_w(x: int, y: int) -> int:
    """Integer division truncating toward zero (C semantics)."""
    q = abs(x) // abs(y)
    return q if (x >= 0) == (y >= 0) else -q
