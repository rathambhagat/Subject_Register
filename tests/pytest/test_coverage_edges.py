"""Edge-case tests that close the remaining coverage gaps on the oracle modules.

Covers ValueError guard branches and the toyfloat encode/representable helpers.
Every test cites its source section.
"""

from __future__ import annotations

import math

import pytest

from oracle import bits, extend, ieee754, intmath, pitfalls, toyfloat


def test_B2T_empty_bits():
    """§Eq. 2.3: B2T_w of an empty vector is 0 (guard branch)."""
    assert bits.B2T_w([]) == 0


def test_U2B_w_out_of_range():
    """§Eq. 2.4: U2B_w raises on a value outside the w-bit unsigned range."""
    with pytest.raises(ValueError):
        bits.U2B_w(16, 4)


def test_U2T_w_out_of_range():
    """§Eq. 2.7: U2T_w raises on a value outside the w-bit unsigned range."""
    with pytest.raises(ValueError):
        bits.U2T_w(16, 4)


def test_T2B_w_round_trip():
    """§Eq. 2.6: T2B_w(-5, 4) == [1,0,1,1]."""
    assert bits.T2B_w(-5, 4) == [1, 0, 1, 1]


def test_sign_extend_w_to_less_raises():
    """§2.2.6: sign_extend requires w_to >= w_from."""
    with pytest.raises(ValueError):
        extend.sign_extend([1, 0], 2, 1)


def test_sign_extend_len_mismatch_raises():
    """§2.2.6: sign_extend requires len(bits) == w_from."""
    with pytest.raises(ValueError):
        extend.sign_extend([1, 0, 1], 2, 4)


def test_zero_extend_w_to_less_raises():
    """§2.2.6: zero_extend requires w_to >= w_from."""
    with pytest.raises(ValueError):
        extend.zero_extend([1, 0], 2, 1)


def test_zero_extend_len_mismatch_raises():
    """§2.2.6: zero_extend requires len(bits) == w_from."""
    with pytest.raises(ValueError):
        extend.zero_extend([1, 0, 1], 2, 4)


def test_truncate_w_to_ge_raises():
    """§2.2.7: truncate requires w_to < w_from."""
    with pytest.raises(ValueError):
        extend.truncate(5, 4, 4)


def test_ieee754_unknown_format_raises():
    """§2.4.2: encode/decode reject an unknown format name."""
    with pytest.raises(ValueError):
        ieee754.encode("1.0", "half")
    with pytest.raises(ValueError):
        ieee754.decode(0, "half")


def test_ieee754_f64():
    """§2.4.2: f64 is the identity for double-precision."""
    assert ieee754.f64(1.5) == 1.5


def test_sum_elements_nonzero():
    """§PP 2.25 (p.119): sum_elements with a positive length reports the count."""
    assert pitfalls.sum_elements(5) == "sums 5 elements"


def test_strlonger_equal_lengths():
    """§PP 2.26 (p.119): strlonger with equal lengths returns false."""
    assert pitfalls.strlonger("abc", "abc") is False


def test_toyfloat_decode_invalid_bits_raises():
    """§2.4.3: decode raises on a bit pattern outside the format width."""
    with pytest.raises(ValueError):
        toyfloat.decode(64, k=3, n=2, bias=3)  # 6-bit max is 63


def test_toyfloat_encode_round_trip():
    """§2.4.3: encode(1.0, 8-bit) decodes back to 1.0."""
    bits_ = toyfloat.encode(1.0, k=4, n=3, bias=7)
    assert toyfloat.decode(bits_, k=4, n=3, bias=7)["V"] == 1.0


def test_toyfloat_representable_values_sorted():
    """§2.4.3: representable_values returns a sorted list of finite values."""
    vals = toyfloat.representable_values(k=4, n=3, bias=7)
    assert vals == sorted(vals)
    assert 0.0 in vals
    assert 1.0 in vals
    assert 240.0 in vals
    assert not any(math.isinf(v) or math.isnan(v) for v in vals)


def test_intmath_tneg_overflow():
    """§Eq.2.15: -t₄ TMin_4 == TMin_4 == -8 (negation overflow)."""
    assert intmath.tneg_w(-8, 4) == -8


def test_intmath_tneg_positive():
    """§Eq.2.12: -t₄ 7 == -7 in 4-bit two's complement."""
    assert intmath.tneg_w(7, 4) == -7
