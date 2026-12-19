/* F-01 — Number Base (§2.1.1). Hex/binary/decimal synchronized + power-of-2 table. */

import { store } from "../store.js";
import { bits32FromBytes, bytesFromBits32, bitArrayFromInt, hexFromBits32, bitArrayFromInt as bitsFromInt } from "../store.js";
import { B2U, B2T } from "../lib/bits.js";

const HEX_DIGITS = "0123456789ABCDEF";

export const lens = {
  mount(rootEl) {
    buildReference(rootEl);
    wireInputs();
    // initialize subject to default if store is empty
    if (store.bits.every(b => b === 0)) store.setSubject(bytesFromBits32(0x00003039));
  },
  setSubject(bits) {
    const v = bits32FromBytes(bits);
    const hexInp = $("f01-hex");
    const binInp = $("f01-bin");
    const decInp = $("f01-dec");
    if (hexInp && hexInp.dataset.active !== "1") hexInp.value = hexFromBits32(v);
    if (binInp && binInp.dataset.active !== "1") binInp.value = formatBinary(v);
    if (decInp && decInp.dataset.active !== "1") decInp.value = String(B2T(bitArrayFromInt(v, 32)));
    renderPowTable(v);
  },
  highlightBit() {},
  clearHighlight() {},
};

function buildReference(rootEl) {
  // Powers of 2 strip (n = 0..31)
  const pow = document.createElement("table");
  pow.className = "ref pow-table";
  const thead = document.createElement("thead");
  const hrow = document.createElement("tr");
  ["n", "2^n (hex)", "2^n (dec)"].forEach(t => { const th = document.createElement("th"); th.textContent = t; hrow.appendChild(th); });
  thead.appendChild(hrow);
  pow.appendChild(thead);
  const tbody = document.createElement("tbody");
  for (let n = 0; n < 32; n++) {
    const tr = document.createElement("tr");
    tr.dataset.n = String(n);
    const tdN = document.createElement("td"); tdN.textContent = String(n);
    const tdH = document.createElement("td"); tdH.textContent = "0x" + (1 << n).toString(16).toUpperCase().padStart(8, "0");
    const tdD = document.createElement("td"); tdD.textContent = String(1 << n);
    tr.append(tdN, tdH, tdD);
    tbody.appendChild(tr);
  }
  pow.appendChild(tbody);
  rootEl.appendChild(pow);

  // Hex digit table
  const hx = document.createElement("table");
  hx.className = "ref hex-table";
  const rows = [];
  for (let d = 0; d < 16; d++) rows.push(d);
  const hxbody = document.createElement("tbody");
  // two rows of 8
  for (let r = 0; r < 2; r++) {
    const tr = document.createElement("tr");
    for (let c = 0; c < 8; c++) {
      const d = r * 8 + c;
      const cell = document.createElement("td");
      cell.textContent = HEX_DIGITS[d] + " = " + d + " = " + (d >>> 0).toString(2).padStart(4, "0");
      tr.appendChild(cell);
    }
    hxbody.appendChild(tr);
  }
  hx.appendChild(hxbody);
  rootEl.appendChild(hx);

  // Worked example
  const we = document.createElement("div");
  we.className = "worked";
  we.textContent = "Expand 0x173A4C: 1→0001, 7→0111, 3→0011, A→1010, 4→0100, C→1100 → 000101110011101001001100";
  rootEl.appendChild(we);
}

function wireInputs() {
  const fields = ["f01-hex", "f01-bin", "f01-dec"];
  fields.forEach(id => {
    const inp = $(id);
    inp.dataset.active = "0";
    inp.addEventListener("focus", () => { inp.dataset.active = "1"; });
    inp.addEventListener("blur", () => { inp.dataset.active = "0"; });
  });
  $("f01-hex").addEventListener("input", e => {
    const v = bits32FromHex(e.target.value);
    if (!isNaN(v)) store.setSubject(bytesFromBits32(v));
  });
  $("f01-bin").addEventListener("input", e => {
    const bits = e.target.value.replace(/\s/g, "");
    if (/^[01]{32}$/.test(bits)) store.setSubject(bytesFromBits32(parseInt(bits, 2) >>> 0));
  });
  $("f01-dec").addEventListener("input", e => {
    const v = parseInt(e.target.value, 10);
    if (!isNaN(v)) store.setSubject(bytesFromBits32(v));
  });
  $("f01-copy").addEventListener("click", () => {
    navigator.clipboard.writeText($("f01-hex").value);
  });
}

function formatBinary(v) {
  return bitArrayFromInt(v, 32).map(b => b).join("").match(/.{1,4}/g).join(" ");
}

function renderPowTable(v) {
  const signBit = !!(v & 0x80000000);
  document.querySelectorAll("#f01 .pow-table tbody tr").forEach(tr => {
    const n = Number(tr.dataset.n);
    const bitIsSet = !!(v & (1 << (31 - n)));
    tr.classList.toggle("signbit", n === 31 && signBit);
  });
}

function $(id) { return document.getElementById(id); }
