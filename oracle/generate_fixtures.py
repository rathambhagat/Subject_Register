"""Generate web/fixtures/fixtures.json from the Python oracle.

Single source of truth for "this input → that output". Consumed by the JS
frontend (at runtime) and by the Playwright / pytest fixture tests.

Run:  python oracle/generate_fixtures.py
"""

from __future__ import annotations

import json
import math
import os
import struct
from datetime import datetime, timezone

from oracle import bits, extend, intmath, ieee754, toyfloat, pitfalls

FIXTURES_PATH = os.path.join(os.path.dirname(__file__), "..", "web", "fixtures", "fixtures.json")


def _b2u_examples(w: int, patterns: list[list[int]]) -> list[dict]:
    return [{"in": p, "out": bits.B2U_w(p), "src": "§Eq.2.2"} for p in patterns]


def _b2t_examples(w: int, patterns: list[list[int]]) -> list[dict]:
    return [{"in": p, "out": bits.B2T_w(p), "src": "§Eq.2.3"} for p in patterns]


def build() -> dict:
    # --- §2.2.2 / §2.2.3 encodings ---
    b2u_4 = _b2u_examples(4, [[0, 0, 0, 1], [0, 1, 0, 1], [1, 0, 1, 1], [1, 1, 1, 1]])
    b2t_4 = _b2t_examples(4, [[0, 0, 0, 1], [0, 1, 0, 1], [1, 0, 1, 1], [1, 1, 1, 1]])
    b2t_4 += [{"in": [1, 0, 0, 0], "out": -8, "src": "§p.101"},
              {"in": [0, 1, 1, 1], "out": 7, "src": "§p.101"}]

    # exhaustive 8-bit bijections
    b2u_8 = [{"in": [(i >> (7 - j)) & 1 for j in range(8)], "out": i, "src": "property"} for i in range(256)]
    b2t_8 = [{"in": [(i >> (7 - j)) & 1 for j in range(8)],
              "out": bits.U2T_w(i, 8), "src": "property"} for i in range(256)]

    ranges = [
        {"in": 32, "out": bits.UMax_w(32), "src": "§p.102"},
        {"in": 32, "out": bits.TMin_w(32), "src": "§p.102"},
        {"in": 32, "out": bits.TMax_w(32), "src": "§p.102"},
    ]

    # --- §2.2.6 / §2.2.7 extension & truncation ---
    extend_tests = [
        {"in": [1, 0, 1], "w_from": 3, "w_to": 4, "out": extend.sign_extend([1, 0, 1], 3, 4), "src": "§p.114, Fig.2.20"},
        {"in": [1, 1, 1], "w_from": 3, "w_to": 4, "out": extend.sign_extend([1, 1, 1], 3, 4), "src": "§p.114, Fig.2.20"},
        {"in": [1, 1, 0, 0], "w_from": 4, "w_to": 5, "out": extend.sign_extend([1, 1, 0, 0], 4, 5), "src": "§p.115, PP2.22"},
        {"in": [1, 1, 0, 0], "w_from": 4, "w_to": 6, "out": extend.sign_extend([1, 1, 0, 0], 4, 6), "src": "§p.115, PP2.22"},
        {"in": [1, 0, 0, 1], "w_from": 4, "w_to": 8, "out": extend.zero_extend([1, 0, 0, 1], 4, 8), "src": "§p.114"},
    ]
    truncate_tests = [
        {"in": 53191, "w_from": 32, "w_to": 16, "out": extend.truncate_signed(53191, 32, 16), "src": "§p.117"},
        {"in": 0xC, "w_from": 4, "w_to": 3, "out": extend.truncate(0xC, 4, 3), "src": "§p.118, PP2.24"},
        {"in": 0xC, "w_from": 4, "w_to": 3, "out": extend.truncate(0xC, 4, 3), "src": "§p.118, PP2.24"},
        {"in": 0xE, "w_from": 4, "w_to": 3, "out": extend.truncate(0xE, 4, 3), "src": "§p.118, PP2.24"},
    ]
    truncate_exhaustive = [
        {"in": i, "w_from": 8, "w_to": 4, "out": extend.truncate(i, 8, 4), "src": "property"}
        for i in range(256)
    ]

    # --- §2.3 integer arithmetic ---
    intmath_tests = [
        {"in": [9, 12], "w": 4, "op": "uadd", "out": intmath.uadd_w(9, 12, 4), "src": "§p.121, Eq.2.11"},
        {"in": [-8, -5], "w": 4, "op": "tadd", "out": intmath.tadd_w(-8, -5, 4), "src": "§p.126, Fig.2.25 case 1"},
        {"in": [-8, 5], "w": 4, "op": "tadd", "out": intmath.tadd_w(-8, 5, 4), "src": "§p.126, Fig.2.25 case 2"},
        {"in": [2, 5], "w": 4, "op": "tadd", "out": intmath.tadd_w(2, 5, 4), "src": "§p.126, Fig.2.25 case 3"},
        {"in": [5, 5], "w": 4, "op": "tadd", "out": intmath.tadd_w(5, 5, 4), "src": "§p.126, Fig.2.25 case 4"},
        {"in": [-8], "w": 4, "op": "tneg", "out": intmath.tneg_w(-8, 4), "src": "§Eq.2.15"},
        {"in": [0], "w": 4, "op": "uneg", "out": intmath.uneg_w(0, 4), "src": "§Eq.2.12"},
        {"in": [1], "w": 4, "op": "uneg", "out": intmath.uneg_w(1, 4), "src": "§Eq.2.12"},
    ]
    mul_tests = [
        {"in": [5, 3], "w": 3, "op": "umul", "out": intmath.umul_w(5, 3, 3), "src": "§p.133, Fig.2.27"},
        {"in": [5, 3], "w": 3, "op": "tmul", "out": intmath.tmul_w(5, 3, 3), "src": "§p.133, Fig.2.27"},
        {"in": [4, 7], "w": 3, "op": "umul", "out": intmath.umul_w(4, 7, 3), "src": "§p.133, Fig.2.27"},
        {"in": [4, 7], "w": 3, "op": "tmul", "out": intmath.tmul_w(4, 7, 3), "src": "§p.133, Fig.2.27"},
    ]
    div_tests = [
        {"in": [12340, 0], "op": "ushr", "out": intmath.ushr_w(12340, 0, 32), "src": "§p.141, Fig.2.28"},
        {"in": [12340, 4], "op": "ushr", "out": intmath.ushr_w(12340, 4, 32), "src": "§p.141, Fig.2.28"},
        {"in": [-12340, 4], "w": 32, "op": "ashift", "out": intmath.ashift_w(-12340, 4, 32), "src": "§p.142, Fig.2.29"},
        {"in": [-12340, 16], "op": "idiv", "out": intmath.idiv_w(-12340, 16), "src": "§p.143, Fig.2.30"},
    ]

    # --- §2.4 IEEE 754 ---
    ieee_examples = [
        {"decimal": "12345.0", "hex": "0x%08X" % ieee754.encode_single("12345.0"), "src": "§p.155"},
        {"decimal": "3510593.0", "hex": "0x%08X" % ieee754.encode_single("3510593.0"), "src": "§p.155, PP2.48"},
        {"decimal": "0.1", "hex": "0x%08X" % ieee754.encode_single("0.1"), "src": "§2.4.2"},
    ]
    ieee_decode = [
        {"hex": "0x4640E400", "out": ieee754.decode_single(0x4640E400), "src": "§p.155"},
        {"hex": "0x00000000", "out": ieee754.decode_single(0x00000000), "src": "§p.155"},
        {"hex": "0x80000000", "out": ieee754.decode_single(0x80000000), "src": "§p.155"},
        {"hex": "0x7F800000", "out": ieee754.decode_single(0x7F800000), "src": "§p.155"},
        {"hex": "0xFF800000", "out": ieee754.decode_single(0xFF800000), "src": "§p.155"},
        {"hex": "0x7FC00000", "out": ieee754.decode_single(0x7FC00000), "src": "§p.155"},
        {"hex": "0x00000001", "out": ieee754.decode_single(0x00000001), "src": "§p.154, Fig.2.36"},
        {"hex": "0x007FFFFF", "out": ieee754.decode_single(0x007FFFFF), "src": "§p.154, Fig.2.36"},
        {"hex": "0x00800000", "out": ieee754.decode_single(0x00800000), "src": "§p.154, Fig.2.36"},
        {"hex": "0x7F7FFFFF", "out": ieee754.decode_single(0x7F7FFFFF), "src": "§p.154, Fig.2.36"},
    ]
    # Make decode outputs JSON-serializable (NaN/inf → strings)
    serializable_decode = []
    for entry in ieee_decode:
        out = entry["out"]
        serializable_decode.append({
            "hex": entry["hex"],
            "out": {
                "sign": out["sign"],
                "exp_field": out["exp_field"],
                "frac_field": out["frac_field"],
                "E": out["E"],
                "M": None if out["M"] is None or (isinstance(out["M"], float) and math.isnan(out["M"])) else out["M"],
                "V": None if out["V"] is None or (isinstance(out["V"], float) and math.isnan(out["V"])) else (
                    "Infinity" if out["V"] == float("inf") else
                    "-Infinity" if out["V"] == float("-inf") else out["V"]
                ),
                "category": out["category"],
            },
            "src": entry["src"],
        })

    ieee_round = [
        {"in": "10.111₂", "frac_bits": 1, "out": ieee754.round_to_even(10.875, 1), "src": "§p.157, PP2.50"},
        {"in": "11.010₂", "frac_bits": 1, "out": ieee754.round_to_even(11.25, 1), "src": "§p.157, PP2.50"},
        {"in": "11.000₂", "frac_bits": 1, "out": ieee754.round_to_even(11.0, 1), "src": "§p.157, PP2.50"},
        {"in": "10.110₂", "frac_bits": 1, "out": ieee754.round_to_even(10.75, 1), "src": "§p.157, PP2.50"},
    ]

    # --- toy floats (Figures 2.34 / 2.35) ---
    toy_6bit = []
    for candidate in range(64):
        decoded = toyfloat.decode(candidate, k=3, n=2, bias=3)
        toy_6bit.append({
            "bits": candidate,
            "hex": "0x%02X" % candidate,
            "decoded": {k_: (None if v is None or (isinstance(v, float) and v != v)
                           else ("Infinity" if v == float("inf") else
                                 "-Infinity" if v == float("-inf") else v))
                        for k_, v in decoded.items() if k_ != "bits"},
        })
    toy_8bit = []
    for candidate in range(256):
        decoded = toyfloat.decode(candidate, k=4, n=3, bias=7)
        toy_8bit.append({
            "bits": candidate,
            "hex": "0x%02X" % candidate,
            "decoded": {k_: (None if v is None or (isinstance(v, float) and v != v)
                             else ("Infinity" if v == float("inf") else
                                   "-Infinity" if v == float("-inf") else v))
                        for k_, v in decoded.items() if k_ != "bits"},
        })

    # --- pitfalls ---
    pitfalls_data = {
        "sum_elements_length_0": {"would": "segfault", "src": "§PP2.25"},
        "strlonger_short_s": {"returns": pitfalls.strlonger("a", "abc"), "should": False, "src": "§PP2.26"},
        "fp_assoc": {"lhs": pitfalls.is_associative_fp()[0], "rhs": pitfalls.is_associative_fp()[1], "src": "§2.4.5"},
        "product_overflow": {"got": pitfalls.product_overflow(), "expected": pitfalls.product_overflow_expected(), "src": "§intro p.35"},
    }

    return {
        "meta": {
            "generated": datetime.now(timezone.utc).isoformat(),
            "oracle_version": "1.0.0",
        },
        "B2U_4": b2u_4,
        "B2T_4": b2t_4,
        "B2U_8": b2u_8,
        "B2T_8": b2t_8,
        "RANGE": ranges,
        "EXTEND": extend_tests,
        "TRUNCATE": truncate_tests,
        "TRUNCATE_EXHAUSTIVE": truncate_exhaustive,
        "INTMATH": intmath_tests,
        "MUL": mul_tests,
        "DIV": div_tests,
        "IEEE754_SINGLE_EXAMPLES": ieee_examples,
        "IEEE754_SINGLE_DECODE": serializable_decode,
        "IEEE754_ROUND": ieee_round,
        "TOY_6BIT": toy_6bit,
        "TOY_8BIT": toy_8bit,
        "PITFALLS": pitfalls_data,
    }


def main() -> None:
    os.makedirs(os.path.dirname(FIXTURES_PATH), exist_ok=True)
    data = build()
    with open(FIXTURES_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"Wrote {FIXTURES_PATH}")


if __name__ == "__main__":
    main()
