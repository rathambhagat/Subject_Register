/* Pure bit utilities (mirrors oracle/bits.py, CS:APP §2.2.2–2.2.3).
   Bit arrays are 0/1 ints, most-significant bit first. */

export function B2U(bits) {
  let v = 0;
  for (const b of bits) v = (v << 1) | b;
  return v >>> 0;
}

export function B2T(bits) {
  const w = bits.length;
  if (w === 0) return 0;
  let v = -bits[0] * (2 ** (w - 1));
  for (let i = 1; i < w; i++) v += bits[i] * (2 ** (w - 1 - i));
  return v;
}

export function U2B(u, w) {
  const mod = 2 ** w;
  if (u < 0 || u >= mod) throw new Error(`value ${u} out of range for ${w}-bit unsigned`);
  const out = new Array(w);
  for (let i = 0; i < w; i++) out[i] = (u >>> (w - 1 - i)) & 1;
  return out;
}

export function T2B(x, w) {
  return U2B(T2U(x, w), w);
}

export function T2U(x, w) {
  const mod = 2 ** w;
  return ((x % mod) + mod) % mod;
}

export function U2T(u, w) {
  const mod = 2 ** w;
  if (u < 0 || u >= mod) throw new Error(`value ${u} out of range for ${w}-bit unsigned`);
  const sign = 2 ** (w - 1);
  return u < sign ? u : u - mod;
}

export function hexFromBits32(v) {
  return "0x" + (v >>> 0).toString(16).padStart(8, "0").toUpperCase();
}

export function bits32FromHex(h) {
  return parseInt(h.replace(/^0x/i, ""), 16) >>> 0;
}

export function TMin(w) { return -(2 ** (w - 1)); }
export function TMax(w) { return (2 ** (w - 1)) - 1; }
export function UMax(w) { return (2 ** w) - 1; }
