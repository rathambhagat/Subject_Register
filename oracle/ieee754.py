"""IEEE 754 single/double-precision encode/decode (CS:APP §2.4.2–§2.4.6).

Pure functions; no I/O. Uses only the standard library (struct, math).
The bit layout follows the book's Figure 2.36.
"""

from __future__ import annotations

import math
import struct

SINGLE = "single"   # 1 sign, 8 exponent, 23 fraction, bias 127
DOUBLE = "double"   # 1 sign, 11 exponent, 52 fraction, bias 1023

_FORMATS = {
    SINGLE: {"exp_bits": 8, "frac_bits": 23, "bias": 127, "fmt": ">f"},
    DOUBLE: {"exp_bits": 11, "frac_bits": 52, "bias": 1023, "fmt": ">d"},
}


def _fmt(name: str) -> dict:
    if name not in _FORMATS:
        raise ValueError(f"unknown format {name!r}; expected 'single' or 'double'")
    return _FORMATS[name]


def encode_single(decimal_str: str) -> int:
    """Encode a decimal string as IEEE 754 single-precision bits (32-bit int).

    CS:APP §2.4.2. Rounding is round-to-nearest-even, handled by the hardware
    IEEE-754 encoder exposed via struct.
    """
    return encode(decimal_str, SINGLE)


def encode_double(decimal_str: str) -> int:
    """Encode a decimal string as IEEE 754 double-precision bits (64-bit int)."""
    return encode(decimal_str, DOUBLE)


def encode(decimal_str: str, name: str) -> int:
    fmt = _fmt(name)
    value = float(decimal_str)
    packed = struct.pack(fmt["fmt"], value)  # big-endian float
    return int.from_bytes(packed, "big")


def f32(x: float) -> float:
    """Round a Python double to IEEE 754 single-precision (float32)."""
    return struct.unpack(">f", struct.pack(">f", x))[0]


def f64(x: float) -> float:
    """Identity for double-precision (keeps intent explicit)."""
    return float(x)


def decode_single(bits32: int) -> dict:
    """Decode 32-bit IEEE 754 single-precision bits into fields (CS:APP Fig. 2.36)."""
    return decode(bits32, SINGLE)


def decode_double(bits64: int) -> dict:
    """Decode 64-bit IEEE 754 double-precision bits into fields."""
    return decode(bits64, DOUBLE)


def decode(bits: int, name: str) -> dict:
    fmt = _fmt(name)
    exp_bits = fmt["exp_bits"]
    frac_bits = fmt["frac_bits"]
    bias = fmt["bias"]
    1 + exp_bits + frac_bits

    sign = (bits >> (exp_bits + frac_bits)) & 1
    exp = (bits >> frac_bits) & ((1 << exp_bits) - 1)
    frac = bits & ((1 << frac_bits) - 1)
    exp_all_ones = exp == (1 << exp_bits) - 1

    if exp == 0 and frac == 0:
        category = "zero"
        E = 1 - bias
        M = 0.0
        V = 0.0
    elif exp == 0:
        category = "denormalized"
        E = 1 - bias
        M = frac / (2 ** frac_bits)
        V = ((-1) ** sign) * M * (2 ** E)
    elif exp_all_ones and frac == 0:
        category = "+infinity" if sign == 0 else "-infinity"
        E = None
        M = None
        V = float("inf") if sign == 0 else float("-inf")
    elif exp_all_ones:
        category = "NaN"
        E = None
        M = None
        V = float("nan")
    else:
        category = "normalized"
        E = exp - bias
        M = 1 + frac / (2 ** frac_bits)
        V = ((-1) ** sign) * M * (2 ** E)

    return {
        "sign": sign,
        "exp_field": exp,
        "frac_field": frac,
        "E": E,
        "M": M,
        "V": V,
        "category": category,
    }


def round_to_even(value: float, frac_bits: int) -> float:
    """Round-to-nearest-even to frac_bits fractional binary places (CS:APP §2.4.4)."""
    if value < 0:
        return -round_to_even(-value, frac_bits)
    scale = 2 ** frac_bits
    scaled = value * scale
    floor = math.floor(scaled)
    remainder = scaled - floor
    if remainder > 0.5 or (remainder == 0.5 and floor % 2 == 1):
        floor += 1
    return floor / scale
