/* F-10 — Toy Float Formats (§2.4.3, satellite). Own 6-/8-bit pattern. */

import { decode as toyDecode, representableValues, FORMATS } from "../lib/toyfloat.js";

export const lens = {
  format: "8-bit",
  bits: 0x0b,
  mount(rootEl) {
    buildUI(rootEl);
    wireControls();
    render();
  },
  setSubject() {}, // satellite: no-op
  highlight() {},
  clearHighlight() {},
};

function buildUI(rootEl) {
  rootEl.innerHTML = "";
  const ctrl = document.createElement("div");
  ctrl.className = "toy-controls";
  const lbl = document.createElement("label"); lbl.textContent = "format";
  const sel = document.createElement("select");
  sel.id = "f10-sel";
  ["6-bit", "8-bit"].forEach(f => {
    const o = document.createElement("option"); o.value = f; o.textContent = f; sel.appendChild(o);
  });
  sel.value = lens.format;
  const hxLabel = document.createElement("label"); hxLabel.textContent = "hex";
  const hx = document.createElement("input"); hx.id = "f10-hex"; hx.className = "field"; hx.placeholder = "0x0B"; hx.value = "0x0B";
  ctrl.append(lbl, sel, hxLabel, hx);
  rootEl.appendChild(ctrl);

  const br = document.createElement("div");
  br.className = "toy-bitrow";
  br.id = "f10-bitrow";
  rootEl.appendChild(br);
  const idx = document.createElement("div");
  idx.className = "bitrow-index";
  idx.id = "f10-bitrow-index";
  rootEl.appendChild(idx);

  const decomp = document.createElement("table");
  decomp.className = "ref toy-decomp";
  decomp.id = "f10-decomp";
  rootEl.appendChild(decomp);

  const nl = document.createElement("div");
  nl.className = "number-line";
  nl.id = "f10-numberline";
  rootEl.appendChild(nl);

  const note = document.createElement("div");
  note.className = "smooth-note";
  note.id = "f10-note";
  rootEl.appendChild(note);

  rootEl._sel = sel;
  rootEl._hx = hx;
}

function wireControls() {
  const root = document.getElementById("f10-content");
  root._sel.addEventListener("change", e => {
    lens.format = e.target.value;
    lens.bits = 0;
    root._hx.value = "0x00";
    render();
  });
  root._hx.addEventListener("input", e => {
    const v = parseInt(e.target.value.replace(/^0x/i, ""), 16);
    const max = lens.format === "6-bit" ? 63 : 255;
    if (!isNaN(v) && v >= 0 && v <= max) { lens.bits = v; render(); }
  });
}

function render() {
  const fmt = FORMATS[lens.format];
  const d = toyDecode(lens.bits, fmt.k, fmt.n, fmt.bias);

  // bit row (own width)
  const br = document.getElementById("f10-bitrow");
  const idx = document.getElementById("f10-bitrow-index");
  br.innerHTML = ""; idx.innerHTML = "";
  const total = fmt.k + fmt.n + 1;
  for (let i = 0; i < total; i++) {
    const bit = document.createElement("div");
    bit.className = "bit";
    bit.style.width = "8px"; bit.style.height = "8px";
    const bitVal = (lens.bits >> (total - 1 - i)) & 1;
    if (bitVal) bit.classList.add("on");
    br.appendChild(bit);
    if (i % 4 === 0) {
      const lab = document.createElement("div");
      lab.textContent = String(i);
      lab.style.fontSize = "10px"; lab.style.color = "var(--ink-muted)";
      lab.style.flex = `0 0 ${(4 / total) * 100}%`;
      idx.appendChild(lab);
    }
  }

  // decomposition table
  const tbody = document.createElement("tbody");
  const rows = [
    ["sign", d.sign],
    ["exponent e", d.exp_field],
    ["E = e − bias", d.E !== null ? d.E : "—"],
    ["fraction f", d.frac_field],
    ["M = 1 + f", d.M !== null ? d.M.toString().slice(0, 16) : "—"],
    ["2^E × M", d.V !== null && d.V === d.V ? d.V.toString() : "—"],
    ["V (decimal)", d.V !== null && d.V === d.V ? d.V.toString() : (d.V || "—")],
    ["category", d.category],
  ];
  rows.forEach(([k, val]) => {
    const tr = document.createElement("tr");
    const tdK = document.createElement("td"); tdK.textContent = k;
    const tdV = document.createElement("td"); tdV.textContent = String(val);
    tr.append(tdK, tdV);
    tbody.appendChild(tr);
  });
  const table = document.getElementById("f10-decomp");
  table.innerHTML = "";
  table.appendChild(tbody);

  // number line
  const nl = document.getElementById("f10-numberline");
  nl.innerHTML = "";
  const vals = representableValues(fmt.k, fmt.n, fmt.bias);
  const track = document.createElement("div");
  track.className = "track";
  nl.appendChild(track);
  const step = vals.length > 1 ? 100 / (vals.length - 1) : 0;
  vals.forEach((v, i) => {
    const tick = document.createElement("div");
    tick.className = "tick";
    tick.style.left = String(step * i) + "%";
    if (v === d.V) tick.classList.add("label");
    nl.appendChild(tick);
  });
  const marker = document.createElement("div");
  marker.className = "marker";
  const pos = vals.indexOf(d.V);
  marker.style.left = (pos >= 0 ? step * pos : 0) + "%";
  nl.appendChild(marker);

  const note = document.getElementById("f10-note");
  if (d.category === "denormalized") {
    note.textContent = "Denormalized: E = 1 − bias, not −bias — the gap to the smallest normalized is exactly one ULP.";
  } else {
    note.textContent = "";
  }
}
