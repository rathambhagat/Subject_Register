"""Toy floating-point formats (CS:APP §2.4.3, Figures 2.34 & 2.35).

The book's hypothetical 6-bit (k=3, n=2, bias=3) and 8-bit
(k=4, n=3, bias=7) formats. Pure functions; no I/O.
"""

from __future__ import annotations

# (name, k exponent bits, n fraction bits, bias)
FORMATS = {
    "6-bit": {"k": 3, "n": 2, "bias": 3},
    "8-bit": {"k": 4, "n": 3, "bias": 7},
}


def decode(bits: int, k: int, n: int, bias: int) -> dict:
    """Decode a toy float bit pattern (CS:APP §2.4.3, Figures 2.34/2.35).

    Layout: 1 sign bit | k exponent bits | n fraction bits (MSB first).
    """
    total = 1 + k + n
    if not (0 <= bits < (1 << total)):
        raise ValueError(f"bits {bits} out of range for {total}-bit toy float")

    sign = (bits >> (k + n)) & 1
    exp = (bits >> n) & ((1 << k) - 1)
    frac = bits & ((1 << n) - 1)
    exp_all_ones = exp == (1 << k) - 1

    if exp == 0:
        E = 1 - bias
        M = frac / (2 ** n)
        if frac == 0:
            category = "zero"
            V = 0.0
        else:
            category = "denormalized"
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
        M = 1 + frac / (2 ** n)
        V = ((-1) ** sign) * M * (2 ** E)

    return {
        "sign": sign,
        "exp_field": exp,
        "frac_field": frac,
        "E": E,
        "M": M,
        "V": V,
        "category": category,
        "bits": total,
    }


def encode(value: float, k: int, n: int, bias: int) -> int:
    """Encode a real value into the nearest toy float (round-to-nearest-even)."""
    # Exhaustive search over all representable patterns; pick nearest.
    total = 1 + k + n
    best_bits = 0
    best_err = float("inf")
    for candidate in range(1 << total):
        decoded = decode(candidate, k, n, bias)
        v = decoded["V"]
        if v != v:  # NaN
            continue
        err = abs(value - v)
        if err < best_err:
            best_err = err
            best_bits = candidate
    return best_bits


def representable_values(k: int, n: int, bias: int) -> list[float]:
    """All finite representable values of the format, in ascending order."""
    total = 1 + k + n
    vals = []
    for candidate in range(1 << total):
        decoded = decode(candidate, k, n, bias)
        v = decoded["V"]
        if v == v and abs(v) != float("inf"):
            vals.append(v)
    return sorted(set(vals))
