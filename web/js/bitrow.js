/* Bit row — the signature element (specs/01-design-system.md §2).
   32 bits, grouped in nibbles, indexed every 4th bit.
   Hovering a bit focuses that index across all panels via the store. */

import { store } from "../store.js";

const WIDTH = 32;

const controllers = new WeakMap();

export function mountBitrow(rootEl) {
  rootEl.innerHTML = "";
  const indexEl = rootEl.nextElementSibling && rootEl.nextElementSibling.classList.contains("bitrow-index")
    ? rootEl.nextElementSibling
    : null;
  if (indexEl) indexEl.innerHTML = "";

  for (let nibble = 0; nibble < WIDTH / 4; nibble++) {
    const nb = document.createElement("div");
    nb.className = "nibble";
    for (let i = 0; i < 4; i++) {
      const index = nibble * 4 + i;
      const bit = document.createElement("div");
      bit.className = "bit";
      bit.dataset.index = String(index);
      bit.addEventListener("mouseenter", () => store.focusBit(index));
      bit.addEventListener("mouseleave", () => store.focusNone());
      nb.appendChild(bit);
    }
    rootEl.appendChild(nb);
  }

  for (let i = 0; i < WIDTH; i += 4) {
    const lab = document.createElement("div");
    lab.textContent = String(i);
    lab.style.flex = `0 0 ${(4 / WIDTH) * 100}%`;
    if (indexEl) indexEl.appendChild(lab);
  }

  let segments = []; // per-instance [{start, end, cls}]

  render();
  store.subscribe({ setSubject: render, highlight: render });

  function bitElem(index) {
    return rootEl.children[Math.floor(index / 4)].children[index % 4];
  }

  function render() {
    const bytes = store.bits;
    const focused = store.focusedBit;
    const hb = store.highlightedByte;
    for (let i = 0; i < WIDTH; i++) {
      const byte = Math.floor(i / 8);
      const within = i % 8;
      const on = !!(bytes[byte] & (1 << (7 - within)));
      let cls = "bit";
      if (on) cls += " on";
      if (i === focused) cls += " focused";
      if (hb >= 0 && Math.floor(i / 8) === hb) cls += " bytehl";
      const seg = segments.find(s => i >= s.start && i < s.end);
      if (seg) cls += " " + seg.cls;
      rootEl.children[Math.floor(i / 4)].children[i % 4].className = cls;
    }
  }

  const ctrl = {
    setSegments(segs) {
      segments = segs;
      render();
    },
  };
  controllers.set(rootEl, ctrl);
  return ctrl;
}

export function setSegmentsFor(rootEl, segs) {
  const ctrl = controllers.get(rootEl);
  if (ctrl) ctrl.setSegments(segs);
}
