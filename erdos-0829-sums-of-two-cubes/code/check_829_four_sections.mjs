// Run with Node. Polynomial coefficients are exact integers in ascending order.
import assert from 'node:assert/strict';

const poly = (...coeffs) => coeffs.map(BigInt);
const scale = (a, k) => a.map(c => c * BigInt(k));
function subtract(a, b) {
  return Array.from({length: Math.max(a.length, b.length)}, (_, i) =>
    (a[i] ?? 0n) - (b[i] ?? 0n));
}
function multiply(...polynomials) {
  return polynomials.reduce((a, b) => {
    const result = Array(a.length + b.length - 1).fill(0n);
    for (let i = 0; i < a.length; i++) {
      for (let j = 0; j < b.length; j++) result[i + j] += a[i] * b[j];
    }
    return result;
  }, [1n]);
}
const derivative = a => a.slice(1).map((c, i) => c * BigInt(i + 1));
const evaluate = (a, v) => a.reduceRight((sum, c) => sum * BigInt(v) + c, 0n);
const equalPolynomials = (a, b) => assert(subtract(a, b).every(c => c === 0n));

const one = poly(1);
const v = poly(0, 1);
const r = poly(0, 0, 1);
const w = poly(1, 0, 1);
const N = scale(multiply(r, w, w, poly(1, 0, 3, 0, 1)), 8);
const D = poly(1, 0, 8, 0, 24, 0, 30, 0, 24, 0, 8, 0, 1);
const h = [scale(multiply(N, subtract(N, D)), 2), multiply(w, r, D, D)];
const s = [[poly(2), one], [poly(2), r], [scale(N, 2), multiply(w, D)],
  [scale(subtract(D, N), 2), multiply(w, D)]];
const A = poly(-1, 0, 0, 0, 4, 0, 1);
const B = poly(3, 0, 8, 0, 4, 0, 1);
const C = poly(-1, 0, -4, 0, 0, 0, 1);
const G = poly(1, 0, 4, 0, 8, 0, 3);
const roots = [[scale(multiply(A, B), -2), D],
  [scale(multiply(C, G), -2), multiply(r, D)],
  [scale(multiply(C, A), 2), multiply(v, D)],
  [scale(multiply(B, G), 2), multiply(w, D)]];
for (let i = 0; i < 4; i++) {
  const [a, b] = s[i], [c, e] = roots[i];
  // s (sqrt(q))^2 = s^3 - 4h.
  equalPolynomials(multiply(a, b, b, c, c, h[1]),
    multiply(e, e, subtract(multiply(a, a, a, h[1]),
      scale(multiply(b, b, b, h[0]), 4))));
}

const factors = [poly(1, -1, 1), w, poly(1, 1, 1),
  poly(-1, 0, -2, 1), poly(-1, 2, 0, 1), poly(1, 2, 0, 1), poly(1, 0, 2, 1),
  poly(1, -1, 4, -1, 1), poly(1, 0, 3, 0, 1), poly(1, 1, 4, 1, 1)];
const F = scale(multiply(...factors), -16);
equalPolynomials(multiply(F, h[1]), multiply(h[0], D, D, D));
assert.equal(F.length - 1, 30);
assert.equal(evaluate(F, 0), -16n);
const twist = 14641937310n;
assert.equal(evaluate(F, 2), 8n * twist);
assert.equal(twist, [2, 3, 5, 7, 11, 13, 17, 23, 29, 43].map(BigInt).reduce((x, y) => x*y));

const mod = (x, p) => ((x % p) + p) % p;
const residue = (x, p) => mod(Number(x % BigInt(p)), p);
function inverse(x, p) {
  x = mod(x, p);
  assert(x, 'division by zero');
  let result = 1;
  for (let e = p - 2; e > 0; e = Math.floor(e / 2)) {
    if (e % 2) result = result * x % p;
    x = x * x % p;
  }
  return result;
}
function determinant(input, p) {
  const m = input.map(row => row.slice());
  let det = 1;
  for (let j = 0; j < m.length; j++) {
    let i = j;
    while (i < m.length && !m[i][j]) i++;
    if (i === m.length) return 0;
    if (i !== j) {
      [m[j], m[i]] = [m[i], m[j]];
      det = -det;
    }
    det = mod(det * m[j][j], p);
    const inv = inverse(m[j][j], p);
    for (let k = j + 1; k < m.length; k++) {
      const factor = m[k][j] * inv % p;
      for (let l = j; l < m.length; l++) m[k][l] = mod(m[k][l] - factor * m[j][l], p);
    }
  }
  return det;
}
function valueAndDerivative([a, b], v0, p) {
  const ev = f => residue(evaluate(f, v0), p);
  const binv = inverse(ev(b), p);
  const val = ev(a) * binv % p;
  return [val, mod((ev(derivative(a)) - val * ev(derivative(b))) * binv, p)];
}
const differentialRows = [2, 3, 4, 5].map(v0 => {
  const [hv, hp] = valueAndDerivative(h, v0, 101);
  return s.map((si, i) => {
    const [sv, sp] = valueAndDerivative(si, v0, 101);
    const [qv] = valueAndDerivative(roots[i], v0, 101);
    return mod((3 * hv * sp * inverse(sv, 101) - hp) * inverse(qv, 101), 101);
  });
});
assert.deepEqual(differentialRows, [[73,28,74,1], [94,43,78,44], [94,28,74,74], [33,19,1,33]]);
assert.equal(determinant(differentialRows, 101), 50);

function trim(a) {
  while (a.length && !a.at(-1)) a.pop();
  return a;
}
function coprimeModPrime(a, b, p) {
  [a, b] = [a, b].map(f => trim(f.map(x => residue(x, p))));
  while (b.length) {
    const inv = inverse(b.at(-1), p);
    while (a.length >= b.length) {
      const offset = a.length - b.length, c = a.at(-1) * inv % p;
      for (let i = 0; i < b.length; i++) a[offset+i] = mod(a[offset+i] - c*b[i], p);
      trim(a);
    }
    [a, b] = [b, a];
  }
  return a.length === 1;
}
assert(coprimeModPrime(F, derivative(F), 13));
assert.equal(residue(evaluate(F, 2), 13), 0);
const squared = multiply(F, F);
const fourth = multiply(squared, squared);
const eighth = multiply(fourth, fourth);
const curveCubic = poly(16, 0, 0, 1);
const hasse = residue(multiply(...Array(6).fill(curveCubic))[12], 13);
assert.equal(hasse, 5);
const minorRows = [...Array(13).keys(), 14, 18];
const minorColumns = [...Array(13).keys(), 14, 16];
const minor = minorRows.map(j => minorColumns.map(i =>
  mod(residue(eighth[13 * (j + 1) - 1 - i] ?? 0n, 13) - (i === j ? hasse : 0), 13)));
assert.equal(determinant(minor, 13), 6);

// These coordinates have common scaling x=X/4 and y=Y/8 on y^2=x^3+16d^2.
const points = [[-11279840n, -467007935680n], [-45119360n, -357322771520n],
  [-50489439n, 301371461391n], [481840800n, -10587198793920n]];
for (const [x, y] of points) assert.equal(y*y, x*x*x + 1024n*twist*twist);
function add(a, b, p) {
  if (!a) return b;
  if (!b) return a;
  const [x, y] = a, [u, z] = b;
  if (x === u && mod(y + z, p) === 0) return null;
  const slope = x === u ? 3*x*x*inverse(2*y, p) : (z-y)*inverse(u-x, p);
  const l = mod(slope, p), xx = mod(l*l - x - u, p);
  return [xx, mod(l*(x-xx)-y, p)];
}
function multiple(a, k, p) {
  let result = null;
  for (; k; k = Math.floor(k/2)) {
    if (k % 2) result = add(result, a, p);
    a = add(a, a, p);
  }
  return result;
}
const logs = [59, 89, 149, 179].map(p => {
  const reduced = points.map(([x, y]) =>
    [residue(x, p)*inverse(4, p)%p, residue(y, p)*inverse(8, p)%p]);
  const images = reduced.map(pt => multiple(pt, (p+1)/5, p));
  assert(images[0]);
  assert.equal(multiple(images[0], 5, p), null);
  const cyclic = Array.from({length: 5}, (_, i) => JSON.stringify(multiple(images[0], i, p)));
  return images.map(pt => cyclic.indexOf(JSON.stringify(pt)));
});
assert.deepEqual(logs, [[1,2,1,1], [1,1,1,0], [1,2,0,4], [1,3,0,1]]);
assert.equal(determinant(logs, 5), 1);

// Bound the geometric rank, including every product of the ten branch factors.
// A finite-order eigenvalue on n Eisenstein dimensions has order m satisfying
// [Q(omega,zeta_m):Q(omega)] <= n. The inequality phi(m) >= sqrt(m/2)
// bounds the enumeration by 8n^2.
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
const totients = Array.from({length: 8*19**2 + 1}, (_, i) => i);
for (let p = 2; p < totients.length; p++) {
  if (totients[p] !== p) continue;
  for (let m = p; m < totients.length; m += p) totients[m] -= totients[m]/p;
}
const orders = Array.from({length: 20}, (_, n) => {
  let order = 1;
  for (let m = 1; m <= 8*n*n; m++) {
    if (totients[m] <= n*(m%3 === 0 ? 2 : 1)) order = order/gcd(order, m)*m;
  }
  return order;
});
assert.equal(orders[19], 1396755360);

function power(base, exponent, identity, product) {
  let out = identity;
  while (exponent) {
    if (exponent % 2) out = product(out, base);
    exponent = Math.floor(exponent/2);
    if (exponent) base = product(base, base);
  }
  return out;
}
function polynomialProduct(a, b, p) {
  const c = Array(a.length + b.length - 1).fill(0);
  for (let i = 0; i < a.length; i++) {
    if (a[i]) for (let j = 0; j < b.length; j++) c[i+j] += a[i]*b[j];
  }
  return c.map(x => x % p);
}
function matrixProduct(a, b, p) {
  return a.map(row => {
    const result = Array(a.length).fill(0);
    for (let i = 0; i < a.length; i++) {
      if (row[i]) for (let j = 0; j < b.length; j++) result[j] += row[i]*b[i][j];
    }
    return result.map(x => x % p);
  });
}
const witnessPrimes = [13,19,31,37,43,61,67,73,79,97,103,109,127,139,151];
const traces = new Map();
for (const p of [...witnessPrimes, 193]) {
  assert(coprimeModPrime(F, derivative(F), p));
  const squareCounts = Array(p).fill(0);
  for (let y = 0; y < p; y++) squareCounts[y*y%p]++;
  let count = 1;
  for (let x = 0; x < p; x++) count += squareCounts[(x**3+16)%p];
  traces.set(p, mod(p + 1 - count, p));
}
function geometricTest(g, complement, p) {
  const degree = g.length - 1;
  const n = 19 - Math.floor(degree/2);
  const product = (a, b) => polynomialProduct(a, b, p);
  const fg = complement.map(x => residue(x, p));
  const base = product(power(fg, 4, [1], product), g.map(x => residue(x, p)));
  const coefficients = power(base, (p-1)/6, [1], product);
  const invTrace = inverse(traces.get(p), p);
  const matrix = Array.from({length: n}, (_, j) => Array.from({length: n}, (_, i) =>
    ((coefficients[p*(j+1)-1-i] ?? 0)*invTrace)%p));
  const identity = matrix.map((row, j) => row.map((_, i) => Number(i === j)));
  const powered = power(matrix, orders[n], identity, (a,b) => matrixProduct(a,b,p));
  return powered.map((row, j) => row.map((x, i) => mod(x-identity[j][i], p)));
}
assert.equal(traces.get(193), 23);
const originalTest = geometricTest(one, F, 193);
const indices = [...Array(13).keys(), 14, 16];
assert.equal(determinant(indices.map(i => indices.map(j => originalTest[i][j])), 193), 19);
const witnesses = Array(witnessPrimes.length).fill(0);
for (let mask = 1; mask < 2**factors.length; mask++) {
  const included = [], excluded = [];
  for (let j = 0; j < factors.length; j++) {
    if (mask & (1 << j)) included.push(factors[j]);
    else excluded.push(factors[j]);
  }
  const g = multiply(...included), complement = scale(multiply(...excluded), -16);
  const witness = witnessPrimes.findIndex(p => determinant(geometricTest(g, complement, p), p));
  assert(witness >= 0, 'missing geometric witness for subset ' + mask);
  witnesses[witness]++;
}
assert.deepEqual(witnesses, [196,147,152,137,64,88,81,40,40,18,43,0,4,12,1]);
console.log('Verified four polynomial identities, the degree-30 factorization,');
console.log('the mod-101 independence determinant 50, the mod-13 upper-bound minor 6,');
console.log('and four independent points at d = 14641937310 (mod-5 determinant 1).');
console.log('Verified the geometric-rank minor 19 at 193 and all 1023 quadratic character bounds.');
