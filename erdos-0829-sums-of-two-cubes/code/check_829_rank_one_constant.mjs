// Certified bounds for the integral relaxation with divisibility by 2 and 3.
// Run: node check_829_rank_one_constant.mjs [smooth-number cutoff]
import assert from "node:assert/strict";

const cutoff = Number(process.argv[2] ?? 65536);
assert(Number.isInteger(cutoff) && cutoff >= 2 && cutoff <= 65536);
const scale = 10n ** 15n;
const ceil = (a, b) => (a + b - 1n) / b;

function floorSqrt(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const y = (x + n / x) / 2n;
    if (y >= x) return x;
    x = y;
  }
}

// Returned integers enclose scale times the indicated square root.
function sqrtRatio(a, b) {
  const n = scale * scale * a, z = floorSqrt(n / b);
  return [z, z * z * b === n ? z : z + 1n];
}

function smoothRows(limit) {
  const rows = [];
  for (let v = 1; v <= limit; v *= 3) {
    const row = [];
    for (let s = v; s <= limit; s *= 2) {
      let J = s * s;
      if (s % 2 === 0) J = J / 4 * 3;
      if (s % 3 === 0) J = J / 9 * 8;
      row.push({s, J});
    }
    rows.push(row);
  }
  return rows;
}

// In row v=3^j the selected s are an initial segment in the powers of 2.
// Successive row lengths must weakly decrease. For each exact reward count,
// keep the least cost. Suffix minima allow every predecessor height >= h.
function idealOptimizer(rows) {
  const num = rows.flat().length, length = num + 1, H = rows[0].length;
  let old = new Float64Array((H + 1) * length);
  let next = new Float64Array(old.length);
  return function optimum(active) {
    old.fill(Infinity);
    old[H * length] = 0;
    let prevH = H, maxReward = 0, pos = 0;
    for (const row of rows) {
      for (let h = prevH - 1; h >= 0; h--) {
        const start = h * length;
        for (let r = 0; r <= maxReward; r++) {
          old[start + r] = Math.min(old[start + r], old[start + length + r]);
        }
      }
      next.fill(Infinity);
      let gain = 0, cost = 0;
      for (let h = 0; h <= row.length; h++) {
        if (h) { gain += active[pos++]; cost += row[h - 1].J; }
        const start = h * length;
        for (let r = 0; r <= maxReward; r++) {
          next[start + gain + r] = old[start + r] + cost;
        }
      }
      [old, next] = [next, old];
      prevH = row.length;
      maxReward += gain;
    }
    for (let h = 1; h <= prevH; h++) {
      for (let r = 0; r <= maxReward; r++) {
        old[r] = Math.min(old[r], old[h * length + r]);
      }
    }
    return old.subarray(0, maxReward + 1);
  };
}

// Independent exhaustive check of the dynamic program on every reward pattern
// of the 2,3-smooth numbers <= 6: 1,2,4,3,6 in row order.
function checkOptimizer() {
  const rows = smoothRows(6), data = rows.flat(), optimize = idealOptimizer(rows);
  for (let pattern = 0; pattern < 2 ** data.length; pattern++) {
    const active = data.map((_, i) => (pattern >> i) & 1);
    const exact = Array(1 + active.reduce((a, b) => a + b, 0)).fill(Infinity);
    for (let set = 0; set < 2 ** data.length; set++) {
      const selected = data.filter((_, i) => set & (1 << i));
      if (selected.some(x => data.some(y => x.s % y.s === 0 && !selected.includes(y)))) continue;
      const reward = active.reduce((a, v, i) => a + (set & (1 << i) ? v : 0), 0);
      const cost = selected.reduce((a, x) => a + x.J, 0);
      exact[reward] = Math.min(exact[reward], cost);
    }
    assert.deepEqual(Array.from(optimize(active)), exact);
  }
}

function integral(rows) {
  const data = rows.flat(), optimize = idealOptimizer(rows);
  const largestTwo = rows[0].at(-1).s, largestThree = rows.at(-1)[0].s;
  const M = 3 * largestTwo * largestThree, bounds = new Set([0, M / 2]);
  const maxCost = data.reduce((a, x) => a + x.J, 0);
  assert(Number.isSafeInteger(4 * M * cutoff));
  assert(Number.isSafeInteger((data.length + 1) * (maxCost + 1)));
  for (const {s} of data) {
    const step = M / (3 * s);
    assert(Number.isInteger(step));
    for (let v = step; v < M / 2; v += 3 * step) {
      bounds.add(v);
      if (v + step < M / 2) bounds.add(v + step);
    }
  }
  const breaks = Array.from(bounds).sort((a, b) => a - b);
  const active = new Uint8Array(data.length), roots = new Map();
  let lower = 0n, upper = 0n;
  for (let i = 1; i < breaks.length; i++) {
    const middle = breaks[i] + breaks[i - 1];
    for (let j = 0; j < data.length; j++) {
      const residue = 3 * (data[j].s * middle % (2 * M));
      active[j] = Number(2 * M < residue && residue < 4 * M);
    }
    const costs = optimize(active), hull = [0];
    for (let j = 1; j < costs.length; j++) {
      assert(Number.isSafeInteger(costs[j]) && costs[j] > costs[j - 1]);
      while (hull.length >= 2) {
        const v = hull.at(-1), u = hull.at(-2);
        if ((v - u) * (costs[j] - costs[v]) > (j - v) * (costs[v] - costs[u])) break;
        hull.pop();
      }
      hull.push(j);
    }
    let lo = 0n, hi = 0n;
    for (let j = 1; j < hull.length; j++) {
      const v = hull[j], u = hull[j - 1], gain = v - u, cost = costs[v] - costs[u];
      const key = gain * (maxCost + 1) + cost;
      if (!roots.has(key)) roots.set(key, sqrtRatio(BigInt(gain), BigInt(cost)));
      const [a, b] = roots.get(key);
      lo += BigInt(gain) * a;
      hi += BigInt(gain) * b;
    }
    const width = BigInt(breaks[i] - breaks[i - 1]);
    lower += width * lo;
    upper += width * hi;
  }
  // Integral in x of (gain - cost*x^2)_+ is 2*gain*sqrt(gain/cost)/3.
  // The t partition covered [0,1/2], and reflection supplies the other half.
  const denom = 3n * BigInt(M);
  return {lo: 4n * lower / denom, hi: ceil(4n * upper, denom),
    intervals: breaks.length - 1, grid: M, radicals: roots.size};
}

function smoothIntegralTail(data) {
  // Sum 1/sqrt(J2(s)) over all smooth s equals (1+2/sqrt(3))*(1+3/sqrt(32)).
  const a = sqrtRatio(4n, 3n)[1], b = sqrtRatio(9n, 32n)[1];
  const total = ceil((scale + a) * (scale + b), scale);
  const partial = data.reduce((z, {J}) => z + sqrtRatio(1n, BigInt(J))[0], 0n);
  return ceil(2n * (total - partial), 9n);
}

function primePrefactor(limit) {
  const composite = new Uint8Array(limit + 1);
  let lo = scale, hi = scale;
  for (let p = 2; p <= limit; p++) {
    if (composite[p]) continue;
    for (let j = p * p; j <= limit; j += p) composite[j] = 1;
    if (p <= 3) continue;
    const q = BigInt(p), [a, b] = sqrtRatio(q * q, q * q - 1n);
    lo = lo * (q * scale + a - scale) / (q * scale);
    hi = ceil(hi * (q * scale + b - scale), q * scale);
  }
  // log of the tail is bounded by sum_{n>limit} n^-3 <= 1/(2*limit^2).
  const T = 2n * BigInt(limit) ** 2n;
  return [lo / 3n, ceil(hi * T, 3n * (T - 1n))];
}

function zetaBounds(limit) {
  let z2hi = 0n, z3lo = 0n;
  for (let j = 1n; j <= BigInt(limit); j++) {
    z2hi += ceil(scale, j * j);
    z3lo += scale / (j ** 3n);
  }
  z2hi += ceil(scale, BigInt(limit));
  z3lo += scale / (2n * BigInt(limit + 1) ** 2n);
  return {z2hi, z3lo};
}

// A missing divisor has no rewarding 3-smooth multiple below z, and has
// a rewarding non-3-smooth multiple below sqrt(zeta(2))*z. Integrate
// the resulting t-band on rational x intervals (see the accompanying note).
function repairPenalty(z2hi, z3lo, limit = 1000) {
  const Cn = 1283, Cd = 1000;
  assert(BigInt(Cn) ** 2n * scale > z2hi * BigInt(Cd) ** 2n);
  const smooth = smoothRows(limit).flat().map(x => x.s).sort((a, b) => a - b);
  const isSmooth = n => {
    while (n % 2 === 0) n /= 2;
    while (n % 3 === 0) n /= 3;
    return n === 1;
  };
  const endpoints = [[1, limit], [Cn, Cd * 5]];
  for (const s of smooth) {
    if (Cd * 5 < Cn * s && s < limit) endpoints.push([1, s]);
  }
  for (let k = 6; Cd * k < Cn * limit; k++) {
    if (!isSmooth(k)) endpoints.push([Cn, Cd * k]);
  }
  endpoints.sort((a, b) => a[0] * b[1] - b[0] * a[1]);
  // For 0 < x < 1/limit use the full t interval.
  let upper = ceil(scale, 3n * BigInt(limit) ** 3n);
  for (let i = 1; i < endpoints.length; i++) {
    const [an, ad] = endpoints[i - 1].map(BigInt);
    const [bn, bd] = endpoints[i].map(BigInt);
    const midN = an * bd + bn * ad, midD = 2n * ad * bd;
    const last = Number(midD / midN);
    const s = BigInt(smooth.findLast(n => n <= last));
    let t = Number(BigInt(Cn) * midD / (BigInt(Cd) * midN));
    while (isSmooth(t)) t--;
    const T = BigInt(t);
    if (T <= s) continue;
    const difference = (bn * ad) ** 3n - (an * bd) ** 3n;
    upper += ceil(scale * 2n * (T - s) * difference,
      9n * s * T * (ad * bd) ** 3n);
  }
  return ceil(upper * scale, z3lo);
}

function show(n) {
  return (n / scale).toString() + "." + (n % scale).toString().padStart(15, "0");
}

checkOptimizer();
const rows = smoothRows(cutoff), data = rows.flat(), I = integral(rows);
const tail = smoothIntegralTail(data), [fLo, fHi] = primePrefactor(10000);
const b3Lo = I.lo * fLo / scale, b3Hi = ceil((I.hi + tail) * fHi, scale);
const {z2hi, z3lo} = zetaBounds(10000);
const oldPenalty = ceil(z2hi * sqrtRatio(z2hi, scale)[1], 375n * z3lo);
const penalty = repairPenalty(z2hi, z3lo);
console.log("Smooth cutoff, size, half-intervals, grid, distinct radicals:",
  cutoff, data.length, I.intervals, I.grid, I.radicals);
console.log("Truncated double integral:", show(I.lo), show(I.hi));
console.log("Smooth integral tail at most:", show(tail));
console.log("Prime prefactor:", show(fLo), show(fHi));
console.log("Original and refined upper bounds for relaxation excess:", show(oldPenalty), show(penalty));
console.log("b_3 interval:", show(b3Lo), show(b3Hi));
console.log("b interval:", show(b3Lo - penalty), show(b3Hi));
