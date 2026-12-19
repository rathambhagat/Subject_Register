"""Oracle tests — integer arithmetic (CS:APP §2.3).

Sources: Eq. 2.11 (p.121), Fig. 2.25 (p.126), Eq. 2.12/2.15,
Fig. 2.27 (p.133), Fig. 2.28/2.29/2.30 (p.141-143).
Overflow-detection tests are property tests.
"""

from __future__ import annotations

from oracle import bits, intmath


def test_ADD_01():
    """§p.121, Eq.2.11: 9 +u₄ 12 == 5 (unsigned overflow)"""
    assert intmath.uadd_w(9, 12, 4) == 5


def test_ADD_02():
    """§p.126, Fig.2.25 case 1: -8 +t₄ -5 == 3 (negative overflow)"""
    assert intmath.tadd_w(-8, -5, 4) == 3


def test_ADD_03():
    """§p.126, Fig.2.25 case 2: -8 +t₄ 5 == -3 (normal)"""
    assert intmath.tadd_w(-8, 5, 4) == -3


def test_ADD_04():
    """§p.126, Fig.2.25 case 3: 2 +t₄ 5 == 7 (normal)"""
    assert intmath.tadd_w(2, 5, 4) == 7


def test_ADD_05():
    """§p.126, Fig.2.25 case 4: 5 +t₄ 5 == -6 (positive overflow)"""
    assert intmath.tadd_w(5, 5, 4) == -6


def test_ADD_overflow_unsigned_property():
    """property: unsigned overflow iff sum < x, exhaustive for w in {4,8}, sampled for w in {16,32}."""
    import random
    random.seed(1234)
    for w in (4, 8):
        for x in range(1 << w):
            for y in range(1 << w):
                s = intmath.uadd_w(x, y, w)
                assert intmath.uadd_overflow(x, y, w) == (s < x)
    for w in (16, 32):
        for _ in range(2000):
            x = random.randrange(1 << w)
            y = random.randrange(1 << w)
            s = intmath.uadd_w(x, y, w)
            assert intmath.uadd_overflow(x, y, w) == (s < x)


def test_ADD_overflow_twos_comp_property():
    """property: two's-complement overflow detection, exhaustive w in {4,8}, sampled w=16."""
    import random
    random.seed(1234)
    for w in (4, 8):
        lo, hi = bits.TMin_w(w), bits.TMax_w(w)
        for x in range(lo, hi + 1):
            for y in range(lo, hi + 1):
                s = intmath.tadd_w(x, y, w)
                same_sign = (x ^ y) >= 0
                result_differs = (x ^ s) < 0
                assert intmath.tadd_overflow(x, y, w) == (same_sign and result_differs)
    lo, hi = bits.TMin_w(16), bits.TMax_w(16)
    for _ in range(2000):
        x = random.randrange(lo, hi + 1)
        y = random.randrange(lo, hi + 1)
        s = intmath.tadd_w(x, y, 16)
        same_sign = (x ^ y) >= 0
        result_differs = (x ^ s) < 0
        assert intmath.tadd_overflow(x, y, 16) == (same_sign and result_differs)


def test_NEG_01():
    """§Eq.2.15: -t₄ TMin_4 == TMin_4 == -8"""
    assert intmath.tneg_w(bits.TMin_w(4), 4) == -8


def test_NEG_02():
    """§Eq.2.12: -u₄ 0 == 0"""
    assert intmath.uneg_w(0, 4) == 0


def test_NEG_03():
    """§Eq.2.12: -u₄ 1 == 15"""
    assert intmath.uneg_w(1, 4) == 15


def test_MUL_01():
    """§p.133, Fig.2.27: unsigned [1,0,1] * [0,1,1] (3-bit) == 7"""
    assert intmath.umul_w(5, 3, 3) == 7


def test_MUL_02():
    """§p.133, Fig.2.27: signed [1,0,1] * [0,1,1] (3-bit) == -1"""
    assert intmath.tmul_w(5, 3, 3) == -1


def test_MUL_03():
    """§p.133, Fig.2.27: unsigned [1,0,0] * [1,1,1] (3-bit) == 4"""
    assert intmath.umul_w(4, 7, 3) == 4


def test_MUL_04():
    """§p.133, Fig.2.27: signed [1,0,0] * [1,1,1] (3-bit) == -4"""
    assert intmath.tmul_w(4, 7, 3) == -4


def test_DIV_01():
    """§p.141, Fig.2.28: 12340 >>u 0 == 12340"""
    assert intmath.ushr_w(12340, 0, 32) == 12340


def test_DIV_02():
    """§p.141, Fig.2.28: 12340 >>u 4 == 771"""
    assert intmath.ushr_w(12340, 4, 32) == 771


def test_DIV_03():
    """§p.142, Fig.2.29: -12340 >>arith 4 == -772 (rounds down)"""
    assert intmath.ashift_w(-12340, 4, 32) == -772


def test_DIV_04():
    """§p.143, Fig.2.30: -12340 / 16 toward zero == -771"""
    assert intmath.idiv_w(-12340, 16) == -771
