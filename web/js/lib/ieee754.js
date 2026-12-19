/* IEEE 754 single/double (mirrors oracle/ieee754.py, CS:APP §2.4.2).
   Uses DataView for correctly-rounded float32/float64 encode/decode. */

const f32View = new DataView(new ArrayBuffer(4));
const f64View = new DataView(new ArrayBuffer(8));

export function f32(x) {
  f32View.setFloat32(0, x, false); // big-endian
  return f32View.getFloat32(0, false);
}

export function f64(x) {
  f64View.setFloat64(0, x, false);
  return f64View.getFloat64(0, false);
}

export function encodeSingle(s) {
  f32View.setFloat32(0, Number(s), false);
  return f32View.getUint32(0, false) >>> 0;
}

export function encodeDouble(s) {
  f64View.setFloat64(0, Number(s), false);
  const hi = f64View.getUint32(0, false);
  const lo = f64View.getUint32(4, false);
  return ((hi >>> 0) * 0x100000000) + (lo >>> 0);
}

export function decodeSingle(bits) {
  bits >>>= 0;
  f32View.setUint32(0, bits, false);
  const sign = (bits >>> 31) & 1;
  const exp = (bits >>> 23) & 0xff;
  const frac = bits & 0x7fffff;
  let category, E, M, V;
  if (exp === 0 && frac === 0) { category = "zero"; E = -126; M = 0; V = f32View.getFloat32(0, false); }
  else if (exp === 0) { category = "denormalized"; E = -126; M = frac / 0x800000; V = f32View.getFloat32(0, false); }
  else if (exp === 0xff && frac === 0) { category = sign ? "-infinity" : "+infinity"; E = null; M = null; V = f32View.getFloat32(0, false); }
  else if (exp === 0xff) { category = "NaN"; E = null; M = null; V = NaN; }
  else { category = "normalized"; E = exp - 127; M = 1 + frac / 0x800000; V = f32View.getFloat32(0, false); }
  return { sign, exp_field: exp, frac_field: frac, E, M, V, category };
}

export function decodeDouble(bits) {
  // bits is a JS number (safe up to 2^53; a 64-bit pattern may exceed it, so we take hi/lo)
  // For the frontend we only need single precision; keep decodeDouble minimal.
  const hi = (bits / 0x100000000) | 0;
  const lo = bits >>> 0;
  f64View.setUint32(0, hi, false);
  f64View.setUint32(4, lo, false);
  const sign = (hi >>> 31) & 1;
  const exp = ((hi >>> 20) & 0x7ff);
  const fracHi = hi & 0xfffff;
  const frac = (fracHi * 0x100000000) + lo;
  let category, E, M, V;
  if (exp === 0 && frac === 0) { category = "zero"; E = -1022; M = 0; V = f64View.getFloat64(0, false); }
  else if (exp === 0) { category = "denormalized"; E = -1022; M = frac / 0x10000000000000; V = f64View.getFloat64(0, false); }
  else if (exp === 0x7ff && frac === 0) { category = sign ? "-infinity" : "+infinity"; E = null; M = null; V = f64View.getFloat64(0, false); }
  else if (exp === 0x7ff) { category = "NaN"; E = null; M = null; V = NaN; }
  else { category = "normalized"; E = exp - 1023; M = 1 + frac / 0x10000000000000; V = f64View.getFloat64(0, false); }
  return { sign, exp_field: exp, frac_field: frac, E, M, V, category };
}
