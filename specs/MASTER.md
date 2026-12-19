# Subject Register — Spec Master Index

A study instrument for the fact that **the same bits mean different things**.

> Built while working through *Computer Systems: A Programmer's Perspective* (3e), Chapter 2.

## Files in this spec set

| # | File | What it covers |
|---|---|---|
| P1 | `00-overview.md` | Vision, author note, chapter contents list, scope, success criteria |
| P2 | `01-design-system.md` | The aesthetic ("Laboratory Ledger") — typography, color, bit row, anti-vibe-code rules |
| P3 | `02-architecture.md` | File tree, frontend, Python oracle, fixture pipeline, data model |
| P4 | `03-feature-catalog.md` | All 15 features; full spec for the 6 v1 features |
| P5 | `04-test-cases.md` | Test matrix derived from the book's own examples |
| P6 | `05-workflow-and-ai-brief.md` | How to work with the AI; the "ask for the chapter file" instruction; coding standards |
| P7 | `06-presentation.md` | README, GitHub, LinkedIn, screenshots |

## Read order for an AI agent

1. `00-overview.md` — understand *what and why*
2. `05-workflow-and-ai-brief.md` — **before you write any code**, follow this
3. `02-architecture.md` — know the shape of the repo
4. `01-design-system.md` — before you write any CSS
5. `03-feature-catalog.md` — the actual panels
6. `04-test-cases.md` — while implementing
7. `06-presentation.md` — at the end

## Before writing code, the AI agent must know:

- **The author has the full CS:APP Chapter 2 markdown file.** If you need any example value from the book that is not already quoted in these specs, **ask the author for the file**. Do not invent examples.
- **No framework.** No React, Vue, Svelte, Tailwind, or bundler. Plain HTML + CSS + ES modules.
- **Python is used only for the oracle** (correctness reference) and tests. Never for the UI.
- **Every visual decision must pass the design system's signature screenshot test** (see P2).