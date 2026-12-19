# P5 — Test Cases

The test suite has three layers, all derived from the book:

1. **Oracle tests (`pytest`)** — verify each bit-level primitive against the book's worked examples.
2. **Fixture tests** — verify `web/fixtures/fixtures.json` matches the current oracle output.
3. **UI tests (`playwright`)** — verify each panel renders correctly and cross-highlight works.

**Editorial rule:** every test that checks a specific value must cite a page, equation, figure, or practice-problem number. If a test cannot be cited from the book, it must be a *property* test (identity, round-trip, exhaustive over a small width) and be labeled as such.

---

## Layer 1 — Oracle tests

### `test_bits.py` — encodings `[§2.2.2, §2.2.3]`

| ID | Source | Test | Expected |
|---|---|---|---|
| B2U-01 | §Eq. 2.2 | `B2U_4([0,0,0,1])` | `1` |
| B2U-02 | §Eq. 2.2 | `B2U_4([0,1,0,1])` | `5` |
| B2U-03 | §Eq. 2.2 | `B2U_4([1,0,1,1])` | `11` |
| B2U-04 | §Eq. 2.2 | `B2U_4([1,1,1,1])` | `15` |
| B2T-01 | §Eq. 2.3 | `B2T_4([0,0,0,1])` | `1` |
| B2T-02 | §Eq. 2.3 | `B2T_4([0,1,0,1])` | `5` |
| B2T-03 | §Eq. 2.3 | `B2T_4([1,0,1,1])` | `-5` |
| B2T-04 | §Eq. 2.3 | `B2T_4([1,1,1,1])` | `-1` |
| B2T-05 | §p.101 | `B2T_4([1,0,0,0])` = `TMin_4` | `-8` |
| B2T-06 | §p.101 | `B2T_4([0,1,1,1])` = `TMax_4` | `7` |
| B2U-EXH | property | `B2U_8` over all 256 patterns | bijection onto `0..255` |
| B2T-EXH | property | `B2T_8` over all 256 patterns | bijection onto `-128..127` |
| RANGE-01 | §p.102 | `UMax_32` | `4294967295` |
| RANGE-02 | §p.102 | `TMin_32` | `-2147483648` |
| RANGE-03 | §p.102 | `TMax_32` | `2147483647` |

### `test_extend.py` — extension & truncation `[§2.2.6, §2.2.7]`

| ID | Source | Test | Expected |
|---|---|---|---|
| SE-01 | §p.114, Fig.2.20 | sign-extend `[1,0,1]` (w=3) → w=4 | `[1,1,0,1]` = `-3` |
| SE-02 | §p.114, Fig.2.20 | sign-extend `[1,1,1]` (w=3) → w=4 | `[1,1,1,1]` = `-1` |
| SE-03 | §p.115, PP2.22 | sign-extend `[1,1,0,0]` → w=5 | `[1,1,1,0,0]` = `-4` |
| SE-04 | §p.115, PP2.22 | sign-extend `[1,1,0,0]` → w=6 | `[1,1,1,1,0,0]` = `-4` |
| ZE-01 | §p.114 | zero-extend `[1,0,0,1]` (w=4) → w=8 | `[0,0,0,0,1,0,0,1]` |
| TR-01 | §p.117 | truncate `53191` (int32) → short16 | `-12345` |
| TR-02 | §p.118, PP2.24 | truncate `0xC` (4-bit) → 3-bit unsigned | `4` |
| TR-03 | §p.118, PP2.24 | truncate `0xC` (4-bit) → 3-bit signed | `4` (positive, since `[100]`) |
| TR-04 | §p.118, PP2.24 | truncate `0xE` (4-bit) → 3-bit signed | `6` |
| TR-EXH | property | truncating any 8-bit value to 4 bits equals `x mod 16` | exhaustive over 256 |

### `test_intmath.py` — arithmetic `[§2.3]`

| ID | Source | Test | Expected |
|---|---|---|---|
| ADD-01 | §p.121, Eq.2.11 | `9 +u₄ 12` | `5` (overflow) |
| ADD-02 | §p.126, Fig.2.25 case 1 | `-8 +t₄ -5` | `3` (negative overflow) |
| ADD-03 | §p.126, Fig.2.25 case 2 | `-8 +t₄ 5` | `-3` (normal) |
| ADD-04 | §p.126, Fig.2.25 case 3 | `2 +t₄ 5` | `7` (normal) |
| ADD-05 | §p.126, Fig.2.25 case 4 | `5 +t₄ 5` | `-6` (positive overflow) |
| ADD-OVF-U | §Eq.2.11 | unsigned overflow detection: `s < x` | property for all `w ∈ {4,8,16,32}` |
| ADD-OVF-T | §p.128 | two's-comp overflow detection | property over all `w ∈ {4,8,16}` |
| NEG-01 | §Eq.2.15 | `-t₄ TMin_4` | `TMin_4 = -8` |
| NEG-02 | §Eq.2.12 | `-u₄ 0` | `0` |
| NEG-03 | §Eq.2.12 | `-u₄ 1` | `15` |
| MUL-01 | §p.133, Fig.2.27 | unsigned `[1,0,1] * [0,1,1]` (3-bit) | `[1,1,1]` = `7` |
| MUL-02 | §p.133, Fig.2.27 | signed `[1,0,1] * [0,1,1]` (3-bit) | `[1,1,1]` = `-1` |
| MUL-03 | §p.133, Fig.2.27 | unsigned `[1,0,0] * [1,1,1]` (3-bit) | `[1,0,0]` = `4` |
| MUL-04 | §p.133, Fig.2.27 | signed `[1,0,0] * [1,1,1]` (3-bit) | `[1,0,0]` = `-4` |
| DIV-01 | §p.141, Fig.2.28 | `12340 >>u 0` | `12340` |
| DIV-02 | §p.141, Fig.2.28 | `12340 >>u 4` | `771` |
| DIV-03 | §p.142, Fig.2.29 | `-12340 >>arith 4` | `-772` (rounds down) |
| DIV-04 | §p.143, Fig.2.30 | `-12340 / 16` with bias fix | `-771` (rounds toward zero) |

### `test_ieee754.py` — floating point `[§2.4.2–2.4.6]`

| ID | Source | Test | Expected |
|---|---|---|---|
| F-ENC-01 | §p.155 | encode `12345.0` as single | `0x4640E400` |
| F-ENC-02 | §p.155, PP2.48 | encode `3510593.0` as single | `0x4A564504` |
| F-ENC-03 | §p.161 | encode `0.1` as single | `0x3DCCCCCD` |
| F-DEC-01 | §p.155 | decode `0x4640E400` | `{ s:0, e:140, f:0x40E400, E:13, M:1.5036..., V:12345.0 }` |
| F-DEC-02 | §p.155 | decode `0x00000000` | `+0.0` |
| F-DEC-03 | §p.155 | decode `0x80000000` | `-0.0` |
| F-DEC-04 | §p.155 | decode `0x7F800000` | `+∞` |
| F-DEC-05 | §p.155 | decode `0xFF800000` | `-∞` |
| F-DEC-06 | §p.155 | decode `0x7FC00000` | `NaN` |
| F-DEC-07 | §p.154, Fig.2.36 | smallest denormalized single | `0x00000001`, decimal `1.4e-45` |
| F-DEC-08 | §p.154, Fig.2.36 | largest denormalized single | `0x007FFFFF`, decimal `1.2e-38` |
| F-DEC-09 | §p.154, Fig.2.36 | smallest normalized single | `0x00800000`, decimal `1.2e-38` |
| F-DEC-10 | §p.154, Fig.2.36 | largest normalized single | `0x7F7FFFFF`, decimal `3.4e38` |
| F-ROUND-01 | §p.157, PP2.50 | round `10.111₂` to nearest half | `11.0` |
| F-ROUND-02 | §p.157, PP2.50 | round `11.010₂` to nearest half | `11.0` |
| F-ROUND-03 | §p.157, PP2.50 | round `11.000₂` to nearest half | `11.0` |
| F-ROUND-04 | §p.157, PP2.50 | round `10.110₂` to nearest half | `11.0` |
| F-ASSOC-01 | §p.159 | `(3.14 + 1e20) - 1e20` in single | `0.0` |
| F-ASSOC-02 | §p.159 | `3.14 + (1e20 - 1e20)` in single | `3.14` |
| F-DIST-01 | §p.159 | `1e20 * (1e20 - 1e20)` in single | `0.0` |
| F-DIST-02 | §p.159 | `1e20*1e20 - 1e20*1e20` in single | `NaN` |

### `test_toyfloat.py` — the 6-bit and 8-bit formats `[§2.4.3]`

| ID | Source | Test | Expected |
|---|---|---|---|
| T6-00 | Fig.2.34 | `0 00 00` | `0.0` |
| T6-01 | Fig.2.34 | `0 00 01` | smallest denormalized `= 1/4`? — **use the book's 6-bit table exactly** (see Fig.2.34) |
| T6-NORM | Fig.2.34 | `0 01 00` | `1.0` |
| T6-MAX | Fig.2.34 | largest normalized | `14` |
| T8-ZERO | Fig.2.35 | `0 0000 000` | `0.0` |
| T8-SMALLEST-DN | Fig.2.35 | `0 0000 001` | `1/512` |
| T8-LARGEST-DN | Fig.2.35 | `0 0000 111` | `7/512` |
| T8-SMALLEST-NORM | Fig.2.35 | `0 0001 000` | `1/64` |
| T8-ONE | Fig.2.35 | `0 0111 000` | `1.0` |
| T8-LARGEST-NORM | Fig.2.35 | `0 1110 111` | `240.0` |
| T8-INF | Fig.2.35 | `0 1111 000` | `+∞` |
| T8-NAN | Fig.2.35 | `0 1111 001` | `NaN` |
| T8-SMOOTH | §p.154 | `LargestDN + oneULP == SmallestNorm` | true (the "smooth handoff" property) |

### `test_book_examples.py` — cross-cutting

One test per row above, aggregated. This is the file the AI reviewer skims to confirm the implementation matches the book.

---

## Layer 2 — Fixture tests

`tests/fixtures_match.py`:

1. Re-runs `oracle/generate_fixtures.py` into a temp file.
2. Compares byte-for-byte to the committed `web/fixtures/fixtures.json`.
3. Fails with a diff if they disagree.

This guarantees the frontend cannot silently drift from the oracle.

---

## Layer 3 — UI tests (Playwright)

Each spec file mounts the real `web/index.html` via a static server and asserts rendered values.

### `f01.spec.ts`

- Loads page; hex field shows `0x00003039`.
- Types `-12345` into decimal field → hex shows `0xFFFFCFC7`.
- Clicks a nibble → its four bits highlight in F-06's bit row.
- Powers-of-2 strip renders 32 rows.

### `f02.spec.ts`

- With subject `0x00003039`, LE row shows `39 30 00 00`, BE row shows `00 00 30 39`.
- Clicking a byte in LE strip highlights 4 bits in the bit row.
- Switching word width to 64 does not throw; byte strips re-render 8 bytes.

### `f06.spec.ts`

- With `0xFFFFCFC7`, unsigned readout = `4294954951`, signed readout = `-12345`.
- Hovering bit 31 outlines the leftmost bit of the signed-weight bar.
- Toggling signed/unsigned does not change the bit row.

### `f09.spec.ts`

- Decimal `0.1` + single → hex shows `0x3DCCCCCD`.
- Decomposition table: `E = -4`, `M = 1.600000023841858`.
- Special-values strip: clicking `+∞` sets hex to `0x7F800000`.
- Small-format comparator: `0.1` renders as `denormalized` in the 6-bit format (or whatever the oracle returns — **assert against oracle, not hardcoded**).

### `f10.spec.ts`

- Format `8-bit`, hex `0x0B` → decimal `1.25`.
- Number line slider reaches largest denormalized, next tick is smallest normalized, and the visual gap equals one ULP pixel (approximately — assert the two values, not pixel positions).
- Format `6-bit`, hex `0x10` → decode matches `oracle.toyfloat.decode(0x10, k=3, n=2, bias=3)`.

### `f15.spec.ts`

- All 5 pitfall cards render.
- Card 2 (`-1 < 0U`) shows "false" as the actual result.
- Card 5 (`(3.14+1e20)-1e20`) shows `0.0`.

---

## Coverage requirements

- `oracle/`: **100% line coverage** on `bits.py`, `extend.py`, `intmath.py`, `ieee754.py`, `toyfloat.py`. Enforced by `pytest --cov --cov-fail-under=100`.
- `web/js/lib/`: **≥ 90% line coverage** via Playwright instrumentation, or justified exclusions for DOM-only code.
- `web/js/lenses/`: not coverage-tracked; covered by Playwright behavioural assertions.

## What the test suite is *not*

- Not an exhaustive verification of every 2³² float. (The oracle verifies a curated set of ~200 examples, plus round-trips on ~10⁴ random patterns.)
- Not a fuzzer. Fuzzing is a v2 stretch.
- Not a benchmark suite.