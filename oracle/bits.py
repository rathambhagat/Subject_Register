"""CS:APP Chapter 2 bit-level encodings (oracle).

All bit vectors are lists of ints in {0, 1}, most-significant bit first.
Equations cited are from Computer Systems: A Programmer's Perspective (3e),
Chapter 2. Pure functions; no I/O.
"""

from __future__ import annotations


def B2U_w(bits: list[int]) -> int:
    """Equation 2.2 — unsigned value of a w-bit bit vector (MSB first).

    B2U_w(x) = sum_{i=0}^{w-1} x_i * 2^{w-1-i}
    """
    value = 0
    for bit in bits:
        value = (value << 1) | bit
    return value


def B2T_w(bits: list[int]) -> int:
    """Equation 2.3 — two's-complement value of a w-bit bit vector (MSB first).

    B2T_w(x) = -x_{w-1} * 2^{w-1} + sum_{i=0}^{w-2} x_i * 2^{w-1-i}
    """
    w = len(bits)
    if w == 0:
        return 0
    value = -bits[0] * (1 << (w - 1))
    for i in range(1, w):
        value += bits[i] * (1 << (w - 1 - i))
    return value


def U2B_w(u: int, w: int) -> list[int]:
    """Equation 2.4 — w-bit bit vector (MSB first) of an unsigned value."""
    if not (0 <= u < (1 << w)):
        raise ValueError(f"value {u} out of range for {w}-bit unsigned")
    return [(u >> (w - 1 - i)) & 1 for i in range(w)]


def T2B_w(x: int, w: int) -> list[int]:
    """Equation 2.6 — w-bit bit vector (MSB first) of a two's-complement value."""
    return U2B_w(T2U_w(x, w), w)


def T2U_w(x: int, w: int) -> int:
    """Equation 2.5 — unsigned interpretation of a w-bit two's-complement value.

    T2U_w(x) = x mod 2^w, for x in [TMin_w, TMax_w].
    """
    return x & ((1 << w) - 1)


def U2T_w(u: int, w: int) -> int:
    """Equation 2.7 — two's-complement interpretation of a w-bit unsigned value.

    U2T_w(u) = u if u < 2^{w-1}, else u - 2^w.
    """
    if not (0 <= u < (1 << w)):
        raise ValueError(f"value {u} out of range for {w}-bit unsigned")
    sign_bit = 1 << (w - 1)
    return u if u < sign_bit else u - (1 << w)


def TMin_w(w: int) -> int:
    """Most negative w-bit two's-complement value: -2^{w-1}."""
    return -(1 << (w - 1))


def TMax_w(w: int) -> int:
    """Most positive w-bit two's-complement value: 2^{w-1} - 1."""
    return (1 << (w - 1)) - 1


def UMax_w(w: int) -> int:
    """Largest w-bit unsigned value: 2^w - 1."""
    return (1 << w) - 1
