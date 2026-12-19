# Subject Register

**A study instrument for the fact that the same bits mean different things.**

Built while working through Chapter 2 of *Computer Systems: A Programmer's Perspective* (3e).

![](docs/screenshots/f09-studio.png)

*The IEEE 754 Studio: `0.1` in single precision, decomposed, with the exact error from the nearest representable value.*

## Why

Chapter 2 is the chapter where you learn that `-12345` and `53191` are the *same sixteen bits*, that `12345` and `12345.0` are *very different bits*, and that `-1 < 0` is true but `-1 < 0U` is false. The chapter is all math — two's complement, sign extension, IEEE 754, rounding — and almost nothing in it can be clicked.

Subject Register is one 32-bit pattern and the ways I learned to read it. Six panels, each a lens on the same subject. Hover any bit and it highlights in every panel. Edit it from any lens and every lens updates.

## The panels

| Panel | Section | What it shows |
|---|---|---|
| **Number Base** | §2.1.1 | Hex, binary, and decimal, synchronized. Powers-of-2 table. |
| **Byte Inspector** | §2.1.3 | The same 32 bits laid out in little- and big-endian memory, side by side. |
| **Integer Encodings** | §2.2.2–3 | Unsigned vs two's complement as signed-weight bars (Figures 2.12, 2.13). |
| **IEEE 754 Studio** | §2.4.2–3 | Single/double decompose; denormalized, ±∞, NaN; exact-vs-nearest error. |
| **Toy Float Formats** | §2.4.3 | The book's 6-bit and 8-bit formats (Figures 2.34, 2.35), interactive. |
| **Classic Pitfalls** | §2.2.5, §2.2.8, §2.4.5 | Five bugs from the chapter, played back with the "why" from the book. |

Full spec set in [`specs/`](specs/MASTER.md).

## Run it locally

```bash
git clone https://github.com/rathambhagat/Subject_Register.git
cd Subject_Register
./scripts/serve.sh        # http://localhost:8000
```

## Run the tests

```bash
pip install -e ".[dev]"
npm install                # @playwright/test only
./scripts/check.sh         # pytest + playwright + fixtures_match
```

## How it's built

- **Frontend:** plain HTML, CSS, ES modules. No framework, no build step.
- **Oracle:** Python, standard library only. Every bit-level primitive from the book.
- **Fixtures:** the oracle generates `web/fixtures/fixtures.json`; the frontend and the tests both consume it.
- **Tests:** `pytest` for the oracle; `playwright` for the UI.

## Chapter 2

This project covers §2.1 Information Storage, §2.2 Integer Representations, §2.3 Integer Arithmetic, and §2.4 Floating Point from CS:APP (3e). Section-to-panel mapping in the table above; full TOC in [`specs/00-overview.md`](specs/00-overview.md).

## License

MIT — see [LICENSE](LICENSE).
