"""Oracle tests — Chapter-2 pitfalls (CS:APP §2.2.5, §2.2.8, §2.4.5; PP 2.25/2.26).

Each asserts the value a C program would actually produce, including the wrong answer.
"""

from __future__ import annotations

from oracle import pitfalls


def test_sum_elements_length_0():
    """§PP 2.25 (p.119): sum_elements(a, 0) would segfault (length-1 wraps to UINT_MAX)."""
    assert pitfalls.sum_elements(0) == "would segfault"


def test_strlonger_short_s():
    """§PP 2.26 (p.119): strlonger("a", "abc") returns true (unsigned subtraction wraps)."""
    assert pitfalls.strlonger("a", "abc") is True
    assert pitfalls.strlonger("abc", "a") is True  # correct case


def test_is_associative_fp():
    """§2.4.5 (p.159): (3.14+1e20)-1e20 == 0.0, 3.14+(1e20-1e20) == 3.14."""
    lhs, rhs = pitfalls.is_associative_fp()
    assert lhs == 0.0
    assert rhs == 3.14


def test_product_overflow():
    """§Introduction to Ch. 2 (p.35): 200*300*400*500 overflows int to -884,901,888."""
    assert pitfalls.product_overflow_expected() == -884901888
