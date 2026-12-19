"""Oracle tests — sign extension, zero extension, truncation (CS:APP §2.2.6–§2.2.7).

Sources: Fig. 2.20 (p.114), PP 2.22 (p.115), PP 2.24 (p.118).
Exhaustive truncation test is a property test.
"""

from __future__ import annotations

from oracle import bits, extend


def test_SE_01():
    """§p.114, Fig.2.20: sign-extend [1,0,1] (w=3) -> w=4 == [1,1,0,1] (-3)"""
    assert extend.sign_extend([1, 0, 1], 3, 4) == [1, 1, 0, 1]
    assert bits.B2T_w(extend.sign_extend([1, 0, 1], 3, 4)) == -3


def test_SE_02():
    """§p.114, Fig.2.20: sign-extend [1,1,1] (w=3) -> w=4 == [1,1,1,1] (-1)"""
    assert extend.sign_extend([1, 1, 1], 3, 4) == [1, 1, 1, 1]
    assert bits.B2T_w(extend.sign_extend([1, 1, 1], 3, 4)) == -1


def test_SE_03():
    """§p.115, PP2.22: sign-extend [1,1,0,0] -> w=5 == [1,1,1,0,0] (-4)"""
    assert extend.sign_extend([1, 1, 0, 0], 4, 5) == [1, 1, 1, 0, 0]


def test_SE_04():
    """§p.115, PP2.22: sign-extend [1,1,0,0] -> w=6 == [1,1,1,1,0,0] (-4)"""
    assert extend.sign_extend([1, 1, 0, 0], 4, 6) == [1, 1, 1, 1, 0, 0]


def test_ZE_01():
    """§p.114: zero-extend [1,0,0,1] (w=4) -> w=8 == [0,0,0,0,1,0,0,1]"""
    assert extend.zero_extend([1, 0, 0, 1], 4, 8) == [0, 0, 0, 0, 1, 0, 0, 1]


def test_TR_01():
    """§p.117: truncate 53191 (int32) -> short16 == -12345 (C narrowing cast)"""
    assert extend.truncate_signed(53191, 32, 16) == -12345


def test_TR_02():
    """§p.118, PP2.24: truncate 0xC (4-bit) -> 3-bit unsigned == 4"""
    assert extend.truncate(0xC, 4, 3) == 4


def test_TR_03():
    """§p.118, PP2.24: truncate 0xC (4-bit) -> 3-bit value == 4 ([100])"""
    assert extend.truncate(0xC, 4, 3) == 4


def test_TR_04():
    """§p.118, PP2.24: truncate 0xE (4-bit) -> 3-bit value == 6 ([110])"""
    assert extend.truncate(0xE, 4, 3) == 6


def test_TR_exhaustive_8_to_4():
    """property: truncating any 8-bit value to 4 bits == x mod 16 (exhaustive 256)."""
    for i in range(256):
        assert extend.truncate(i, 8, 4) == i % 16
