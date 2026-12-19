/* F-06 — Integer Encodings (§2.2.2–2.2.3). Unsigned vs two's complement bars. */

import { store } from "../store.js";
import { bits32FromBytes, bitArrayFromInt } from "../store.js";
import { B2U, B2T, T2U, U2T, TMin, TMax, UMax } from "../lib/bits.js";

export const lens = {
  mode: "signed",
  mount(rootEl) {
    buildUI(rootEl);
    wireToggle();
    render();
  },
  setSubject(bits) {
    render();
  },
  highlight() {},
};

function buildUI(rootEl) {
  rootEl.innerHTML = "";
  const w = document.createElement("div");
  w.className = "weight-row";
  w.id = "f06-weights";
  rootEl.appendChild(w);

  const bars = document.createElement("div");
  bars.className = "bars";
  bars.id = "f06-bars";
  rootEl.appendChild(bars);

  const labels = document.createElement("div");
  labels.className = "bar-labels";
  labels.id = "f06-bar-labels";
  rootelAppend(rootEl, labels);

  const readout = document.createElement("div");
  readout.className = "readout";
  readout.id = "f06-readout";
  rootEl.appendChild(readout);

  const range = document.createElement("div");
  range.className = "range";
  range.id = "f06-range";
  rootEl.appendChild(range);

  const sc = document.createElement("div");
  sc.className = "shortcut";
  sc.id = "f06-shortcut";
  rootEl.appendChild(sc);
}

function rootelAppend(rootEl, node) { rootEl.appendChild(node); }

function wireToggle() {
  $("f06-mode-signed").addEventListener("click", () => { lens.mode = "signed"; setActive("f06-mode-signed", "f06-mode-unsigned"); render(); });
  $("f06-mode-unsigned").addEventListener("click", () => { lens.mode = "unsigned"; setActive("f06-mode-unsigned", "f06-mode-signed"); render(); });
}

function setActive(a, b) { $(a).classList.add("active"); $(b).classList.remove("active"); }

function render() {
  const bytes = store.bits;
  const v = bits32FromBytes(bytes);
  const bits = bitArrayFromInt(v, 32);

  // weight row: contribution above, signed weight below
  const weights = [];
  for (let i = 0; i < 32; i++) {
    const bitIndexFromLSB = 31 - i; // bit i (MSB-first) has weight 2^(31-i)
    weights.push(2 ** bitIndexFromLSB);
  }
  const weightRow = $("f06-weights");
  weightRow.innerHTML = "";
  bits.forEach((b, i) => {
    const span = document.createElement("span");
    span.style.flex = "0 0 3.125%";
    span.textContent = b ? String(weights[i]) : "";
    span.style.color = "var(--ink-muted)";
    span.style.fontSize = "10px";
    weightRow.appendChild(span);
  });

  // bars
  const bars = $("f06-bars");
  bars.innerHTML = "";
  const unsignedSVG = barChart(bits, false);
  const tsvcSVG = barChart(bits, true);
  bars.appendChild(unsignedSVG);
  bars.appendChild(tsvcSVG);

  const labels = $("f06-bar-labels");
  labels.innerHTML = "";
  const uSum = B2U(bits);
  const tSum = B2T(bits);
  const labU = document.createElement("span"); labU.textContent = "Σ unsigned = " + uSum;
  const labT = document.createElement("span"); labT.textContent = "Σ two's comp = " + tSum;
  labels.append(labU, labT);

  // readout
  const ro = $("f06-readout");
  ro.innerHTML = "";
  const line1 = document.createElement("div");
  line1.textContent = "Unsigned  (B2U₃₂):   " + uSum.toLocaleString();
  const line2 = document.createElement("div");
  line2.textContent = "Two's comp  (B2T₃₂):   " + tSum.toLocaleString();
  ro.append(line1, line2);

  // range
  const rg = $("f06-range");
  rg.textContent = "TMin₃₂ = " + TMin(32).toLocaleString() + "   TMax₃₂ = " + TMax(32).toLocaleString() + "   UMax₃₂ = " + UMax(32).toLocaleString();

  // shortcut
  const sc = $("f06-shortcut");
  sc.textContent = "T2U₃₂(" + tSum + ") = " + T2U(tSum, 32).toLocaleString() + "    U2T₃₂(" + uSum + ") = " + U2T(uSum, 32).toLocaleString();
}

function barChart(bits, twoComp) {
  const svgNS = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(svgNS, "svg");
  svg.setAttribute("width", "430");
  svg.setAttribute("height", "140");
  svg.style.border = "1px solid var(--rule)";
  svg.style.display = "block";
  svg.style.marginRight = "16px";

  // collect set bits with weights
  const setBits = [];
  for (let i = 0; i < 32; i++) {
    if (bits[i]) {
      const lsbIndex = 31 - i;
      setBits.push({ i, weight: 2 ** lsbIndex, signBit: i === 0 });
    }
  }
  if (setBits.length === 0) return svg;

  const maxWeight = Math.max(...setBits.map(s => s.weight));
  const maxWidth = 160;

  let x = 30;
  setBits.forEach(s => {
    if (twoComp && s.signBit) {
      // leftward grey bar for sign bit
      const w = Math.max(2, (s.weight / maxWeight) * maxWidth);
      const rect = document.createElementNS(svgNS, "rect");
      rect.setAttribute("x", x - w);
      rect.setAttribute("y", 70);
      rect.setAttribute("width", String(w));
      rect.setAttribute("height", "10");
      rect.setAttribute("fill", "none");
      rect.setAttribute("stroke", "var(--ink-muted)");
      rect.setAttribute("stroke-width", "1");
      svg.appendChild(rect);
    } else {
      const w = Math.max(2, (s.weight / maxWeight) * maxWidth);
      const rect = document.createElementNS(svgNS, "rect");
      rect.setAttribute("x", String(x));
      rect.setAttribute("y", String(twoComp ? 30 : 70));
      rect.setAttribute("width", String(w));
      rect.setAttribute("height", "10");
      rect.setAttribute("fill", "none");
      rect.setAttribute("stroke", twoComp ? "var(--ink)" : "var(--signal)");
      rect.setAttribute("stroke-width", "1");
      svg.appendChild(rect);
      x += w;
    }
  });

  // baseline
  const base = document.createElementNS(svgNS, "line");
  base.setAttribute("x1", "30"); base.setAttribute("y1", String(twoComp ? 42 : 82));
  base.setAttribute("x2", String(x > 30 ? x : 30 + maxWidth)); base.setAttribute("y2", base.getAttribute("y1"));
  base.setAttribute("stroke", "var(--rule)");
  base.setAttribute("stroke-width", "1");
  svg.appendChild(base);

  return svg;
}

function $(id) { return document.getElementById(id); }
