/* F-02 — Byte Inspector (§2.1.3). Little/big-endian byte strips side by side. */

import { store } from "../store.js";
import { bits32FromBytes, bytesFromBits32 } from "../store.js";

let mountRoot = null;

export const lens = {
  endian: "LE",
  width: 32,
  mount(rootEl) {
    mountRoot = rootEl;
    buildUI(rootEl);
    wireControls();
    render();
  },
  setSubject(bits) {
    render();
  },
  highlight() {},
};

function buildUI(rootEl) {
  rootEl.innerHTML = "";
  const wrap = document.createElement("div");
  wrap.className = "endian-strip";

  const le = endianPanel("Little-endian", "LE");
  const be = endianPanel("Big-endian", "BE");
  wrap.appendChild(le);
  wrap.appendChild(be);
  rootEl.appendChild(wrap);

  const interp = document.createElement("div");
  interp.className = "interp-row";
  const intCard = card("as int", "identical to subject bits");
  const floatCard = card("as float", "IEEE-754 single re-interpretation");
  const ptrCard = card("as void *", "subject zero-extended to word width");
  interp.appendChild(intCard);
  interp.appendChild(floatCard);
  interp.appendChild(ptrCard);
  rootEl.appendChild(interp);

  rootEl._le = le;
  rootEl._be = be;
  rootEl._cards = { int: intCard, float: floatCard, ptr: ptrCard };
}

function endianPanel(name, which) {
  const div = document.createElement("div");
  div.className = "endian";
  div.dataset.endian = which;
  const lab = document.createElement("div");
  lab.className = "label";
  lab.textContent = name;
  const row = document.createElement("div");
  row.className = "byte-row";
  row.dataset.which = which;
  div.appendChild(lab);
  div.appendChild(row);
  return div;
}

function card(title, sub) {
  const div = document.createElement("div");
  div.className = "interp";
  const t = document.createElement("div");
  t.textContent = title;
  t.style.fontWeight = "normal";
  const s = document.createElement("div");
  s.textContent = sub;
  s.style.fontSize = "11px";
  s.style.color = "var(--ink-muted)";
  s.style.marginTop = "4px";
  div.appendChild(t);
  div.appendChild(s);
  return div;
}

function wireControls() {
  // toggles live in index.html toolbar; bind here
  const els = {
    LE: $("f02-endian-le"),
    BE: $("f02-endian-be"),
    "32": $("f02-width-32"),
    "64": $("f02-width-64"),
  };
  Object.entries(els).forEach(([k, el]) => {
    el.addEventListener("click", () => {
      Object.values(els).forEach(e => e.classList.remove("active"));
      el.classList.add("active");
      if (k === "LE" || k === "BE") { lens.endian = k; render(); }
      else { lens.width = Number(k); store.wordWidth = Number(k); render(); }
    });
  });
}

function render() {
  const bytes = store.bits; // 4 bytes MSB-first (32-bit subject)
  const v = bits32FromBytes(bytes);
  const width = lens.width;
  const bytes8 = width === 64 ? new Uint8Array([0, 0, 0, 0, bytes[0], bytes[1], bytes[2], bytes[3]]) : bytes;
  const nBytes = width === 64 ? 8 : 4;

  const leBytes = [];
  const beBytes = [];
  for (let i = 0; i < nBytes; i++) {
    leBytes.push(bytes8[nBytes - 1 - i]); // LSB first
    beBytes.push(bytes8[i]);              // MSB first
  }

  fillStrip(mountRoot._le, leBytes, width);
  fillStrip(mountRoot._be, beBytes, width);

  // interpretation cards
  const f32 = new DataView(new ArrayBuffer(4));
  f32.setUint32(0, v, false);
  const fval = f32.getFloat32(0, false);
  const ptr = width === 64 ? "0x00000000" + hex8(bytes) : hex8(bytes);

  setCard(mountRoot._cards.int, "0x" + v.toString(16).padStart(8, "0"));
  setCard(mountRoot._cards.float, fval.toString());
  setCard(mountRoot._cards.ptr, ptr);
}

function fillStrip(panel, bytes, width) {
  const row = panel.querySelector(".byte-row");
  row.innerHTML = "";
  bytes.forEach((b, i) => {
    const cell = document.createElement("div");
    cell.className = "byte";
    cell.textContent = "0x" + b.toString(16).toUpperCase().padStart(2, "0");
    const addr = document.createElement("span");
    addr.className = "addr";
    addr.textContent = "0x" + (0x100 + i).toString(16).toUpperCase() + ":";
    cell.insertBefore(addr, cell.firstChild);
    cell.addEventListener("click", () => store.focusByte(i));
    cell.addEventListener("mouseenter", () => cell.classList.add("highlighted"));
    cell.addEventListener("mouseleave", () => cell.classList.remove("highlighted"));
    row.appendChild(cell);
  });
}

function setCard(card, text) {
  card.children[0].textContent = text;
}

function hex8(bytes) {
  return Array.from(bytes).map(b => b.toString(16).padStart(2, "0")).join("");
}

function $(id) { return document.getElementById(id); }
