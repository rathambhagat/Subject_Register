# P1 — Overview

## Name

**Subject Register**

- *Register*: a hardware register — a fixed-width cell holding a pattern of bits.
- *Subject*: a thing that can be interpreted in multiple ways.

A "subject register" is a register whose *subject* (what it means) is not fixed by the register itself.

## One-line pitch

> The same 32 bits are a signed integer, an unsigned integer, a float, four bytes, a string, a NaN, and an address. **Subject Register** lets you hold one pattern still and rotate through every meaning of it.

## The core concept: "One pattern, many lenses"

Every v1 panel displays a **shared subject pattern** (32 bits by default, 64 bits on toggle).
Each panel is a **lens** — an interpretation of that subject.

- Hovering bit *i* in any panel highlights bit *i* in every other visible panel.
- Editing the subject from any lens (e.g., typing `-12345` into the "signed" field) updates every other lens immediately.
- Panels that don't participate in the shared subject (e.g., the toy-float comparator, the pitfalls gallery) run their own local demos and are visually marked as **satellite panels**.

This concept *is* the thesis of Chapter 2. Building the tool around it is why it will not feel forced.

## Author note (for README and panel footer)

> I built this while finishing Chapter 2 of CS:APP (3e). The chapter is all math — two's complement, IEEE 754, sign extension — with almost nothing you can click. I wanted to *see* the chapter. Subject Register is one 32-bit pattern and the ways I learned to read it.

The chapter's full table of contents is reproduced below, so anyone reading the repo can trace each feature to its source section.

## Chapter 2 — *Representing and Manipulating Information*

| Section | Pages |
|---|---|
| **2.1 Information Storage** | 70 |
| 2.1.1 Hexadecimal Notation | 72 |
| 2.1.2 Data Sizes | 75 |
| 2.1.3 Addressing and Byte Ordering | 78 |
| 2.1.4 Representing Strings | 85 |
| 2.1.5 Representing Code | 85 |
| 2.1.6 Introduction to Boolean Algebra | 86 |
| 2.1.7 Bit-Level Operations in C | 90 |
| 2.1.8 Logical Operations in C | 92 |
| 2.1.9 Shift Operations in C | 93 |
| **2.2 Integer Representations** | 95 |
| 2.2.1 Integral Data Types | 96 |
| 2.2.2 Unsigned Encodings | 98 |
| 2.2.3 Two's-Complement Encodings | 100 |
| 2.2.4 Conversions between Signed and Unsigned | 106 |
| 2.2.5 Signed versus Unsigned in C | 110 |
| 2.2.6 Expanding the Bit Representation of a Number | 112 |
| 2.2.7 Truncating Numbers | 117 |
| 2.2.8 Advice on Signed versus Unsigned | 119 |
| **2.3 Integer Arithmetic** | 120 |
| 2.3.1 Unsigned Addition | 120 |
| 2.3.2 Two's-Complement Addition | 126 |
| 2.3.3 Two's-Complement Negation | 131 |
| 2.3.4 Unsigned Multiplication | 132 |
| 2.3.5 Two's-Complement Multiplication | 133 |
| 2.3.6 Multiplying by Constants | 137 |
| 2.3.7 Dividing by Powers of 2 | 139 |
| 2.3.8 Final Thoughts on Integer Arithmetic | 143 |
| **2.4 Floating Point** | 144 |
| 2.4.1 Fractional Binary Numbers | 145 |
| 2.4.2 IEEE Floating-Point Representation | 148 |
| 2.4.3 Example Numbers | 151 |
| 2.4.4 Rounding | 156 |
| 2.4.5 Floating-Point Operations | 158 |
| 2.4.6 Floating Point in C | 160 |
| **2.5 Summary** | 162 |
| Bibliographic Notes | 163 |
| Homework Problems | 164 |
| Solutions to Practice Problems | 179 |

## Scope — v1

Six features, chosen because together they cover all four sections of the chapter and together they carry the "one pattern, many lenses" thesis.

| ID | Feature | Section |
|---|---|---|
| F-01 | Number Base — hex / binary / decimal, with the power-of-2 table | §2.1.1 |
| F-02 | Byte Inspector — little- and big-endian layout of the subject | §2.1.3 |
| F-06 | Integer Encodings — unsigned / two's complement as signed-weight bars | §2.2.2, §2.2.3 |
| F-09 | IEEE 754 Studio — single & double decompose, denormalized/special handling | §2.4.2, §2.4.3 |
| F-10 | Toy Float Formats — the book's 6-bit and 8-bit formats | §2.4.3 (Figures 2.34, 2.35) |
| F-15 | Classic Pitfalls Gallery — the chapter's own bug examples, played back | §2.2.5, §2.2.8, §2.4.5 |

## Scope — v2 (backlog, not built in first pass)

F-03 Data Type Sizes · F-04 String Bytes · F-05 Code Bytes · F-07 Boolean Bench · F-08 Shifts · F-11 Rounding Modes · F-12 Signed↔Unsigned Converter · F-13 Integer Arithmetic Sandbox · F-14 FP Non-Associativity Demo.

Each of these is fully specified in P4 §"v2 features". They should not be started until v1 is complete and published.

## Non-goals

- ❌ A homework checker or practice-problem solver. The book already provides solutions on p. 179.
- ❌ A "learn floating point" course. It is a *tool*, not a curriculum.
- ❌ A C compiler, emulator, or IDE.
- ❌ Machine-code / assembly (that's Chapter 3's material).
- ❌ A terminal-themed aesthetic. "Hacker terminal" is the exact vibe-code trap we're avoiding (see P2).

## Success criteria

The project is done when:

1. A stranger can open the deployed URL, type `-12345` in the "signed" field, and see `53191`, `0xCFC7`, `1100111111000111`, and (for the float lens) whatever `float(-12345)` is — with correct values, no reloads.
2. Hovering any bit in the hex field outlines that bit in the byte inspector and the two's-complement bar chart.
3. The IEEE 754 Studio shows `0.1` correctly encoded in single precision, and its "aha" line explains *why* `0.1 + 0.2 != 0.3`.
4. The Toy Float Formats panel reproduces Figures 2.34 and 2.35 in interactive form and correctly renders the transition from largest denormalized to smallest normalized as *smooth*.
5. The whole thing (frontend + oracle tests) passes in one `npm test && pytest` run from a clean clone.
6. The README's first screenshot makes it obvious that a human studied a specific book, not a model generated a generic "number converter."