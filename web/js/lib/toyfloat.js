/* Toy floating-point formats (mirrors oracle/toyfloat.py, CS:APP §2.4.3).
   6-bit: k=3, n=2, bias=3.  8-bit: k=4, n=3, bias=7. */

export const FORMATS = {
  "6-bit": { k: 3, n: 2, bias: 3 },
  "8-bit": { k: 4, n: 3, bias: 7 },
};

export function decode(bits, k, n, bias) {
  const total = 1 + k + n;
  if (bits < 0 || bits >= (1 << total)) throw new Error("toy float bits out of range");
  const sign = (bits >> (k + n)) & 1;
  const exp = (bits >> n) & ((1 << k) - 1);
  const frac = bits & ((1 << n) - 1);
  const expAllOnes = exp === (1 << k) - 1;
  let category, E, M, V;
  if (exp === 0) {
    E = 1 - bias;
    M = frac / (2 ** n);
    if (frac === 0) { category = "zero"; V = 0; }
    else { category = "denormalized"; V = (sign ? -1 : 1) * M * (2 ** E); }
  } else if (expAllOnes && frac === 0) {
    category = sign ? "-infinity" : "+infinity"; E = null; M = null; V = sign ? -Infinity : Infinity;
  } else if (expAllOnes) {
    category = "NaN"; E = null; M = null; V = NaN;
  } else {
    category = "normalized";
    E = exp - bias;
    M = 1 + frac / (2 ** n);
    V = (sign ? -1 : 1) * M * (2 ** E);
  }
  return { sign, exp_field: exp, frac_field: frac, E, M, V, category, bits: total };
}

export function representableValues(k, n, bias) {
  const total = 1 + k + n;
  const vals = new Set();
  for (let c = 0; c < (1 << total); c++) {
    const d = decode(c, k, n, bias);
    if (d.V === d.V && Math.abs(d.V) !== Infinity) vals.add(d.V);
  }
  return [...vals].sort((a, b) => a - b);
}
