# P6 — Workflow & AI Brief

This file is the *operating manual* for working with an AI agent on this project. Read it before writing any code.

---

## The primary instruction to the AI

> **You are working on *Subject Register*, a study instrument for CS:APP Chapter 2.**
>
> The author (a human) has the full markdown of CS:APP Chapter 2. **If you need any example value, worked derivation, or figure from the book that is not already quoted in the specs, ask the author for the chapter file.** Do **not** invent examples. Do **not** guess at figures. Do **not** paraphrase the book's prose from memory.
>
> Every test you write must cite a source (`§x.y, p.N`, or a figure, or a practice problem). If a test cannot be cited, it must be a property test and labeled as such.

This paragraph is the single most important sentence in the whole spec set. If the AI does not follow it, the project will drift into generic territory and lose the "I studied this book" feel that makes it a portfolio piece.

---

## Coding standards — frontend

- **ES modules**, `<script type="module">`. No transpilation, no bundler.
- **No framework.** No React, Vue, Svelte, Solid, Lit.
- **No CSS preprocessor.** Native CSS with custom properties.
- **No CSS-in-JS.** Styles live in `styles/`.
- **No external CDNs** for fonts, styles, scripts, or icons. Self-host or fall back to system.
- **No icons.** Use text. If a glyph is unavoidable, use a single-character Unicode symbol and document it in `styles/components.css`.
- **No `!important`.** Any appearance that requires `!important` is a design bug.
- **Tabular numerals everywhere numbers appear.** Set `font-variant-numeric: tabular-nums` at the input/formatter level, not ad hoc.

## Coding standards — Python

- **Python 3.11+**, `from __future__ import annotations` at the top of every file.
- **`ruff`** with default rules. Line length 100.
- **No third-party dependencies** except `pytest` and `pytest-cov` in dev.
- **Pure functions** in `oracle/`. No I/O inside `bits.py`, `extend.py`, `intmath.py`, `ieee754.py`, `toyfloat.py`. I/O happens only in `generate_fixtures.py`.
- **Type hints** on every public function.
- **Docstrings** cite the book (`"""CS:APP Eq. 2.3 — B2T_w(x)"""`).

## Definition of done (per feature)

A feature is done when:

1. The panel renders with correct values in `web/index.html`.
2. Its lens implements the full Lens protocol from P3.
3. Every value shown has a corresponding test in `tests/pytest/`.
4. Every interaction shown has a corresponding Playwright test in `tests/playwright/`.
5. The README's feature list links to it.
6. The design checklist (below) passes.

## PR / commit discipline

- One feature per PR. No cross-feature commits.
- Commit message format: `feat(F-09): encode 0.1 as single precision` — feature ID, then a real action.
- No `wip`, no `misc fixes`, no `updated stuff`.
- Every PR description must include:
  - Which feature ID(s) it touches
  - Which book section(s) it depends on
  - A one-sentence "what the reviewer should test manually"

## The design checklist (run before every PR that changes CSS or UI)

- [ ] I read `specs/01-design-system.md` in this session.
- [ ] No colors outside the token set.
- [ ] No font outside the two families.
- [ ] No rounded corners, no shadows, no gradients.
- [ ] Bit row renders on every participating panel.
- [ ] Cross-highlighting works between F-01, F-02, F-06, F-09.
- [ ] The **signature screenshot test** passes: screenshot → look → ask "would a stranger see this was made by someone who read Chapter 2?" → yes / no.
- [ ] No emoji, no icons, no illustrations.

## The correctness checklist (before merging any feature)

- [ ] Every displayed value traces to a test with a book citation.
- [ ] `pytest` passes locally and in CI.
- [ ] `playwright` passes locally and in CI.
- [ ] `fixtures.json` is regenerated and committed (fixtures_match passes).
- [ ] No new dependency added to `package.json` other than `@playwright/test`.

## What to do when the spec is ambiguous

1. **Stop coding.**
2. Re-read `specs/00-overview.md` and the relevant section of `specs/03-feature-catalog.md`.
3. If still ambiguous, **ask the author** with a concrete question:
   - ✅ *"For F-09's small-format comparator, should `0.1` be shown in the 6-bit format as `denormalized (0/4 × 1/8 = 0.0)`? The book's Figure 2.34 only shows 0..14; what should happen below 0?"*
   - ❌ *"How should I handle the small format?"*
4. Do not guess. Do not silently invent a default.

## What the AI must never do

- Never add a UI framework "to make things easier."
- Never add Tailwind or a CSS framework.
- Never introduce a third font family.
- Never use emoji or SVG icons.
- Never add a "hero section."
- Never add rounded corners, shadows, or gradients.
- Never generate example values not sourced from the book.
- Never write a test that asserts on an invented number.
- Never rewrite the design system without an explicit ask.
- Never claim a feature is done before Playwright passes.

## What the AI *should* do

- Ask for the chapter file whenever a value is unclear.
- Prefer **boring**, **readable**, **pure** code over clever code.
- Write one test per claim in the spec.
- Use the book's own examples as the default state for every panel.
- When in doubt, do less, do it exactly, cite the page.

## On working in small increments

The author is reviewing, not coding. PRs should be small enough that a reviewer can read the diff in under 10 minutes and verify correctness against the book by hand. If a PR touches more than one feature, split it.

## The "does it feel forced?" test

Before merging, ask the AI:

> *"If I only showed you the final screenshot, without any of these specs, would you think this was generated by 'make me a number visualizer' or by 'I just finished CS:APP Chapter 2'?"*

If the answer is the former, stop. Redesign. The whole point of the project is that the second answer is obviously true.