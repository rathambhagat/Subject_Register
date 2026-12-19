"""Subject Register Python oracle — correctness reference for CS:APP Chapter 2.

Modules:
    bits        — B2U_w, B2T_w, U2B_w, T2B_w, T2U_w, U2T_w (§2.2.2–2.2.3)
    extend      — sign_extend, zero_extend, truncate (§2.2.6–2.2.7)
    intmath     — uadd_w, tadd_w, umul_w, tmul_w, shifts (§2.3)
    ieee754     — encode/decode single+double, round_to_even (§2.4.2–2.4.6)
    toyfloat    — 6-bit / 8-bit toy formats (§2.4.3, Figures 2.34/2.35)
    pitfalls    — Chapter-2 bug demos (§2.2.5, §2.2.8, §2.4.5; PP 2.25/2.26)

All functions are pure: no I/O, standard library only.
"""

from __future__ import annotations

from . import bits, extend, intmath, ieee754, toyfloat, pitfalls

__all__ = ["bits", "extend", "intmath", "ieee754", "toyfloat", "pitfalls"]
