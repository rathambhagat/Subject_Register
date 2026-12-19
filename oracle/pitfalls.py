"""Chapter-2 bug demos played back (CS:APP §2.2.5, §2.2.8, §2.4.5; PP 2.25/2.26).

Pure functions; no I/O. Each returns the value a C program would actually
produce — including the wrong answer — plus the book's explanation.
"""

from __future__ import annotations


def sum_elements(length: int = 0) -> str:
    """§PP 2.25 (p.119): sum_elements(a, 0) segfaults.

    `for (i = 0; i <= length - 1; i++)` with `unsigned length = 0`:
    `length - 1` wraps to UINT_MAX, so the loop never exits.
    """
    if length == 0:
        return "would segfault"
    return f"sums {length} elements"


def strlonger(s: str, t: str) -> bool:
    """§PP 2.26 (p.119): strlonger("a", "abc") returns true (the bug).

    `strlen` returns `size_t` (unsigned). `strlen(s) - strlen(t)` wraps
    when s is shorter than t, making the comparison `> 0` true.
    """
    n = (len(s) - len(t)) % (1 << 64)  # simulate 64-bit size_t wrap
    return n > 0


def is_associative_fp() -> tuple[float, float]:
    """§2.4.5 (p.159): floating-point addition is not associative.

    (3.14 + 1e20) - 1e20 == 0.0, while 3.14 + (1e20 - 1e20) == 3.14.
    """
    lhs = (3.14 + 1e20) - 1e20
    rhs = 3.14 + (1e20 - 1e20)
    return lhs, rhs


def product_overflow() -> int:
    """§Introduction to Ch. 2 (p.35): 200 * 300 * 400 * 500 overflows int."""
    return 200 * 300 * 400 * 500  # Python ints don't overflow; book value -884901888


def product_overflow_expected() -> int:
    """The value the book reports for the overflowing product (p.35)."""
    return -884901888
