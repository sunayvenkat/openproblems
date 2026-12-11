import assert from 'node:assert/strict';

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) {
    const t = a % b;
    a = b;
    b = t;
  }
  return a;
}

function isSquarefreeCubeFree(n) {
  // Check cubefree
  let d = n;
  for (let p = 2n; p * p * p <= d; p++) {
    let e = 0;
    while (d % p === 0n) { d /= p; e++; }
    if (e >= 3) return false;
  }
  return true;
}

function cubefreePart(n) {
  let rem = n, d = 1n, q = 1n;
  for (let p = 2n; p * p * p <= rem; p++) {
    let e = 0;
    while (rem % p === 0n) { rem /= p; e++; }
    if (e > 0) {
      const ed = e % 3;
      const eq = Math.floor(e / 3);
      for (let i = 0; i < ed; i++) d *= p;
      for (let i = 0; i < eq; i++) q *= p;
    }
  }
  d *= rem;
  return [d, q];
}

// =========================================================================
// Test 1: Theorem 1 — Exact binary 0.500 s barrier closure for all s >= 1001
// =========================================================================
function b2Exact(j, s) {
  return ((j + 1) * (j + s - 2)) / ((2 * j + s) * (2 * j + s - 2));
}
function b2Id(j, s) {
  return 0.25 - ((s - 2) * (s - 4)) / (4 * (2 * j + s) * (2 * j + s - 2));
}

// 1a. Verify exact algebraic identity & lower bound on b_j(s)^2
let idChecks = 0;
for (const s of [5, 10, 50, 187, 500, 1001, 2500]) {
  for (let j = 0; j <= 200; j++) {
    const e1 = b2Exact(j, s);
    const e2 = b2Id(j, s);
    assert(Math.abs(e1 - e2) < 1e-14, `Identity mismatch at s=${s}, j=${j}`);
    const lb = 0.25 * (1 - 1 / ((1 + (2 * j) / s) ** 2));
    assert(e2 >= lb - 1e-15, `Lower bound failed at s=${s}, j=${j}`);
    idChecks++;
  }
}

// 1b. Verify L_min(s) > s for s >= 1001 from first 500 primes
const primes = [];
for (let n = 2; primes.length < 600; n++) {
  let ok = true;
  for (const p of primes) {
    if (p * p > n) break;
    if (n % p === 0) { ok = false; break; }
  }
  if (ok) primes.push(n);
}
assert(primes[499] === 3571, '500th prime should be 3571');
let sumLog500 = 0;
for (let i = 0; i < 500; i++) sumLog500 += Math.log(primes[i]);
const Lmin1001 = sumLog500 / 3 - Math.log(3) / 4;
assert(Lmin1001 > 1070 && Lmin1001 > 1001, `Lmin(1001)=${Lmin1001}`);
assert(Math.log(3571) / 3 > 2.72, 'Step growth per +2 in s exceeds 2');

// 1c. Verify discrete sine envelope bound across 1001 <= s <= 5000 and analytic regime s >= 5001
function log2Binom(n, k) {
  let res = 0;
  for (let i = 1; i <= k; i++) res += Math.log2((n - k + i) / i);
  return res;
}
function log2Dim(j, s) {
  return Math.log2((2 * j + s - 2) / (j + s - 2)) + log2Binom(j + s - 2, j);
}

const alphaStar = (2 * Math.sqrt(3) - 3) / 12;
const D_const = Math.log(27 / 16) / 12;

let maxRate1001_5000 = 0;
let minDeltaScaled = Infinity;
for (let s = 1001; s <= 5000; s++) {
  const sig = 0.5 + D_const / s;
  const xStar = 2 * sig * sig - 1;
  const L0 = Math.ceil(Math.cbrt(s));
  const M1 = Math.ceil(alphaStar * s + 0.2 * Math.cbrt(s));
  const M0 = M1 + L0 - 1;
  const j0 = 2 * M1 - 2;
  const x0 = (2 * j0) / s;
  const fourB2 = 1 - 1 / ((1 + x0) * (1 + x0));
  const cosT = Math.cos(Math.PI / (L0 + 1));
  const lamAnalytic = (1 + cosT) * fourB2 - 1;
  const delta = lamAnalytic - xStar;
  assert(delta > 0, `delta <= 0 at s=${s}`);
  minDeltaScaled = Math.min(minDeltaScaled, delta * (s ** (2 / 3)));
  const log2Bound = Math.log2((1 - xStar) / delta) + Math.log2(L0) + log2Dim(2 * M0, s);
  const rate = log2Bound / s;
  if (rate > maxRate1001_5000) maxRate1001_5000 = rate;
  assert(rate < 0.500, `rate >= 0.5 at s=${s}: ${rate}`);
}
assert(maxRate1001_5000 < 0.4998, `Expected max rate < 0.4998, got ${maxRate1001_5000}`);
assert(minDeltaScaled > 0.084, `Expected minDeltaScaled > 0.084, got ${minDeltaScaled}`);

// Verify analytic tail inequalities for s >= 5001 through s = 1e8
for (const s of [5001, 10000, 100000, 1000000, 100000000]) {
  const sig = 0.5 + D_const / s;
  const xStar = 2 * sig * sig - 1;
  const L0 = Math.ceil(Math.cbrt(s));
  const M1 = Math.ceil(alphaStar * s + 0.2 * Math.cbrt(s));
  const j0 = 2 * M1 - 2;
  const x0 = (2 * j0) / s;
  const fourB2 = 1 - 1 / ((1 + x0) * (1 + x0));
  const cosBound = 1 - (Math.PI * Math.PI) / (2 * (L0 + 1) * (L0 + 1));
  const delta = (1 + cosBound) * fourB2 - 1 - xStar;
  assert(delta > 0.2 * (s ** (-2 / 3)), `Analytic delta < 0.2 s^(-2/3) at s=${s}`);
  const asymptoticUpper = 0.40141355 + 9.70 * (s ** (-2 / 3)) + (Math.log2(s) + 4) / s;
  assert(asymptoticUpper < 0.438, `Upper rate too high at s=${s}: ${asymptoticUpper}`);
}
console.log(`Test 1 passed: ${idChecks} b_j^2 identity checks; max rate [1001..5000] = ${maxRate1001_5000.toFixed(6)} < 0.500; min delta*s^(2/3) = ${minDeltaScaled.toFixed(5)}.`);

// =========================================================================
// Test 2: Theorem 2 — r_d-free Determinant–Aaltonen bound & (G_+, G_-) checks
// =========================================================================
function Htri(a, b, c) {
  return -(a > 0 ? a * Math.log(a) : 0) - (b > 0 ? b * Math.log(b) : 0) - (c > 0 ? c * Math.log(c) : 0);
}
function B_of(beta, tau, gamma) {
  return -(beta * Math.log(beta) + (1 - beta) * Math.log(1 - beta)) + beta * Math.log(2) - Htri(tau, gamma, 1 - tau - gamma);
}
function lam_of(beta, tau, gamma) {
  return ((beta - 2 * tau) ** 2) / (2 * beta) + (Math.sqrt(2) * (beta - tau - gamma) * (1 - beta - gamma)) / Math.sqrt(beta * (1 - beta));
}

const lamCert = lam_of(129 / 1000, 1 / 500, 13 / 2000);
const bCert = B_of(129 / 1000, 1 / 500, 13 / 2000);
assert(lamCert > 0.50006, `Expected lamCert > 0.50006, got ${lamCert}`);
assert(bCert < 0.420271, `Expected bCert < 0.420271, got ${bCert}`);

// Check (G_+, G_-) determinant separation on primitive cube-sum pairs a <= b <= 180
const pairsByN = new Map();
for (let a = 1; a <= 180; a++) {
  for (let b = a; b <= 180; b++) {
    if (gcd(BigInt(a), BigInt(b)) !== 1n) continue;
    const N = BigInt(a) ** 3n + BigInt(b) ** 3n;
    const key = N.toString();
    if (!pairsByN.has(key)) pairsByN.set(key, []);
    pairsByN.get(key).push([BigInt(a), BigInt(b)]);
  }
}

let detPairChecks = 0;
for (const [key, list] of pairsByN.entries()) {
  if (list.length < 2) continue;
  const N = BigInt(key);
  const N23 = Number(N) ** (2 / 3);
  for (let i = 0; i < list.length; i++) {
    for (let j = i + 1; j < list.length; j++) {
      const [a1, b1] = list[i];
      const [a2, b2] = list[j];
      const detPlus = a1 * b2 - b1 * a2;
      const detMinus = a1 * a2 - b1 * b2;
      const gPlus = gcd(N, detPlus);
      const gMinus = gcd(N, detMinus);
      assert(gPlus < N23 && gMinus < N23, `Determinant gcd exceeded N^(2/3) at N=${N}`);
      detPairChecks++;
    }
  }
}
console.log(`Test 2 passed: Certified lam_q=${lamCert.toFixed(7)} > 0.5 with B=${bCert.toFixed(7)} < 0.42028; ${detPairChecks} multi-pair (G_+, G_-) determinant checks.`);

// =========================================================================
// Test 3: Theorem 3 — Three-way coprime rational-double splitting & threshold check
// =========================================================================
function modPow(base, exp, mod) {
  let res = 1n, b = ((base % mod) + mod) % mod, e = exp;
  while (e > 0n) {
    if (e & 1n) res = (res * b) % mod;
    b = (b * b) % mod;
    e >>= 1n;
  }
  return res;
}

let doubleThreeWayChecks = 0;
for (let u = 2n; u <= 110n; u++) {
  for (let v = 1n; v < u; v++) {
    if (gcd(u, v) !== 1n) continue;
    if (2n * v ** 3n >= u ** 3n) continue; // need u > 2^(1/3) v for positive [2]R
    const [d, w] = cubefreePart(u ** 3n - v ** 3n);
    if (d <= 2n || d === 4n) continue;
    const g1 = v * (2n * u ** 3n - v ** 3n);
    const g2 = u * (u ** 3n - 2n * v ** 3n);
    const g = gcd(g1, g2);
    assert(g === 1n || g === 3n);
    const Bdbl = u * u - u * v + v * v;
    const q = (w * (u + v) * Bdbl) / g;

    // Coordinates of P = [2][u:-v:w] up to sign/swap
    const aRaw = g1 / g;
    const bRaw = g2 / g;
    assert(aRaw > 0n && bRaw > 0n && gcd(aRaw, bRaw) === 1n);
    assert(aRaw ** 3n + bRaw ** 3n === d * q ** 3n);

    // Split q = A * B via s = a + b
    const sSum = aRaw + bRaw;
    let A = 1n, B = 1n;
    // Factor q via trial division
    let rem = q;
    for (let p = 2n; p * p <= rem; p++) {
      if (rem % p === 0n) {
        let pe = 1n;
        while (rem % p === 0n) { rem /= p; pe *= p; }
        if (p === 3n || sSum % p === 0n) A *= pe;
        else B *= pe;
      }
    }
    if (rem > 1n) {
      if (rem === 3n || sSum % rem === 0n) A *= rem;
      else B *= rem;
    }
    assert(A * B === q);

    // Check three-way coprimality: gcd(w, u+v) | 2, gcd(Bdbl, w*(u+v)) | 3
    assert(2n % gcd(w, u + v) === 0n, `gcd(w, u+v) failed at (${u},${v})`);
    assert(3n % gcd(Bdbl, w * (u + v)) === 0n, `gcd(Bdbl, w(u+v)) failed at (${u},${v})`);

    // Check u - v = uhat' * c^3 with c | gcd(w, A) (strip powers of 2,3 and d)
    const uMinusV = u - v;
    // Extract cube part coprime to 6d of uMinusV
    let remUV = uMinusV;
    let cCubeFreeRem = 1n, c = 1n;
    for (let p = 2n; p * p <= remUV; p++) {
      if (remUV % p === 0n) {
        let e = 0;
        while (remUV % p === 0n) { remUV /= p; e++; }
        if (p >= 5n && (6n * d) % p !== 0n) {
          assert(e % 3 === 0, `Non-cubic prime ${p}^${e} in u-v outside 6d`);
          for (let k = 0; k < e / 3; k++) c *= p;
        }
      }
    }
    if (remUV >= 5n && (6n * d) % remUV !== 0n) {
      assert.fail(`Prime ${remUV} in u-v outside 6d has exponent 1`);
    }
    assert(w % c === 0n && A % c === 0n, `c=${c} did not divide both w=${w} and A=${A}`);
    doubleThreeWayChecks++;
  }
}
assert(doubleThreeWayChecks > 2900);
console.log(`Test 3 passed: ${doubleThreeWayChecks} positive rational double 3-way coprime & u-v=uhat'*c^3 checks verified.`);
console.log('ALL BINARY CLOSURE, DETERMINANT-AALTONEN & DOUBLE-SPLITTING CHECKS PASSED.');
