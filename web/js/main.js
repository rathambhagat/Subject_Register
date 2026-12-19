/* Bootstrap: mount panels, wire the shared store, mount the signature bit row. */

import { store } from "./store.js";
import { mountBitrow } from "./bitrow.js";
import * as f01 from "./lenses/f01-number-base.js";
import * as f02 from "./lenses/f02-byte-inspector.js";
import * as f06 from "./lenses/f06-integer-encodings.js";
import * as f09 from "./lenses/f09-ieee754-studio.js";
import * as f10 from "./lenses/f10-toy-floats.js";
import * as f15 from "./lenses/f15-pitfalls.js";

const PANELS = [
  { id: "f01", lens: f01.lens, bitrow: true },
  { id: "f02", lens: f02.lens, bitrow: true },
  { id: "f06", lens: f06.lens, bitrow: true },
  { id: "f09", lens: f09.lens, bitrow: true },
  { id: "f10", lens: f10.lens, bitrow: false },
  { id: "f15", lens: f15.lens, bitrow: false },
];

function main() {
  // mount the signature bit row on participating panels
  PANELS.forEach(p => {
    if (p.bitrow) {
      const el = document.getElementById(p.id + "-bitrow");
      if (el) mountBitrow(el);
    }
  });

  // mount each lens into its content area and subscribe to the store
  PANELS.forEach(p => {
    const root = document.getElementById(p.id + "-content");
    if (root) {
      p.lens.mount(root);
      store.subscribe(p.lens);
    }
  });

  // initialize the shared subject to the v1 default (12,345 = 0x00003039)
  if (store.bits.every(b => b === 0)) {
    store.setSubject(new Uint8Array([0x00, 0x00, 0x30, 0x39]));
  }
}

document.addEventListener("DOMContentLoaded", main);
