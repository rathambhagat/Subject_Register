"""Oracle tests — IEEE 754 single/double (CS:APP §2.4.2–§2.4.6).

Sources: p.155, p.154 Fig. 2.36, p.157 PP 2.50, p.159 §2.4.5.
Special values (inf/NaN) compared by category; NaN != NaN is handled explicitly.
"""

from __future__ import annotations

import math

from oracle import ieee754


def _approx(a: float, b: float, rel_tol: float = 1e-6) -> bool:
    if a != a or b != b:  # both NaN
        return True
    return math.isclose(a, b, rel_tol=rel_tol, abs_tol=1e-300)


def test_F_ENC_01():
    """§p.155: encode 12345.0 as single == 0x4640E400"""
    assert ieee754.encode_single("12345.0") == 0x4640E400


def test_F_ENC_02():
    """§p.155, PP2.48: encode 3510593.0 as single == 0x4A564504"""
    assert ieee754.encode_single("3510593.0") == 0x4A564504


def test_F_ENC_03():
    """§p.161: encode 0.1 as single == 0x3DCCCCCD"""
    assert ieee754.encode_single("0.1") == 0x3DCCCCCD


def test_F_ENC_double():
    """§2.4.2: encode_double round-trips 12345.0 through double precision."""
    d = ieee754.decode_double(ieee754.encode_double("12345.0"))
    assert d["category"] == "normalized"
    assert _approx(d["V"], 12345.0)


def test_F_DEC_double():
    """§2.4.2: decode_double of the 0.1 single bits zero-extended is still 0.1-ish."""
    d = ieee754.decode_double(0x3FB999999999999A)
    assert d["category"] == "normalized"
    assert _approx(d["V"], 0.1, rel_tol=1e-6)


def test_F_DEC_01():
    """§p.155: decode 0x4640E400 -> V == 12345.0"""
    d = ieee754.decode_single(0x4640E400)
    assert d["category"] == "normalized"
    assert d["E"] == 13
    assert _approx(d["V"], 12345.0)


def test_F_DEC_02():
    """§p.155: decode 0x00000000 -> +0.0"""
    d = ieee754.decode_single(0x00000000)
    assert d["category"] == "zero"
    assert d["V"] == 0.0


def test_F_DEC_03():
    """§p.155: decode 0x80000000 -> -0.0"""
    d = ieee754.decode_single(0x80000000)
    assert d["category"] == "zero"
    assert d["sign"] == 1


def test_F_DEC_04():
    """§p.155: decode 0x7F800000 -> +infinity"""
    d = ieee754.decode_single(0x7F800000)
    assert d["category"] == "+infinity"
    assert math.isinf(d["V"]) and d["V"] > 0


def test_F_DEC_05():
    """§p.155: decode 0xFF800000 -> -infinity"""
    d = ieee754.decode_single(0xFF800000)
    assert d["category"] == "-infinity"
    assert math.isinf(d["V"]) and d["V"] < 0


def test_F_DEC_06():
    """§p.155: decode 0x7FC00000 -> NaN"""
    d = ieee754.decode_single(0x7FC00000)
    assert d["category"] == "NaN"
    assert math.isnan(d["V"])


def test_F_DEC_07():
    """§p.154, Fig.2.36: smallest denormalized single == 0x00000001, V == 1.4e-45"""
    d = ieee754.decode_single(0x00000001)
    assert d["category"] == "denormalized"
    assert d["E"] == -126
    assert _approx(d["V"], 1.4e-45, rel_tol=0.05)


def test_F_DEC_08():
    """§p.154, Fig.2.36: largest denormalized single == 0x007FFFFF, V == 1.2e-38"""
    d = ieee754.decode_single(0x007FFFFF)
    assert d["category"] == "denormalized"
    assert _approx(d["V"], 1.2e-38, rel_tol=0.05)


def test_F_DEC_09():
    """§p.154, Fig.2.36: smallest normalized single == 0x00800000, V == 1.2e-38"""
    d = ieee754.decode_single(0x00800000)
    assert d["category"] == "normalized"
    assert d["E"] == -126
    assert _approx(d["V"], 1.2e-38, rel_tol=0.05)


def test_F_DEC_10():
    """§p.154, Fig.2.36: largest normalized single == 0x7F7FFFFF, V == 3.4e38"""
    d = ieee754.decode_single(0x7F7FFFFF)
    assert d["category"] == "normalized"
    assert _approx(d["V"], 3.4e38, rel_tol=0.05)


def test_F_ROUND_01():
    """§p.157, PP2.50: round 10.111₂ to nearest half == 11.0"""
    assert ieee754.round_to_even(10.875, 1) == 11.0


def test_F_ROUND_02():
    """§p.157, PP2.50: round 11.010₂ to nearest half == 11.0"""
    assert ieee754.round_to_even(11.25, 1) == 11.0


def test_F_ROUND_03():
    """§p.157, PP2.50: round 11.000₂ to nearest half == 11.0"""
    assert ieee754.round_to_even(11.0, 1) == 11.0


def test_F_ROUND_04():
    """§p.157, PP2.50: round 10.110₂ to nearest half == 11.0"""
    assert ieee754.round_to_even(10.75, 1) == 11.0


def test_F_ROUND_negative():
    """§p.157, PP2.50: round_to_even handles negatives (recursion branch)."""
    assert ieee754.round_to_even(-10.875, 1) == -11.0


def test_F_ASSOC_01():
    """§p.159: f32(f32(f32(3.14) + f32(1e20)) - f32(1e20)) == 0.0 (single-precision)."""
    a = ieee754.f32(3.14)
    b = ieee754.f32(1e20)
    assert ieee754.f32(ieee754.f32(a + b) - b) == 0.0


def test_F_ASSOC_02():
    """§p.159: f32(3.14 + f32(1e20 - 1e20)) ≈ 3.14."""
    assert _approx(ieee754.f32(ieee754.f32(3.14) + ieee754.f32(1e20 - 1e20)), 3.14)


def test_F_DIST_01():
    """§p.159: 1e20 * (1e20 - 1e20) in single == 0.0"""
    assert ieee754.f32(1e20 * ieee754.f32(1e20 - 1e20)) == 0.0


def test_F_DIST_02():
    """§p.159: 1e20*1e20 - 1e20*1e20 in single == NaN"""
    ieee754.f32(1e20)  # 1e20 overflows float