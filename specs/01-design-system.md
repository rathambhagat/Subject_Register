# P2 — Design System: "The Laboratory Ledger"

Every screen should feel like a page in the notebook of an engineer reading Chapter 2. Paper. Ink. Rules. Figures. Highlighted bit.

The design system is enforced by `styles/tokens.css`. **If a design decision is not derivable from tokens here, it is not allowed.**

## Reference materials (mood, not copy)

Look at, before writing CSS:

- Printed lab notebooks and engineering worksheets (ruled, not graph-paper grey)
- Swiss-style book typography: hairline rules, mono labels, serif prose
- The figures *in* CS:APP itself (thin rules, tabular numbers, no decorative color)
- Michael Nöll's monospace graphic work; Beatrice Warde's *The Crystal Goblet*
- NOT: dribbble dashboards, GitHub dark mode, Vercel/Linear marketing pages

## 1. Tokens

### Color

```
--paper:        #F6F2E9   /* warm cream, default surface */
--paper-edge:   #EFE9DB   /* slightly darker, for inset areas */
--paper-dark:   #232320   /* carbon copy, optional dark mode — never pitch black */
--ink:          #24211C   /* graphite — primary text and "on" bits */
--ink-muted:    #6B6557   /* captions, empty states */
--rule:         #D6CFC0   /* hairlines between panels */
--accent:       #A8442B   /* terracotta — the *currently highlighted* bit only */
--signal:       #2F4F45   /* deep forest — valid/on state, sparingly */
```

**Rules for color:**

- `--accent` is *only* used to mark the currently hovered or focused bit/byte. It is not a brand color; it is a state.
- `--signal` marks "this value is representable / this operation is valid". Never for emphasis.
- **No other colors are allowed.** No green "success". No red "error". No colored badges.

### Typography

```
--font-serif:  "Iowan Old Style", "Charter", "Source Serif 4", Georgia, serif;
--font-mono:   "JetBrains Mono", "IBM Plex Mono", "Berkeley Mono", ui-monospace, monospace;
--font-sans:   /* intentionally absent — mono handles chrome, serif handles prose */
```

| Role | Font | Size | Details |
|---|---|---|---|
| Panel title | serif | 22px / 1.25 | Roman, not bold |
| Panel eyebrow (section label, e.g. "§2.4.2") | mono | 11px | Uppercase, `letter-spacing: 0.12em` |
| Prose | serif | 16px / 1.55 | Body |
| Numeric / hex / bits | mono | 14px | **Tabular figures required**: `font-variant-numeric: tabular-nums` |
| Buttons, small chrome | mono | 12px | Uppercase, `letter-spacing: 0.08em` |
| Caption / empty state | serif italic | 14px | `--ink-muted` |

Do not introduce a third family. Do not use Inter, Geist, Söhne, or system default sans.

### Spacing & grid

8px base. Only these values allowed: `4, 8, 12, 16, 24, 32, 48, 64, 96`. No arbitrary values.

The page has a **single 1px rule every 96px** running vertically down the left of the content column, like the margin rule in a notebook. Content sits right of it.

### Radii & shadow

```
--radius: 0px;
--shadow: none;
```

Panels are **not** cards. There are no rounded corners, no drop shadows, no background fills on panels. Panels are delimited by 1px hairline rules (`--rule`) and 32px vertical whitespace.

## 2. The Bit Row (the signature element)

Every panel that participates in the shared subject carries a **bit row**.

```
[•][•][•][•]  [•][•][•][•]  [•][•][•][•]  ...
 └── nibble ──┘ └── nibble ──┘
    gap 6px      gap 6px       gap 2px within nibble
```

- Each bit: 8×8px square, 1px hairline border (`--rule`), transparent fill.
- "On" bits: filled with `--ink`.
- Bits in the currently-hovered byte: outline switches to `--accent` (90ms ease).
- The bit row appears at the top of each panel, mono index numbers below every 4th bit (`0`, `4`, `8`, …) in 10px `--ink-muted`.
- **Hovering any bit in any panel highlights the same index across all visible panels.** This is the single "wow" interaction — it must be instant.

## 3. Layout

- Single column, max width **880px**, centered, generous margin.
- Panels are separated by a full-width hairline (`--rule`) and 48px vertical whitespace.
- Panel header: eyebrow (mono, `§2.x.y`) on line 1, serif title on line 2, followed by an optional 1-sentence prose descriptor in `--ink-muted` italic.
- Panels may have a **right-side toolbar** (mono buttons: "hex", "dec", "bin", "copy"). No icons.

## 4. Buttons & inputs

**Buttons:**

- Rectangle (no radius).
- 1px hairline border (`--ink`), transparent fill, mono uppercase label, `letter-spacing: 0.08em`, 12px.
- Hover: label underlines.
- Active: label underlines and 1px underline appears *below* the border in `--accent`.

**Text inputs:**

- No border. 1px bottom rule only (`--rule`). On focus, bottom rule becomes `--ink` (no glow).
- Mono font, tabular figures, 14px.
- Placeholder in `--ink-muted` italic serif.

**Selects / toggles:**

- Segmented control style: adjacent rectangles, one hairline between. Active segment has `--ink` fill and `--paper` text.

## 5. Motion

- **Only two transitions allowed:** bit hover outline (90ms ease), panel content update (120ms ease).
- No fade-up on scroll. No parallax. No confetti. No staggered entry animations. No "loading shimmer".

## 6. Empty states

A single italic serif sentence in `--ink-muted`. Example:

> *Enter a value to begin.*

No emoji, no illustration, no "get started" CTA.

## 7. Cross-highlighting contract

Every panel that participates in the shared subject exposes:

- `panel.highlightBit(index)` — outline bit `index` in `--accent`.
- `panel.clearHighlight()` — remove all outlines.
- `panel.setSubject(bits32)` — re-render from a new subject.

Every interactive element that changes the subject calls a single dispatcher (`store.setSubject(bits)`), which in turn calls each registered lens. **No lens mutates the subject directly.**

## 8. Forbidden list — the anti-vibe-code charter

These are prohibited on pain of rejection in review. They are what make "AI-generated" visible at a glance:

- ❌ Glassmorphism, backdrop-filter blur
- ❌ Purple-to-blue gradients (or any gradient)
- ❌ Pill-shaped buttons
- ❌ Hero illustrations, SVG blobs, gradient meshes
- ❌ Emoji icons
- ❌ "Modern SaaS" spacing (grid of cards with 48px gaps)
- ❌ Inter / Geist / Söhne / system-sans for body
- ❌ Dark mode as default
- ❌ Neon-on-black, glow effects, pulse animations
- ❌ "Hacker terminal" aesthetic (green on black, blinking cursor)
- ❌ Rounded corners
- ❌ Shadow-based depth
- ❌ Fake testimonials, fake stats, fake "trusted by" logos
- ❌ Any animation beyond the two allowed above

## 9. The signature screenshot test

Before merging any visual change, screenshot it. Ask:

> Would a stranger looking at this single image know that **a person who read Chapter 2** made it — *not* that a language model was asked to "build a number visualizer"?

If not — redesign. This test overrides all other rules. It is the only test that matters for the aesthetic.