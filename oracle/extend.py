"""Sign extension, zero extension, and truncation (CS:APP §2.2.6–§2.2.7).

Pure functions; no I/O. Bit vectors are lists of ints in {0, 1}, MSB first.
"""

from __future__ import annotations

from .bits import U2T_w


def sign_extend(bits: list[int], w_from: int, w_to: int) -> list[int]:
    """Sign-extend a w_from-bit vector to w_to bits (w_to >= w_from).

    CS:APP Figure 2.20: copy the sign bit into every new upper position.
    """
    if w_to < w_from:
        raise ValueError("w_to must be >= w_from for sign extension")
    if len(bits) != w_from:
        raise ValueError("len(bits) must equal w_from")
    sign_bit = bits[0]
    return [sign_bit] * (w_to - w_from) + list(bits)


def zero_extend(bits: list[int], w_from: int, w_to: int) -> list[int]:
    """Zero-extend a w_from-bit vector to w_to bits (w_to >= w_from)."""
    if w_to < w_from:
        raise ValueError("w_to must be >= w_from for zero extension")
    if len(bits) != w_from:
        raise ValueError("len(bits) must equal w_from")
    return [0] * (w_to - w_from) + list(bits)


def truncate(x: int, w_from: int, w_to: int) -> int:
    """Truncate a w_from-bit value to w_to bits (w_to < w_from).

    Returns the low w_to bits interpreted as an *unsigned* integer.
    Re-interpret as signed with U2T_w(result, w_to) when the target is
    a signed type (C cast semantics).
    """
    if w_to >= w_from:
        raise ValueError("w_to must be < w_from for truncation")
    return x & ((1 << w_to) - 1)


def truncate_signed(x: int, w_from: int, w_to: int) -> int:
    """Truncate then reinterpret as signed in w_to bits (C narrowing cast)."""
    return U2T_w(truncate(x, w_from, w_to), w_to)
