/* F-15 — Classic Pitfalls Gallery (§2.2.5, §2.2.8, §2.4.5, satellite). */

export const lens = {
  mount(rootEl) {
    buildUI(rootEl);
  },
  setSubject() {},
  highlight() {},
  clearHighlight() {},
};

const PITFALLS = [
  {
    title: "200 * 300 * 400 * 500 overflows int",
    src: "§Introduction to Ch. 2, p.35",
    code: "200 * 300 * 400 * 500",
    actual: "-884,901,888",
    why: "The product is computed in 32-bit int and overflows; the true product 12,000,000,000 does not fit, so the low 32 bits are interpreted as a negative two's-complement number.",
    fix: null,
  },
  {
    title: "-1 < 0U is false",
    src: "§2.2.5, p.111",
    code: "-1 < 0U",
    actual: "false",
    why: "The usual arithmetic conversions promote -1 to unsigned (UMax = 4,294,967,295), so the comparison is 4,294,967,295 < 0, which is false.",
    fix: null,
  },
  {
    title: "sum_elements(a, 0) segfaults",
    src: "§PP 2.25, p.119",
    code: "for (i = 0; i <= length - 1; i++)  /* unsigned length = 0 */",
    actual: "would segfault (infinite loop)",
    why: "length - 1 on unsigned length = 0 wraps to UINT_MAX, so the loop condition i <= UINT_MAX never becomes false.",
    fix: "Change the loop to i < length, or use a signed length.",
  },
  {
    title: "strlonger(\"a\", \"abc\") == true",
    src: "§PP 2.26, p.119",
    code: "strlen(s) - strlen(t) > 0  /* size_t, unsigned */",
    actual: "true (wrong)",
    why: "strlen returns size_t (unsigned). \"a\" - \"abc\" wraps to a huge unsigned value, which is > 0, so the shorter string is reported as longer.",
    fix: "Compare lengths directly without subtracting, or cast to a signed type.",
  },
  {
    title: "(3.14 + 1e20) - 1e20 == 0.0",
    src: "§2.4.5, p.159",
    code: "(3.14 + 1e20) - 1e20",
    actual: "0.0",
    why: "At the magnitude of 1e20, the ULP exceeds 3.14, so 3.14 + 1e20 rounds to 1e20; subtracting 1e20 yields 0.0. Floating-point addition is not associative.",
    fix: null,
  },
];

function buildUI(rootEl) {
  rootEl.innerHTML = "";
  const container = document.createElement("div");
  container.className = "pitfalls";
  const aha = document.createElement("div");
  aha.className = "pitfall-aha";
  aha.textContent = "Every one of these is a working program. Every one of these was a real bug.";
  container.appendChild(aha);
  PITFALLS.forEach(p => {
    const card = document.createElement("div");
    card.className = "pitfall-card";
    const t = document.createElement("div");
    t.textContent = p.title;
    t.style.fontFamily = "var(--font-serif)";
    t.style.fontSize = "13px";
    t.style.marginBottom = "6px";
    const src = document.createElement("div");
    src.textContent = p.src;
    src.style.fontFamily = "var(--font-mono)";
    src.style.fontSize = "10px";
    src.style.letterSpacing = "0.08em";
    src.style.textTransform = "uppercase";
    src.style.color = "var(--ink-muted)";
    src.style.marginBottom = "6px";
    const code = document.createElement("div");
    code.className = "pitfall-code";
    code.textContent = p.code;
    const actual = document.createElement("div");
    actual.className = "pitfall-actual";
    actual.textContent = "Actual: " + p.actual;
    const why = document.createElement("div");
    why.className = "pitfall-why";
    why.textContent = p.why;
    card.append(t, src, code, actual, why);
    if (p.fix) {
      const fix = document.createElement("div");
      fix.className = "pitfall-fix";
      fix.textContent = "Fix: " + p.fix;
      card.appendChild(fix);
    }
    container.appendChild(card);
  });
  rootEl.appendChild(container);
}
