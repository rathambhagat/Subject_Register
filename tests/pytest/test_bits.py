"""Oracle tests — bit encodings (CS:APP §2.2.2, §2.2.3).

Every value test cites a source: equation, page, or figure. Exhaustive
tests over 8 bits are labeled property tests.
"""

from __future__ import annotations

from oracle import bits

# --- B2U (Equation 2.2) ---

def test_B2U_01():
    """§Eq. 2.2: B2U_4([0,0,0,1]) == 1"""
    assert bits.B2U_w([0, 0, 0, 1]) == 1


def test_B2U_02():
    """§Eq. 2.2: B2U_4([0,1,0,1]) == 5"""
    assert bits.B2U_w([0, 1, 0, 1]) == 5


def test_B2U_03():
    """§Eq. 2.2: B2U_4([1,0,1,1]) == 11"""
    assert bits.B2U_w([1, 0, 1, 1]) == 11


def test_B2U_04():
    """§Eq. 2.2: B2U_4([1,1,1,1]) == 15"""
    assert bits.B2U_w([1, 1, 1, 1]) == 15


def test_B2U_exhaustive_8bit():
    """property: B2U_8 is a bijection onto 0..255 over all 256 patterns."""
    seen = set()
    for i in range(256):
        p = [(i >> (7 - j)) & 1 for j in range(8)]
        assert bits.B2U_w(p) == i
        seen.add(i)
    assert seen == set(range(256))


# --- B2T (Equation 2.3) ---

def test_B2T_01():
    """§Eq. 2.3: B2T_4([0,0,0,1]) == 1"""
    assert bits.B2T_w([0, 0, 0, 1]) == 1


def test_B2T_02():
    """§Eq. 2.3: B2T_4([0,1,0,1]) == 5"""
    assert bits.B2T_w([0, 1, 0, 1]) == 5


def test_B2T_03():
    """§Eq. 2.3: B2T_4([1,0,1,1]) == -5"""
    assert bits.B2T_w([1, 0, 1, 1]) == -5


def test_B2T_04():
    """§Eq. 2.3: B2T_4([1,1,1,1]) == -1"""
    assert bits.B2T_w([1, 1, 1, 1]) == -1


def test_B2T_05():
    """§p.101: B2T_4([1,0,0,0]) == TMin_4 == -8"""
    assert bits.B2T_w([1, 0, 0, 0]) == -8


def test_B2T_06():
    """§p.101: B2T_4([0,1,1,1]) == TMax_4 == 7"""
    assert bits.B2T_w([0, 1, 1, 1]) == 7


def test_B2T_exhaustive_8bit():
    """property: B2T_8 is a bijection onto -128..127 over all 256 patterns."""
    for i in range(256):
        p = [(i >> (7 - j)) & 1 for j in range(8)]
        assert bits.B2T_w(p) == bits.U2T_w(i, 8)


# --- Ranges (p.102) ---

def test_UMax_32():
    """§p.102: UMax_32 == 4294967295"""
    assert bits.UMax_w(32) == 4294967295


def test_TMin_32():
    """§p.102: TMin_32 == -2147483648"""
    assert bits.TMin_w(32) == -2147483648


def test_TMax_32():
    """§p.102: TMax_32 == 2147483647"""
    assert bits.TMax_w(32) == 2147483647
