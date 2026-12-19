/* F-09 — IEEE 754 Studio (§2.4.2–2.4.3). Single/double decompose. */

import { store } from "../store.js";
import { bits32FromBytes, bytesFromBits32, bitArrayFromInt } from "../store.js";
import { encodeSingle, decodeSingle, f32 } from "../lib/ieee754.js";
import { setSegmentsFor } from "../bitrow.js";

export const lens = {
  precision: "single",
  mount(rootEl) {
    buildUI(rootEl);
    wireInputs();
    // segment colors for the shared 32-bit bit row: sign(0), exp(1-8), frac(9-31)
    setSegmentsFor(document.getElementById("f09-bitrow"), [{ start: 0, end: 1, cls: "seg-sign" }, { start: 1, end: 9, cls: "seg-exp" }, { start: 9, end: 32, cls: "seg-frac" }]);
    if (store.bits.every(b => b === 0)) store.setSubject(bytesFromBits32(0x3dcccccd)); // default 0.1
    render();
  },
  setSubject(bits) {
    render();
  },
  highlight() {},
};

function buildUI(rootEl) {
  rootEl.innerHTML = "";
  const fields = document.createElement("div");
  fields.className = "field-row";
  const decLabel = document.createElement("label"); decLabel.textContent = "decimal";
  const dec = document.createElement("input"); dec.id = "f09-dec"; dec.className = "field"; dec.placeholder = "0.1";
  const hexLabel = document.createElement("label"); hexLabel.textContent = "hex";
  const hex = document.createElement("input"); hex.id = "f09-hex"; hex.className = "field"; hex.placeholder = "0x3DCCCCCD";
  fields.append(decLabel, dec, hexLabel, hex);
  rootEl.appendChild(fields);

  const decomp = document.createElement("table");
  decomp.className = "ref decomp-table";
  decomp.id = "f09-decomp";
  rootEl.appendChild(decomp);

  const exact = document.createElement("table");
  exact.className = "ref exact-table";
  exact.id = "f09-exact";
  rootEl.appendChild(exact);

  const aha = document.createElement("div");
  aha.className = "aha";
  aha.id = "f09-aha";
  rootEl.appendChild(aha);

  const comp = document.createElement("div");
  comp.className = "comparator";
  comp.id = "f09-comp";
  rootEl.appendChild(comp);

  const special = document.createElement("div");
  special.className = "special-strip";
  special.id = "f09-special";
  rootEl.appendChild(special);
}

function wireInputs() {
  const dec = $("f09-dec");
  const hex = $("f09-hex");
  dec.dataset.active = "0"; hex.dataset.active = "0";
  [dec, hex].forEach(inp => {
    inp.addEventListener("focus", () => { inp.dataset.active = "1"; });
    inp.addEventListener("blur", () => { inp.dataset.active = "0"; });
  });
  dec.addEventListener("input", e => {
    try {
      const bits = encodeSingle(e.target.value);
      store.setSubject(bytesFromBits32(bits));
      if (hex.dataset.active !== "1") hex.value = "0x" + (bits >>> 0).toString(16).toUpperCase().padStart(8, "0");
    } catch { /* ignore invalid */ }
  });
  hex.addEventListener("input", e => {
    const v = parseInt(e.target.value.replace(/^0x/i, ""), 16);
    if (!isNaN(v)) store.setSubject(bytesFromBits32(v));
  });
  $("f09-prec-single").addEventListener("click", () => { lens.precision = "single"; setActive("f09-prec-single", "f09-prec-double"); render(); });
  $("f09-prec-double").addEventListener("click", () => { lens.precision = "double"; setActive("f09-prec-double", "f09-prec-single"); render(); });

  // special values
  const specials = [
    ["+0", 0x00000000], ["-0", 0x80000000], ["+∞", 0x7f800000], ["-∞", 0xff800000], ["NaN", 0x7fc00000],
  ];
  const strip = $("f09-special");
  specials.forEach(([label, bits]) => {
    const cell = document.createElement("div");
    cell.className = "special-cell";
    cell.textContent = label;
    cell.addEventListener("click", () => {
      store.setSubject(bytesFromBits32(bits));
      dec.value = "";
      hex.value = "0x" + bits.toString(16).toUpperCase().padStart(8, "0");
      render();
    });
    strip.appendChild(cell);
  });
}

function setActive(a, b) { $(a).classList.add("active"); $(b).classList.remove("active"); }

function render() {
  const bytes = store.bits;
  const v = bits32FromBytes(bytes);
  const dec = $("f09-dec");
  const hex = $("f09-hex");
  if (dec.dataset.active !== "1") dec.value = String(new DataView(new ArrayBuffer(4)).setUint32(0, v, false) && readFloat(v));
  if (hex.dataset.active !== "1") hex.value = "0x" + v.toString(16).toUpperCase().padStart(8, "0");

  const d = decodeSingle(v);
  const tbody = $("f09-decomp").querySelector("tbody") || buildTbody($("f09-decomp"));
  tbody.innerHTML = "";
  const rows = [
    ["sign s", d.sign],
    ["exponent e", d.exp_field + (d.exp_field !== null ? "  (biased)" : "")],
    ["fraction f", d.frac_field !== null ? d.frac_field.toString(2).padStart(23, "0") : "—"],
    ["E = e − 127", d.E !== null ? d.E : "—"],
    ["M = 1 + f", d.M !== null ? d.M.toString().slice(0, 16) : "—"],
    ["V = (−1)^s × M × 2^E", d.V !== null && d.V === d.V ? d.V.toString() : (d.V || "—")],
    ["category", d.category],
  ];
  rows.forEach(([k, val]) => {
    const tr = document.createElement("tr");
    const tdK = document.createElement("td"); tdK.textContent = k;
    const tdV = document.createElement("td"); tdV.textContent = String(val);
    tr.append(tdK, tdV);
    tbody.appendChild(tr);
  });

  // exact vs nearest
  const decVal = parseFloat(dec.value);
  const nearest = d.V;
  const err = decVal !== decVal || nearest === null || nearest !== nearest ? null : Math.abs(decVal - nearest);
  const etbody = $("f09-exact").querySelector("tbody") || buildTbody($("f09-exact"));
  etbody.innerHTML = "";
  const erows = [
    ["decimal input", isFinite(decVal) ? decVal.toString() : dec.value],
    ["nearest representable", nearest !== null && nearest === nearest ? nearest.toString() : "—"],
    ["absolute error |input − encoded|", err !== null ? err.toExponential(3) : "—"],
  ];
  erows.forEach(([k, val]) => {
    const tr = document.createElement("tr");
    const tdK = document.createElement("td"); tdK.textContent = k;
    const tdV = document.createElement("td"); tdV.textContent = String(val);
    tr.append(tdK, tdV);
    etbody.appendChild(tr);
  });

  // aha line
  const aha = $("f09-aha");
  if (Math.abs(decVal - 0.1) < 1e-9) {
    aha.textContent = "0.1 cannot be represented exactly. Its nearest float is " + nearest.toString() + ", which is why 0.1 + 0.2 ≠ 0.3.";
  } else {
    aha.textContent = "";
  }

  // small-format comparator (toy floats)
  const comp = $("f09-comp");
  comp.innerHTML = "";
  const ct = document.createElement("table");
  ct.className = "ref";
  const ctb = document.createElement("tbody");
  const hdr = document.createElement("tr");
  ["format", "bits", "category", "value"].forEach(t => { const th = document.createElement("th"); th.textContent = t; hdr.appendChild(th); });
  ctb.appendChild(hdr);
  [[6, 3, 2, 3], [8, 4, 3, 7]].forEach(([total, k, n, bias]) => {
    // take the relevant bits from the subject: for comparison, encode decVal into toy format
    const toyBits = encodeToy(decVal, k, n, bias);
    const td = decodeToy(toyBits, k, n, bias);
    const tr = document.createElement("tr");
    [total + "-bit", "0x" + toyBits.toString(16).toUpperCase(), td.category, td.V !== null && td.V === td.V ? td.V.toString() : (td.V || "—")].forEach(t => {
      const td = document.createElement("td"); td.textContent = t; tr.appendChild(td);
    });
    ctb.appendChild(tr);
  });
  ct.appendChild(ctb);
  comp.appendChild(document.createElement("div")).textContent = "Small-format comparator (book's toy formats)";
  comp.appendChild(ct);
}

function readFloat(v) {
  const dv = new DataView(new ArrayBuffer(4));
  dv.setUint32(0, v, false);
  return dv.getFloat32(0, false);
}

function buildTbody(table) {
  const tbody = document.createElement("tbody");
  table.appendChild(tbody);
  return tbody;
}

// minimal toy float encode: nearest representable
function encodeToy(value, k, n, bias) {
  const total = 1 + k + n;
  let best = 0, bestErr = Infinity;
  for (let c = 0; c < (1 << total); c++) {
    const d = decodeToy(c, k, n, bias);
    const vv = d.V;
    if (vv !== vv) continue;
    const err = Math.abs(value - vv);
    if (err < bestErr) { bestErr = err; best = c; }
  }
  return best;
}

function decodeToy(bits, k, n, bias) {
  const sign = (bits >> (k + n)) & 1;
  const exp = (bits >> n) & ((1 << k) - 1);
  const frac = bits & ((1 << n) - 1);
  let category, E, M, V;
  if (exp === 0) {
    E = 1 - bias; M = frac / (2 ** n);
    category = frac === 0 ? "zero" : "denormalized";
    V = (sign ? -1 : 1) * M * (2 ** E);
  } else if (exp === (1 << k) - 1 && frac === 0) {
    category = sign ? "-infinity" : "+infinity"; E = null; M = null; V = sign ? -Infinity : Infinity;
  } else if (exp === (1 << k) - 1) {
    category = "NaN"; E = null; M = null; V = NaN;
  } else {
    category = "normalized"; E = exp - bias; M = 1 + frac / (2 ** n);
    V = (sign ? -1 : 1) * M * (2 ** E);
  }
  return { sign, exp_field: exp, frac_field: frac, E, M, V, category };
}

function $(id) { return document.getElementById(id); }
