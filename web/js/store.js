/* Shared subject store (specs/03-architecture.md §"Data model").
   One 32-bit pattern (Uint8Array, 4 bytes, MSB-first by byte).
   Lenses subscribe; only the store mutates the subject. */

export const store = {
  bits: new Uint8Array(4),
  wordWidth: 32,
  focusedBit: -1,        // single bit index (hover)
  highlightedByte: -1,   // byte index (click)
  listeners: new Set(),

  setSubject(bits) {
    this.bits = new Uint8Array(bits);
    this.listeners.forEach(l => l.setSubject && l.setSubject(this.bits));
  },

  focusBit(index) {
    this.focusedBit = index;
    this.highlightedByte = -1;
    this.listeners.forEach(l => l.highlight && l.highlight(this));
  },

  focusByte(byteIndex) {
    this.highlightedByte = byteIndex;
    this.focusedBit = -1;
    this.listeners.forEach(l => l.highlight && l.highlight(this));
  },

  focusNone() {
    this.focusedBit = -1;
    this.highlightedByte = -1;
    this.listeners.forEach(l => l.highlight && l.highlight(this));
  },

  subscribe(lens) { this.listeners.add(lens); },
};

export function bits32FromBytes(bytes) {
  // bytes[0] is MSB. Return 32-bit int.
  let v = 0;
  for (let i = 0; i < 4; i++) v = (v << 8) | bytes[i];
  return v >>> 0;
}

export function bytesFromBits32(v) {
  v >>>= 0;
  return new Uint8Array([
    (v >>> 24) & 0xff,
    (v >>> 16) & 0xff,
    (v >>> 8) & 0xff,
    v & 0xff,
  ]);
}

export function bitArrayFromInt(v, w = 32) {
  v >>>= 0;
  const out = new Array(w);
  for (let i = 0; i < w; i++) out[i] = (v >>> (w - 1 - i)) & 1;
  return out;
}

export function bitIndexFromByteAndOffset(byteIndex, bitWithinByte) {
  // MSB-first: bit index 0 = most significant bit of byte 0
  return byteIndex * 8 + bitWithinByte;
}
