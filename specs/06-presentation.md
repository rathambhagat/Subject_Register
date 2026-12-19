# P7 — Presentation: README, GitHub, LinkedIn

The tool ships *and* is *shown*. This file is the exact copy, the exact screenshots to take, and the exact order to post.

---

## README.md — full template

Copy verbatim into `README.md` at the repo root, substituting the two `{{…}}` placeholders.

```markdown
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
git clone https://github.com/{{USER}}/subject-register.git
cd subject-register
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
```

## Repo metadata

- **Description (GitHub):** *One 32-bit pattern, every interpretation. Study instrument for CS:APP Chapter 2.*
- **Topics:** `csapp`, `computer-systems`, `ieee-754`, `twos-complement`, `bit-manipulation`, `education`, `vanilla-js`, `python`
- **Website:** the GitHub Pages URL.

## Screenshots — shot list

Take these in order, at 1440×1000 (or 2× that for retina), light mode. Save to `docs/screenshots/`.

| File | What to capture | Composition |
|---|---|---|
| `hero.png` | Full page, top 40% visible, showing F-01 and F-02 | Centered column, cream background, one hover on a bit |
| `f06-encodings.png` | F-06, subject `0xFFFFCFC7`, both signed-weight bars visible | Frame the two bar charts |
| `f09-studio.png` | F-09, decimal `0.1`, single precision, decomposition table visible | Full panel |
| `f09-0.1-inexact.png` | F-09's exact-vs-nearest row for `0.1` | Tight crop, mono digits readable |
| `f10-toyfloats.png` | F-10, 8-bit format, number line slider at the *gap* between largest denormalized and smallest normalized | Full panel |
| `f15-pitfalls.png` | F-15, card 5 (`(3.14+1e20)-1e20 == 0.0`) in view | Full card |

The hero screenshot must pass the design-system's signature test: a stranger who knows CS:APP should recognize the project as "someone actually read the book."

## GIF — shot list

One GIF (`docs/demo.gif`, ≤ 3 MB, ≤ 8 seconds, 720px wide):

1. **0–1.5s:** F-01. Hex field shows `0x00003039`. A cursor moves to the decimal field.
2. **1.5–2.5s:** Decimal field is edited to `-12345`. Hex becomes `0xFFFFCFC7`. (The bit row updates visibly.)
3. **2.5–4.0s:** Cursor hovers bit 31 in F-01. Bits 31 outline in F-06 and F-02 simultaneously. (This is *the* interaction — make it obvious.)
4. **4.0–6.0s:** Scroll to F-09. The Studio shows `0.1` in single precision, decomposition table with `E = -4`, `M = 1.6…`.
5. **6.0–8.0s:** The exact-vs-nearest row for `0.1` scrolls into view with the `≈ 1.49×10⁻⁹` error visible.

No audio. No caption overlays. No fade transitions between shots.

## LinkedIn post — draft (primary)

> I finished Chapter 2 of *Computer Systems: A Programmer's Perspective* last week. It's the chapter where you learn that `-12345` and `53191` are the same sixteen bits, and that `12345` and `12345.0` are not.
>
> It's also the chapter with the fewest things to click. Two's complement, sign extension, IEEE 754, rounding — all math, all on paper, none of it interactive.
>
> So I built **Subject Register**: one 32-bit pattern, six ways to look at it. Hover any bit and it highlights in every panel. Edit the value from any lens and every lens updates. Six panels covering §2.1–§2.4.
>
> The most useful thing I got out of building it was the IEEE 754 Studio: typing `0.1` and seeing exactly which bit is wrong, and by how much. That's the "aha" the chapter is trying to give you, and it's hard to feel it from a page.
>
> Vanilla JS frontend, Python oracle behind the tests. No framework, no build step, no Node modules beyond Playwright.
>
> Live demo: {{URL}}
> Repo: {{REPO_URL}}

## LinkedIn post — short version (if the long one feels like too much)

> Finished CS:APP Chapter 2 and wanted to *see* it instead of reading it. Built Subject Register: one 32-bit pattern, six interpretations, cross-highlighted. `0.1` in IEEE 754 finally makes sense to me.
>
> Demo: {{URL}}

## Twitter/X post

> CS:APP Ch. 2 is all math and no clickable demos, so I built one. One 32-bit pattern, six lenses: hex/bin/dec, LE/BE bytes, two's complement, IEEE 754, the book's 6- and 8-bit toy floats, and five bugs from the chapter.
>
> {{URL}}

## What *not* to post

- ❌ "Excited to share my latest project!" (LinkedIn filler)
- ❌ Emoji-heavy formatting
- ❌ Screenshot of the code (the code isn't the point)
- ❌ The phrase "game-changer", "revolutionary", "AI-powered"
- ❌ Any framing that implies this is a "learning journey" or a "portfolio piece" — just state what it is and link

## A note on the "forced" feeling

The project avoids the "forced" feeling because the LinkedIn post states a *specific, honest observation* — "Chapter 2 is the chapter with the fewest things to click" — rather than a *generic claim* — "I built a number visualizer". The observation is checkable; anyone who has read the chapter will nod. That is the entire difference between a portfolio project that reads as a personality and one that reads as a bootcamp output.

If the post ever starts to feel like a caption on a generic project, cut it back to the short version. Shorter is always better than overexplained.