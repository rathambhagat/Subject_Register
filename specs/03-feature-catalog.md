# P4 — Feature Catalog

Fifteen features are described. The six marked **v1** are built first. The nine marked **v2** are backlog and are fully specified so they can be dropped in without redesign.

Each v1 feature section states: purpose, "aha" line, inputs, outputs, default state from the book, cross-lens behavior, and explicit non-goals.

---

## v1 features

### F-01 — Number Base `[§2.1.1]` — *v1*

**Purpose.** The entry point. Show the shared subject as hex, binary, and decimal simultaneously. Include the power-of-2 reference (Figure 2.2) and the small conversion examples the book walks through.

**Aha line (in panel).** *"`0x173A4C` is `000101110011101001001100` is `1,522,508`. Every bit is a power of two; every hex digit is four bits."*

**Inputs.** Three synchronized text fields: hex (`0x` prefix optional), binary (spaces between nibbles allowed), decimal. Editing any one updates the other two **and** the shared subject.

**Outputs.**
1. Three fields with live values.
2. The **bit row** for the subject, grouped in nibbles, indexed every 4th bit.
3. **Hex digit table** (Figure 2.2): digits `0–F` with their decimal and 4-bit binary forms — always visible as a reference.
4. **Powers of 2 strip:** `2^n` in hex and decimal for `n = 0..31` in a monospace table, `n = 31` highlighted if the subject uses the sign bit.
5. **Worked example line** (from §2.1.1, p.73): "Expand `0x173A4C`: `1`→`0001`, `7`→`0111`, …" as a static prose block below the reference tables.

**Default state.** Subject = `0x00003039` (the integer `12,345` from §Figure 2.6, p.83). This makes F-01 the natural *entry* to the shared subject: it's the value that, later in the page, F-09 will reinterpret as a float.

**Cross-lens.** Hovering a nibble highlights the corresponding 4 bits in every other panel. Editing any field updates the subject.

**Non-goals.** Not a general base converter (no octal, base-36, negative base, arbitrary radix). Not a big-integer tool — 32-bit (and 64-bit when toggled) only.

---

### F-02 — Byte Inspector `[§2.1.3]` — *v1*

**Purpose.** Show the *same* 32-bit subject laid out in memory under little-endian and big-endian conventions, with the byte-address row the book uses in Figure 2.4.

**Aha line.** *"Memory is bytes, and bytes have an order. On x86 the low byte comes first; on a SPARC the high byte comes first. Both are `12345`."*

**Inputs.** The subject (from F-01 / the store). Word width (32 / 64). Endianness toggle (LE / BE), defaulting to **LE** (x86 convention, matches the book's default "Linux 64" row in Figure 2.6).

**Outputs.**
1. **Bit row** of the subject.
2. **Two byte strips**, one per endianness, always *both visible* side by side:
   ```
   Little-endian:   0x100: 39  0x101: 30  0x102: 00  0x103: 00
   Big-endian:      0x100: 00  0x101: 00  0x102: 30  0x103: 39
   ```
3. **Byte inspector row** for the four C types the book's `show_bytes` covers: `int`, `float`, `void *`. Because the subject is a *pattern*, not a value, we display all three interpretations' byte layouts:
   - as `int` (identical to subject bits)
   - as `float` (the IEEE-754 encoding of the value if re-interpreted as single)
   - as `void *` (shown as the subject zero-extended to word width; this is what a pointer to a variable holding the subject would look like in the book's Figure 2.6).
4. **Hex-digit → byte grouping** reference: a compact reminder that a byte is two hex digits.

**Default state.** Subject = `0x00003039` (matches Figure 2.6, `12,345` as `int` on Linux 64: `39 30 00 00`).

**Cross-lens.** Clicking a byte in either endianness strip highlights the four bits of that byte in the bit row and in F-06. Hovering a bit in the bit row highlights the containing byte in both strips.

**Non-goals.** No memory-mapping of *live* values (there's no "process memory" here — the subject is a pure bit pattern). No endianness "quiz".

---

### F-06 — Integer Encodings `[§2.2.2, §2.2.3]` — *v1*

**Purpose.** The chapter's central diagram, made interactive. Two stacked interpretations of the same 32 bits: unsigned (all bits positive, weights `2^0..2^31`) and two's complement (MSB weight `-2^31`, other bits positive).

**Aha line.** *"The most significant bit has weight `+2^31` in an unsigned number and `-2^31` in two's complement. That single sign flip is the entire difference between `4,294,967,295` and `-1`."*

**Inputs.** The subject. A signed / unsigned toggle (default: signed).

**Outputs.**
1. **Bit row** with per-bit signed weights printed *below* each bit (in `--ink-muted`), and the contribution of each `1` bit printed *above* it.
2. **Two "signed-weight bars"** — the book's Figure 2.12 and Figure 2.13, drawn literally:
   - Unsigned: rightward bars of length `2^i` for every `1` bit.
   - Two's complement: rightward bars for bits `0..30`, and a leftward grey bar of length `2^31` when the sign bit is 1.
   Both are rendered as SVG, aligned horizontally, with the summed value on the right.
3. **Numeric readout** for both interpretations:
   ```
   Unsigned (B2U₃₂):      53,191
   Two's complement (B2T₃₂):  -12,345
   ```
4. **Range reminder:** `TMin₃₂ = -2,147,483,648`, `TMax₃₂ = 2,147,483,647`, `UMax₃₂ = 4,294,967,295`, in the book's Figure 2.14 format.
5. **Signed ↔ unsigned shortcut** (§2.2.4): a small row showing `T2U₃₂(-12,345) = 53,191` and `U2T₃₂(53,191) = -12,345`, both live from the subject.

**Default state.** Subject = `0xFFFFCFC7` (the sign-extended form of `-12,345`; makes both interpretations nontrivial — 4,294,954,951 unsigned vs `-12,345` signed).

**Cross-lens.** Hovering a bit shows its *weighted contribution* in the bar chart. Clicking the "unsigned" or "signed" toggle does **not** change the bits — it changes the readout, which is precisely the chapter's point.

**Non-goals.** No ones' complement or sign-magnitude (mentioned in the book's aside on p. 104, out of scope). No arbitrary word size — 32 and 64 only.

---

### F-09 — IEEE 754 Studio `[§2.4.2, §2.4.3]` — *v1*

**Purpose.** Compose and decompose single- and double-precision IEEE-754 values. Show *why* `0.1` is not exactly `0.1`. Make denormalized and special values concrete.

**Aha line.** *"`0.1` cannot be represented exactly. Its nearest `float` is `0.100000001490116…`, which is why `0.1 + 0.2 != 0.3`."*

**Inputs.**
1. A decimal field (accepts `0.1`, `1e20`, `-3.4e38`, `inf`, `-inf`, `nan`).
2. A precision toggle: **single** / **double** (default single).
3. A raw hex field that stays in sync (e.g., `0x3DCCCCCD`).

**Outputs.**
1. **Bit row**, color-coded: sign (1 bit) | exponent (8 or 11) | fraction (23 or 52).
2. **Decomposition table**:

   | field | value | notes |
   |---|---|---|
   | sign `s` | `0` | positive |
   | exponent `e` | `0111_1011` = 123 | biased |
   | fraction `f` | `100_1100_1100_1100_1100_1101` | 23 bits |
   | `E = e − 127` | `−4` | unbiased |
   | `M = 1 + f` | `1.600000023841858` | significand |
   | `V = (−1)^s × M × 2^E` | `0.10000000149011612` | |
   | category | **normalized** | |

   For denormalized, `E = 1 − 127 = −126` and `M = f`. For special, category = `+∞` / `−∞` / `NaN`.
3. **Exact vs nearest table:** the decimal input, the exact encoded value, and the absolute error `|input − encoded|` — this is what makes `0.1`'s inexactness visible.
4. **Small-format comparator:** the same value encoded in the book's 6-bit format (k=3, n=2, bias=3) and 8-bit format (k=4, n=3, bias=7). If the value falls below the format's smallest normalized, the comparator shows it as *denormalized* — the visual proof of gradual underflow.
5. **Special-values strip** (Figure 2.36, always visible). Clicking a cell loads that value into the panel.

**Default state.** Decimal field = `0.1`, precision = single. This immediately triggers the "aha" line.

**Cross-lens.** Hovering a bit in the fraction field highlights the corresponding bit in F-10's *8-bit* comparator (the top 3 bits of the subject's fraction, since 8-bit has only n=3). Byte *3* of the subject highlights the sign+exponent byte in the decomposition.

**Non-goals.** No arithmetic on floats (that's F-13, v2). No extended-precision (80-bit, `long double`) — the book covers it in Problem 2.86, not §2.4.2 proper.

---

### F-10 — Toy Float Formats `[§2.4.3, Figures 2.34 & 2.35]` — *v1 satellite*

**Purpose.** The book's most under-appreciated gift: hypothetical 6-bit and 8-bit IEEE-format floats. They force the reader to *see* denormalization, gradual underflow, and the smooth handoff from largest denormalized to smallest normalized. Almost no one builds these interactively.

**Aha line.** *"The gap between the largest denormalized number and the smallest normalized number is one ULP — because the denormalized exponent is `1 − Bias`, not `−Bias`."*

**Inputs.** A format selector (`6-bit` / `8-bit`), a hex field (e.g., `0x17` for 8-bit, `0x0B` for 6-bit). A slider to move through all representable values in order.

**Outputs.**
1. **Bit row** for the chosen format (width 6 or 8).
2. **Decomposition table** in the exact format of Figure 2.35 (e, E, 2^E, f, M, 2^E × M, V, decimal).
3. **Number line** of all representable values (Figure 2.34), with the current value marked. The number line's non-uniformity (denser near 0) is *visible*.
4. **"Walk the number line" slider** — dragging it steps through every representable value in order, so the user literally *feels* the gap at ±1.0.

**Default state.** 8-bit format, value `0x0B` (which is `1.25` in Figure 2.35), number line slider at that position.

**Cross-lens.** None — F-10 is a satellite. It does not participate in the shared subject (it uses its own 6- or 8-bit pattern). The panel carries a "SAT." mono label.

**Non-goals.** No IEEE 754 half-precision (16-bit, k=5, n=10) — that's Problem 2.87. No half-precision "fp16 calculator". The whole point is the *toy* formats, not real ones.

---

### F-15 — Classic Pitfalls Gallery `[§2.2.5, §2.2.8, §2.4.5]` — *v1 satellite*

**Purpose.** Play back the chapter's own bug examples, in an honest side-by-side. Each pitfall is one card: the C code, what it does, what the programmer *expected*, why it fails.

**Aha line (panel title).** *"Every one of these is a working program. Every one of these was a real bug."*

**Inputs.** A pitfall selector (5 entries), no text input.

**Pitfalls to include** (each is a `Chapter 2` example):

1. **`200 * 300 * 400 * 500 = -884,901,888`** `[§intro to Ch.2, p.35]`
   - The sign flips; the product of positives is negative.
2. **`-1 < 0U` is false** `[§2.2.5, p.111]`
   - The promotion rule casts `-1` to `UMax`, so `4294967295 < 0` is false.
3. **`sum_elements(a, 0)` segfaults** `[§PP 2.25, p.119]`
   - `length-1` on `unsigned length = 0` gives `UMax`, loop runs forever.
4. **`strlonger("a", "abc") == true`** `[§PP 2.26, p.119]`
   - `strlen` returns `size_t` (unsigned); the subtraction wraps.
5. **`(3.14 + 1e20) - 1e20 == 0.0`** `[§2.4.5, p.159]`
   - Non-associativity. Same math, different order, different answer.

**Outputs (per pitfall card).**

- The C snippet, in a mono block.
- A "what actually happens" line (values computed live via the oracle's `pitfalls` functions).
- A "why" paragraph (2–3 sentences, drawn from the book's own explanation).
- A "how to fix it" line, when the book provides one (only for #3 and #4).
- **No interactive inputs.** These are *narrated*, not simulated.

**Default state.** All 5 cards visible at once, in a single column.

**Cross-lens.** None — F-15 is a satellite.

**Non-goals.** Not a general "C gotcha" collection. Only the five from Chapter 2. No XDR `getpeername` / `calloc` bugs (those are the *security-vulnerability asides*, not the chapter's main narrative; they are interesting but they belong in a different project).

---

## v2 features (backlog — do not build until v1 ships)

Each is fully specified at the level of purpose, section, and default state. When v1 ships, expand any of these to the v1 template.

| ID | Feature | § | One-line summary |
|---|---|---|---|
| F-03 | Data Type Sizes | §2.1.2 | The book's Figure 2.3 (typical C type sizes on 32- vs 64-bit) as a hoverable table; clicking a row highlights that type's byte count. |
| F-04 | String Bytes | §2.1.4 | Type a string; see its UTF-8 bytes (with the ASCII `0x3x` pattern for digits shown explicitly), plus the null terminator. Default: `"12345"`. |
| F-05 | Code Bytes | §2.1.5 | The `int sum(int x, int y)` function, showing the four byte-sequences from four machines (Linux 32, Windows, Sun, Linux 64). Static four-column comparison. |
| F-07 | Boolean Bench | §2.1.6, §2.1.7 | Two bit-vector inputs `a`, `b`; buttons for `~ & | ^`; a set-view below (colors as bit vectors, per PP 2.9). |
| F-08 | Shifts | §2.1.9 | One byte, four buttons (`<<1`, `<<2`, `>>log`, `>>arith`); highlights the *fill* bits in `--accent` and dropped bits in `--ink-muted`. |
| F-11 | Rounding Modes | §2.4.4 | A decimal fraction, four rounding modes side-by-side (round-to-even, toward-zero, down, up), per Figure 2.37. |
| F-12 | Signed↔Unsigned Converter | §2.2.4 | A dedicated T2U/U2T panel with the `-12,345 ↔ 53,191` example at its heart; two-way editable. |
| F-13 | Integer Arithmetic Sandbox | §2.3 | Type two integers, get `+u`, `+t`, `*u`, `*t`, `-t`; overflow detection; the `9 +u₄ 12 = 5` example as default. |
| F-14 | FP Non-Associativity | §2.4.5 | Side-by-side `(a+b)+c` vs `a+(b+c)` for input floats; shows where associativity fails in single. |