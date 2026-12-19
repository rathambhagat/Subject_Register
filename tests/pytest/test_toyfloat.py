"""Oracle tests — toy float formats (CS:APP §2.4.3, Figures 2.34 & 2.35).

6-bit: k=3, n=2, bias=3. 8-bit: k=4, n=3, bias=7.
"""

from __future__ import annotations

import math

from oracle import toyfloat


def test_T6_00():
    """Fig.2.34: 0 00 00 == 0.0"""
    d = toyfloat.decode(0, k=3, n=2, bias=3)
    assert d["category"] == "zero"
    assert d["V"] == 0.0


def test_T6_01():
    """Fig.2.34: 0 00 01 == smallest denormalized"""
    d = toyfloat.decode(1, k=3, n=2, bias=3)
    assert d["category"] == "denormalized"
    assert d["E"] == 1 - 3
    assert d["M"] == 1 / 4
    assert d["V"] == (1 / 4) * (2 ** -2)  # == 1/16


def test_T6_NORM():
    """Fig.2.34: 0 011 00 == 1.0 (exp=bias -> E=0, M=1)"""
    d = toyfloat.decode(0b001100, k=3, n=2, bias=3)
    assert d["category"] == "normalized"
    assert d["E"] == 0
    assert d["V"] == 1.0


def test_T6_MAX():
    """Fig.2.34: largest normalized == 14"""
    d = toyfloat.decode(0b011011, k=3, n=2, bias=3)  # exp=6, frac=3
    assert d["category"] == "normalized"
    assert d["V"] == 14.0


def test_T8_ZERO():
    """Fig.2.35: 0 0000 000 == 0.0"""
    d = toyfloat.decode(0, k=4, n=3, bias=7)
    assert d["category"] == "zero"
    assert d["V"] == 0.0


def test_T8_SMALLEST_DN():
    """Fig.2.35: 0 0000 001 == 1/512"""
    d = toyfloat.decode(1, k=4, n=3, bias=7)
    assert d["category"] == "denormalized"
    assert d["V"] == 1 / 512


def test_T8_LARGEST_DN():
    """Fig.2.35: 0 0000 111 == 7/512"""
    d = toyfloat.decode(7, k=4, n=3, bias=7)
    assert d["category"] == "denormalized"
    assert d["V"] == 7 / 512


def test_T8_SMALLEST_NORM():
    """Fig.2.35: 0 0001 000 == 1/64"""
    d = toyfloat.decode(8, k=4, n=3, bias=7)
    assert d["category"] == "normalized"
    assert d["E"] == 1 - 7
    assert d["V"] == 1 / 64


def test_T8_ONE():
    """Fig.2.35: 0 0111 000 == 1.0"""
    d = toyfloat.decode(0b00111000, k=4, n=3, bias=7)
    assert d["category"] == "normalized"
    assert d["V"] == 1.0


def test_T8_LARGEST_NORM():
    """Fig.2.35: 0 1110 111 == 240.0"""
    d = toyfloat.decode(0b01110111, k=4, n=3, bias=7)
    assert d["category"] == "normalized"
    assert d["V"] == 240.0


def test_T8_INF():
    """Fig.2.35: 0 1111 000 == +infinity"""
    d = toyfloat.decode(0b01111000, k=4, n=3, bias=7)
    assert d["category"] == "+infinity"
    assert math.isinf(d["V"]) and d["V"] > 0


def test_T8_NAN():
    """Fig.2.35: 0 1111 001 == NaN"""
    d = toyfloat.decode(0b01111001, k=4, n=3, bias=7)
    assert d["category"] == "NaN"
    assert math.isnan(d["V"])


def test_T8_SMOOTH():
    """§p.154: largest denormalized + one ULP == smallest normalized (gradual underflow)."""
    largest_dn = toyfloat.decode(0b00000111, k=4, n=3, bias=7)["V"]  # 7/512
    smallest_norm = toyfloat.decode(0b00001000, k=4, n=3, bias=7)["V"]  # 1/64
    ulp = 2 ** (-6 - 3)  # 2^(E - n) at denormalized E=-6, n=3
    assert largest_dn + ulp == smallest_norm
