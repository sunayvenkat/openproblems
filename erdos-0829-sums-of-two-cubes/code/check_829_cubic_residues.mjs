// Validate the residue equations against actual positive integer cube sums.
// Bounds below keep every modular product exactly representable as a Number.
import assert from "node:assert/strict";

const mod = (n, p) => ((n % p) + p) % p;
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
function factors(n) {
  const result = [];
  for (let p = 2; p * p <= n; p++) {
    if (n % p) continue;
    let e = 0;
    do { n /= p; e++; } while (n % p === 0);
    result.push([p, e]);
  }
  if (n > 1) result.push([n, 1]);
  return result;
}
function pow(a, e, p) {
  assert(Number.isSafeInteger((p - 1) ** 2));
  let v = 1;
  a = mod(a, p);
  while (e) {
    if (e % 2) v = v * a % p;
    a = a * a % p;
    e = Math.floor(e / 2);
  }
  return v;
}
const roots = new Map();
function root(p) {
  if (roots.has(p)) return roots.get(p);
  for (let a = 2; a < p; a++) {
    const r = pow(a, (p - 1) / 3, p);
    if (r === 1) continue;
    roots.set(p, Math.min(r, r * r % p));
    return roots.get(p);
  }
  throw new Error("missing cube root");
}
function chi(a, p) {
  const r = root(p), t = pow(a, (p - 1) / 3, p);
  assert(t === 1 || t === r || t === r * r % p);
  return t === 1 ? 0 : t === r ? 1 : -1;
}
const primary = new Map();
function primaryPrime(p) {
  if (primary.has(p)) return primary.get(p);
  const limit = Math.ceil(2 * Math.sqrt(p / 3));
  for (let b = -limit; b <= limit; b++) {
    if (b % 3) continue;
    const disc = 4 * p - 3 * b * b;
    const square = Math.round(Math.sqrt(disc));
    if (square * square !== disc) continue;
    for (const a of [(b + square) / 2, (b - square) / 2]) {
      if (mod(a, 3) !== 1 || mod(a + b * root(p), p) !== 0) continue;
      primary.set(p, [a, b]);
      return primary.get(p);
    }
  }
  throw new Error("missing oriented Eisenstein prime");
}
const conj = ([a, b]) => [a - b, -b];
const times = ([a, b], [c, d]) => [a * c - b * d, a * d + b * c - b * d];
function nullity(matrix) {
  const a = matrix.map(row => row.map(x => mod(x, 3)));
  let rank = 0;
  for (let j = 0; j < a.length; j++) {
    const i = a.findIndex((row, k) => k >= rank && row[j] !== 0);
    if (i < 0) continue;
    [a[rank], a[i]] = [a[i], a[rank]];
    const inverse = a[rank][j];
    a[rank] = a[rank].map(x => x * inverse % 3);
    for (let k = rank + 1; k < a.length; k++) {
      const t = a[k][j];
      a[k] = a[k].map((x, l) => mod(x - t * a[rank][l], 3));
    }
    rank++;
  }
  return a.length - rank;
}
function check(a, b) {
  const g = gcd(a, b), x = a / g, y = b / g, N = x ** 3 + y ** 3;
  const fac = factors(N), split = fac.filter(([p]) => p % 3 === 1);
  const d = fac.reduce((v, [p, e]) => v * p ** (e % 3), 1);
  const den = fac.reduce((v, [p, e]) => v * p ** Math.floor(e / 3), 1);
  assert.equal(d * den ** 3, N);
  const w = split.map(([p]) =>
    (x + y) % p === 0 ? 0 : (x + root(p) * y) % p === 0 ? 1 : -1);
  // Since x+y is a unit mod 3 in the first case and y is a unit in
  // the second, multiplication by either residue equals division by it.
  const phase = N % 3 ? mod(1 + y * (x + y), 3) : mod(-(x + y) / 3 * y, 3);
  const matrix = split.map(([p, e]) => split.map(([q, f]) =>
    p === q ? -chi(N / p ** e, p) : f * chi(p, q)));
  for (let i = 0; i < split.length; i++) {
    const [p] = split[i];
    const lhs = matrix[i].reduce((v, aij, j) => v + aij * w[j], 0);
    assert.equal(mod(lhs, 3), mod(phase * ((p - 1) / 3), 3));
    assert.equal(pow(root(p), mod(w[i], 3), p) * y % p, mod(-x, p));
  }
  let product = [1, 0];
  for (let i = 0; i < split.length; i++) {
    if (!w[i]) continue;
    const [p, e] = split[i], factor = primaryPrime(p);
    for (let j = 0; j < e; j++) product = times(product, w[i] === 1 ? factor : conj(factor));
  }
  const omegaPowers = [[1, 0], [0, 1], [-1, -1]];
  const sign = N % 3 ? 1 : -1;
  const unit = omegaPowers[(1 + 2 * phase) % 3].map(a => sign * a);
  const left = times([x, y], conj(product));
  const right = times(times(unit, conj([x, y])), product);
  assert(left.every((entry, i) => entry === right[i]));
  let forced = 0, free = 0;
  for (const [p, e] of split) {
    if (e % 3 !== 0) continue;
    if (chi(d, p)) forced++; else free++;
  }
  return { x, y, g, d, den, phase, w, matrix, nu: nullity(matrix), forced, free };
}

// Count the possible ratio exponents in every packet, directly from n.
function aggregateBound(n) {
  const fs = factors(n);
  const d = fs.reduce((v, [p, e]) => v * p ** (e % 3), 1);
  const split = fs.filter(([p]) => p % 3 === 1);
  const active = split.filter(([, e]) => e % 3 !== 0);
  let total = 0;
  for (let k = 0; k < 3; k++) for (let digits = 0; digits < 3 ** active.length; digits++) {
    const w = active.map((_, j) => Math.floor(digits / 3 ** j) % 3);
    const linear = p => active.reduce((v, [q, e], j) =>
      q === p ? v : v + (e % 3) * chi(p, q) * w[j], -k * ((p - 1) / 3));
    if (active.some(([q, e], j) =>
      mod(linear(q) - chi(d / q ** (e % 3), q) * w[j], 3) !== 0)) continue;
    let count = 1;
    for (const [p, e] of split) {
      const u = Math.floor(e / 3), j = active.findIndex(([q]) => p === q);
      if (j >= 0) {
        if (w[j]) count *= 1 + u;
        continue;
      }
      const c = chi(d, p), L = mod(linear(p), 3);
      if (c && L) count *= 1 + u;
      if (!c && !L) count *= 1 + 2 * u;
    }
    total += count;
  }
  const e3 = fs.find(([p]) => p === 3)?.[1] ?? 0;
  return total * (e3 >= 3 && e3 % 3 === 0 ? 2 : 1);
}

const counts = { ordered: 0, ramified: 0, forced: 0, free: 0 };
for (let a = 1; a <= 120; a++) for (let b = 1; b <= 120; b++) {
  const t = check(a, b);
  counts.ordered++;
  if ((t.x + t.y) % 3 === 0) counts.ramified++;
  counts.forced += t.forced;
  counts.free += t.free;
}
console.log("Grid 1..120", counts);
const taxicab = [[1, 12], [12, 1], [9, 10], [10, 9]].map(([a,b]) => check(a,b));
assert(taxicab.every(t => t.nu === 1));
console.log("1729 matrix", taxicab[0].matrix.map(row => row.map(x => mod(x, 3))));
console.log("1729 words and phases", taxicab.map(t => [t.w, t.phase]));

const [point, , , base] = taxicab;
const numerator = point.y * base.x, denominator = point.x * base.y;
const genusVector = [7, 13, 19].map(p => chi(numerator * pow(denominator, p - 2, p), p));
assert.deepEqual(genusVector, [1, -1, 0]);
const rootAtThree = 2440;
assert.equal(pow(rootAtThree, 3, 3 ** 9), 1729);
for (const [u, valuation] of [[point.x, 2], [base.x, 5]]) {
  assert.equal((rootAtThree - u) % (3 ** valuation), 0);
  assert.notEqual((rootAtThree - u) % (3 ** (valuation + 1)), 0);
}
console.log("1729 cubic genus vector", genusVector, "rational 3-adic valuations", [2, 5]);

// Hasse–Witt matrices for the seven sign quotients of the three-ratio curve.
const ratio19 = pow(13 * pow(14, 17, 19), 6, 19);
const branchValues = [1, ratio19, pow(ratio19, 2, 19)];
assert.deepEqual(branchValues, [1, 7, 11]);
for (const indices of [[0], [1], [2], [0, 1], [0, 2], [1, 2], [0, 1, 2]]) {
  let coefficients = [1]; // Coefficients in increasing powers of w³.
  for (const i of indices) {
    const slope = 4 * pow(branchValues[i], 17, 19) % 19;
    for (let e = 0; e < 9; e++) {
      coefficients = Array.from({length: coefficients.length + 1}, (_, j) =>
        mod(13 * (slope * (coefficients[j - 1] ?? 0) - (coefficients[j] ?? 0)), 19));
    }
  }
  const diagonal = [[12], [13, 10], [16, 8, 8, 4]][indices.length - 1];
  for (let i = 0; i < diagonal.length; i++) for (let j = 0; j < diagonal.length; j++) {
    const degree = 19 * (i + 1) - (j + 1);
    const entry = degree % 3 === 0 ? coefficients[degree / 3] ?? 0 : 0;
    assert.equal(entry, i === j ? diagonal[i] : 0);
  }
  console.log("Three-ratio sign quotient", indices, "Hasse–Witt diagonal at 19", diagonal);
}

for (const n of [175959000, 119824488]) {
  const triples = [];
  for (let x = 1; 2 * x ** 3 <= n; x++) {
    const y = Math.round(Math.cbrt(n - x ** 3));
    if (x ** 3 + y ** 3 !== n) continue;
    const c = check(x, y);
    check(y, x);
    triples.push([x, y, c.g, c.den, c.nu]);
  }
  assert.equal(new Set(triples.map(t => t[2])).size, 3);
  const bound = aggregateBound(n);
  assert(2 * triples.length <= bound);
  console.log("Full unordered fiber", n, "[x,y,gcd,reduced denominator,nullity]", triples,
    "whole-fiber ordered bound", bound);
}

// Compare the lifted rows against the cyclic ratios of the actual factors
// for every ternary assignment, including those rejected by the rows.
function checkLiftedRows(primes, exterior, expectedMatrix, expectedRhs) {
  const matrix = [], rhs = [];
  const words = Array.from({length: 3 ** primes.length}, (_, n) =>
    primes.map((_, j) => Math.floor(n / 3 ** j) % 3));
  for (const [i, {p, r}] of primes.entries()) {
    assert.deepEqual(factors(p), [[p, 1]]);
    const evaluate = ([a, b]) => mod(a + b * r, p);
    const lifted = x => {
      const value = pow(x, (p - 1) / 9, p);
      const digit = [1, r, r * r % p].indexOf(value);
      assert(digit >= 0, "the factor must be a nonzero cube at this pivot");
      return digit;
    };
    const initial = exterior.map(evaluate);
    const bases = primes.map(({pi, exponent}) => [
      pow(evaluate(pi), exponent, p), pow(evaluate(conj(pi)), exponent, p)
    ]);
    assert.equal(bases[i][0], 0);
    const offsets = initial.map((_, j) =>
      lifted(initial[(j + 1) % 3] * pow(initial[(j + 2) % 3], p - 2, p) % p));
    assert.equal(mod(offsets.reduce((a, b) => a + b), 3), 0);
    const row = Array(primes.length).fill(0);
    row[i] = offsets[1] - offsets[0] + lifted(bases[i][1]);
    for (const [j, [positive, negative]] of bases.entries()) {
      if (i === j) continue;
      const x = lifted(positive), y = lifted(negative);
      row[j] = x - y;
      row[i] -= x + y;
    }
    matrix.push(row.map(x => mod(x, 3)));
    rhs.push(mod(-offsets[0], 3));
    for (const w of words) {
      const values = initial.slice();
      for (const [j, [positive, negative]] of bases.entries()) {
        const first = w[j], second = (3 - first) % 3;
        values[first] = values[first] * positive % p;
        values[second] = values[second] * negative % p;
      }
      const digit = w[i];
      const numerator = values[(digit + 1) % 3], denominator = values[(digit + 2) % 3];
      assert(numerator && denominator);
      const actual = pow(numerator, (p - 1) / 9, p) === pow(denominator, (p - 1) / 9, p);
      assert.equal(actual, mod(row.reduce((s, entry, j) => s + entry * w[j], offsets[0]), 3) === 0);
    }
  }
  assert.deepEqual(matrix, expectedMatrix);
  assert.deepEqual(rhs, expectedRhs);
  return words.filter(w => matrix.every((row, i) =>
    mod(row.reduce((s, entry, j) => s + entry * w[j], 0) - rhs[i], 3) === 0));
}

const squareFreePivots = [
  {p: 46441, r: 215, pi: [1, 216], exponent: 1},
  {p: 129169, r: 622, pi: [415, 207], exponent: 1},
  {p: 134353, r: 128953, pi: [199, 423], exponent: 1},
];
for (const {p, r, pi} of squareFreePivots) {
  assert.equal(pi[0] ** 2 - pi[0] * pi[1] + pi[1] ** 2, p);
  for (const source of squareFreePivots) for (const [a, b] of [source.pi, conj(source.pi)]) {
    const value = mod(a + b * r, p);
    if (value) assert.equal(pow(value, (p - 1) / 6, p), 1);
  }
}
const squareFreeWords = checkLiftedRows(squareFreePivots, [[1, 0], [1, 0], [1, 0]],
  [[2, 2, 1], [1, 1, 0], [0, 0, 1]], [0, 0, 0]);
assert.deepEqual(squareFreeWords, [[0, 0, 0], [2, 1, 0], [1, 2, 0]]);
const liftedN = squareFreePivots.reduce((n, {p}) => n * BigInt(p), 1n);
const intervalDivisors = [];
for (let mask = 0; mask < 8; ++mask) {
  const s = squareFreePivots.reduce((v, {p}, j) => mask & (1 << j) ? v * BigInt(p) : v, 1n);
  if (s ** 3n > liftedN && s ** 3n < 4n * liftedN) intervalDivisors.push(s);
}
assert.deepEqual(intervalDivisors, [129169n, 134353n]);
assert.equal(44920n ** 3n + 89433n ** 3n, liftedN);
assert.equal(44920 + 89433, squareFreePivots[2].p);

const multiplierPivots = [
  {p: 19, r: 7, pi: [-2, 3], exponent: 3},
  {p: 37, r: 10, pi: [7, 3], exponent: 3},
];
const representedA = 167393894;
const multiplierD = 13500593523710055n;
assert.equal(BigInt(representedA) ** 3n + 1n, multiplierD * 703n ** 3n);
assert.equal(multiplierD, 3n ** 2n * 5n * 7n * 127n * 397n * 1627n * 522469n);
for (const {p} of multiplierPivots) assert.equal(chi(Number(multiplierD % BigInt(p)), p), 0);
const gen37 = multiplierPivots[1].pi;
const strippedV = times([-1, representedA - 1], times(gen37, times(gen37, gen37)))
  .map(x => x / 37 ** 3);
assert.deepEqual(strippedV, [-832789, -234635]);
const multiplierWords = checkLiftedRows(multiplierPivots,
  [[(representedA + 1) / 19 ** 3, 0], strippedV, conj(strippedV)], [[1, 1], [0, 2]], [2, 1]);
assert.deepEqual(multiplierWords, [[0, 2]]);
console.log("Lifted ninth-power rows checked on all 27 square-free words and all 9 multiplier words.");
