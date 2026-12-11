import assert from 'node:assert/strict';

const H2 = (x) => (x <= 0 || x >= 1) ? 0 : (-x * Math.log(x) - (1 - x) * Math.log(1 - x));
const H3 = (a, b, c) => (a <= 0 ? 0 : -a * Math.log(a)) + (b <= 0 ? 0 : -b * Math.log(b)) + (c <= 0 ? 0 : -c * Math.log(c));
const Fsph = (a) => (a <= 0 ? 0 : (1 + a) * Math.log(1 + a) - a * Math.log(a));
const LamS = (a, b = 0) => 2 * (a - b) * (1 + a + b) / ((1 + 2 * a) * Math.sqrt(a * (1 + a)));
const LamQ = (beta, tau, gamma) => {
  const th = 1 - tau - gamma;
  if (th < 0) return -1;
  return Math.pow(beta - 2 * tau, 2) / (2 * beta) + Math.sqrt(2) * (beta - tau - gamma) * (1 - beta - gamma) / Math.sqrt(beta * (1 - beta));
};
const betaFn = (x) => 1 - 2 * x - Math.sqrt(Math.max(0, 1 / 3 - 2 * x + 4 * x * x));
const Phi = (c, a0) => c + (c - 3 * a0) * (c - 3 * a0) / (4 * (1 - c));

console.log('=== 1. Multi-Split & Mixed-s Poisson-Dirichlet Density Verification ===');

const deltaStar = 1 - 1 / Math.sqrt(3);
const vMin2 = (2 - Math.sqrt(2 / 3)) / 5;
const vMin3 = 1 / 6;
const v4 = 2 / 15;
const v5 = 1 / 9;

assert.ok(Math.abs(Phi(2 * vMin2, vMin2) - 0.5) < 1e-14, 'vMin2 must solve Phi(2v,v)=1/2');
assert.ok(Math.abs(betaFn(1 / 6) - 1 / 3) < 1e-14, 'beta(1/6) == 1/3');
assert.ok(Math.abs(betaFn(vMin2) - vMin2) < 1e-14, 'beta(vMin2) == vMin2');
assert.ok(Math.abs(betaFn(2 / 9) - (5 - Math.sqrt(7)) / 9) < 1e-14, 'beta(2/9) == (5-sqrt(7))/9');

// Verify Phi >= 1/2 across all neutrality subsets for k = 2,3,4,5
for (const [k, vMin] of [[2, vMin2], [3, vMin3], [4, v4], [5, v5]]) {
  let minPhi = Infinity;
  for (let ks = 0; ks <= k; ks++) {
    if (ks * vMin > 1 / 3 + 1e-12) continue;
    for (let c = k * vMin; c <= 2 / 3 + 1e-12; c += 0.0005) {
      const aLo = ks * vMin;
      const aHi = Math.min(1 / 3, c - (k - ks) * vMin);
      if (aHi < aLo - 1e-12) continue;
      const a0 = Math.max(aLo, Math.min(aHi, c / 3));
      const p = Phi(c, a0);
      if (p < minPhi) minPhi = p;
    }
  }
  assert.ok(minPhi >= 0.5 - 1e-12, `Phi dropped below 0.5 for k=${k}: ${minPhi}`);
  console.log(`  k=${k} (v >= ${vMin.toFixed(6)}): min Phi = ${minPhi.toFixed(8)} >= 0.5`);
}

// Compute high-precision integrals of all 8 disjoint strata
const G = 4000;
const R0 = Math.log(2 / (3 * deltaStar));

let R2_le = 0;
for (let i = 0; i < G; i++) {
  const v1 = vMin2 + (1 / 3 - vMin2) * (i + 0.5) / G;
  const dv1 = (1 / 3 - vMin2) / G;
  const hi = Math.min(1 / 3, 2 / 3 - v1);
  if (hi > v1) R2_le += (dv1 / v1) * Math.log(hi / v1);
}

let R3 = 0;
const M3 = 600;
for (let i = 0; i < M3; i++) {
  const v1 = vMin3 + (vMin2 - vMin3) * (i + 0.5) / M3;
  const dv1 = (vMin2 - vMin3) / M3;
  for (let j = 0; j < M3; j++) {
    const v2 = v1 + (vMin2 - v1) * (j + 0.5) / M3;
    const dv2 = (vMin2 - v1) / M3;
    const hi = Math.min(deltaStar, 2 / 3 - v1 - v2);
    if (hi > v2) {
      assert.ok(hi < 1 / 3 + 1e-12, 'R3 third prime must stay < 1/3');
      R3 += (dv1 / v1) * (dv2 / v2) * Math.log(hi / v2);
    }
  }
}

let R4 = 0;
const M4 = 100;
for (let i1 = 0; i1 < M4; i1++) {
  const v1 = v4 + (vMin3 - v4) * (i1 + 0.5) / M4;
  const dv1 = (vMin3 - v4) / M4;
  for (let i2 = 0; i2 < M4; i2++) {
    const v2 = v1 + (vMin3 - v1) * (i2 + 0.5) / M4;
    const dv2 = (vMin3 - v1) / M4;
    for (let i3 = 0; i3 < M4; i3++) {
      const v3 = v2 + (vMin2 - v2) * (i3 + 0.5) / M4;
      const dv3 = (vMin2 - v2) / M4;
      const hi = Math.min(deltaStar, 2 / 3 - v1 - v2 - v3);
      if (hi > v3) {
        assert.ok(hi < 1 / 3 + 1e-12, 'R4 fourth prime must stay < 1/3');
        R4 += (dv1 / v1) * (dv2 / v2) * (dv3 / v3) * Math.log(hi / v3);
      }
    }
  }
}

let R5 = 0;
const M5 = 36;
for (let i1 = 0; i1 < M5; i1++) {
  const v1 = v5 + (v4 - v5) * (i1 + 0.5) / M5;
  const dv1 = (v4 - v5) / M5;
  for (let i2 = 0; i2 < M5; i2++) {
    const v2 = v1 + (v4 - v1) * (i2 + 0.5) / M5;
    const dv2 = (v4 - v1) / M5;
    for (let i3 = 0; i3 < M5; i3++) {
      const v3 = v2 + (vMin3 - v2) * (i3 + 0.5) / M5;
      const dv3 = (vMin3 - v2) / M5;
      for (let i4 = 0; i4 < M5; i4++) {
        const v4v = v3 + (vMin2 - v3) * (i4 + 0.5) / M5;
        const dv4 = (vMin2 - v3) / M5;
        const hi = Math.min(deltaStar, 2 / 3 - v1 - v2 - v3 - v4v);
        if (hi > v4v) R5 += (dv1 / v1) * (dv2 / v2) * (dv3 / v3) * (dv4 / v4v) * Math.log(hi / v4v);
      }
    }
  }
}

let R1_s = 0;
for (let i = 0; i < G; i++) {
  const u = 1 / 6 + (1 / 6) * (i + 0.5) / G;
  const du = (1 / 6) / G;
  const lo = Math.max(betaFn(u), 1 / 3);
  const hi = Math.min(deltaStar, 2 / 3 - u);
  if (hi > lo) R1_s += (du / u) * Math.log(hi / lo);
}

let R2_s = 0;
const M2s = 600;
for (let i = 0; i < M2s; i++) {
  const u1 = 1 / 9 + (1 / 6 - 1 / 9) * (i + 0.5) / M2s;
  const du1 = (1 / 6 - 1 / 9) / M2s;
  const u2hi = Math.min(1 / 6, 1 / 3 - u1);
  if (u2hi <= u1) continue;
  for (let j = 0; j < M2s; j++) {
    const u2 = u1 + (u2hi - u1) * (j + 0.5) / M2s;
    const du2 = (u2hi - u1) / M2s;
    const lo = Math.max(betaFn(u1 + u2), 1 / 3);
    const hi = Math.min(deltaStar, 2 / 3 - u1 - u2);
    if (hi > lo) R2_s += (du1 / u1) * (du2 / u2) * Math.log(hi / lo);
  }
}

let R3_s = 0;
const M3s = 70;
for (let i1 = 0; i1 < M3s; i1++) {
  const u1 = 1 / 12 + (1 / 9 - 1 / 12) * (i1 + 0.5) / M3s;
  const du1 = (1 / 9 - 1 / 12) / M3s;
  for (let i2 = 0; i2 < M3s; i2++) {
    const u2 = u1 + (1 / 9 - u1) * (i2 + 0.5) / M3s;
    const du2 = (1 / 9 - u1) / M3s;
    const u3hi = Math.min(1 / 6, 1 / 3 - u1 - u2);
    if (u3hi <= u2) continue;
    for (let i3 = 0; i3 < M3s; i3++) {
      const u3 = u2 + (u3hi - u2) * (i3 + 0.5) / M3s;
      const du3 = (u3hi - u2) / M3s;
      const lo = Math.max(betaFn(u1 + u2 + u3), 1 / 3);
      const hi = Math.min(deltaStar, 2 / 3 - u1 - u2 - u3);
      if (hi > lo) R3_s += (du1 / u1) * (du2 / u2) * (du3 / u3) * Math.log(hi / lo);
    }
  }
}

const totalDensity = R0 + R2_le + R3 + R4 + R5 + R1_s + R2_s + R3_s;
console.log('  Strata:', {
  R0: +R0.toFixed(6),
  R2_le: +R2_le.toFixed(6),
  R3: +R3.toFixed(6),
  R4: +R4.toFixed(6),
  R5: +R5.toFixed(6),
  R1_s: +R1_s.toFixed(6),
  R2_s: +R2_s.toFixed(6),
  R3_s: +R3_s.toFixed(6),
  TOTAL: +totalDensity.toFixed(6)
});
assert.ok(totalDensity > 0.6750 && totalDensity > 2 / 3, `Expected density > 0.675, got ${totalDensity}`);

// Empirical sanity check on primitive pairs (a, b) with 1 <= a < b <= 100
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
let testedPairs = 0;
for (let b = 2; b <= 100; b++) {
  for (let a = 1; a < b; a++) {
    if (gcd(a, b) !== 1) continue;
    const s = a + b;
    const Q = a * a - a * b + b * b;
    const g = gcd(s, Q);
    assert.ok(g === 1 || g === 3, `gcd(s, Q) must divide 3 at (${a},${b})`);
    testedPairs++;
  }
}
console.log(`  Verified gcd(s, Q) | 3 on ${testedPairs} coprime pairs.`);

console.log('\n=== 2. Adaptive Cubic Congruence Packing & Saddle Optimization ===');

// Exact sum-of-squares algebraic identity at c = 1/5
let maxSosErr = 0;
for (let ui = 0; ui <= 200; ui++) {
  const u = (1 / 3) * ui / 200;
  for (let di = 0; di <= 200; di++) {
    const d = di / 200;
    const lhs = Math.pow(1 - u - (u + d) / 5, 2) - (1 - d) * (1 - 3 * u);
    const rhs = 0.6 * (1 - d) * (u + d) + Math.pow((4 * d - 6 * u) / 5, 2);
    maxSosErr = Math.max(maxSosErr, Math.abs(lhs - rhs));
  }
}
assert.ok(maxSosErr < 1e-14, `SOS identity error ${maxSosErr}`);

// Direct shell sum check at c = 1/5 (< 20/delta) and c = 11/50 (< 19.75/delta)
for (const [cStep, cap] of [[1 / 5, 20.0], [11 / 50, 19.75]]) {
  let maxProd = 0;
  for (let m = 1; m <= 5000; m++) {
    const d = m / 5000;
    const lam = 1 - d;
    let u = 0, sum = 0;
    while (u < 1 / 3 - 1e-12) {
      const uNext = Math.min(1 / 3, u + cStep * (u + d));
      const den = (1 - uNext) ** 2 - lam * (1 - 3 * u);
      assert.ok(den > 0, `den <= 0 at d=${d}, u=${u}`);
      sum += 2 * lam / den;
      u = uNext;
    }
    if (sum * d > maxProd) maxProd = sum * d;
  }
  assert.ok(maxProd < cap, `Expected M*delta < ${cap}, got ${maxProd}`);
  console.log(`  Step c=${cStep.toFixed(2)}: sup_{0<delta<=1} (M*delta) = ${maxProd.toFixed(6)} < ${cap}`);
}

// BigInt fiber verification for Eq. (9): N = 1729 (M=2) and N = 15170835645 (M=3)
function gcdBig(a, b) { while (b !== 0n) { [a, b] = [b, a % b]; } return a; }
function factorSupportMod3Big(n) {
  let rem = n, Lb = 1n, Lu = 1n;
  for (let p = 2n; p * p <= rem; p++) {
    if (rem % p !== 0n) continue;
    let pw = 1n;
    while (rem % p === 0n) { rem /= p; pw *= p; }
    if (p % 3n === 2n) Lu *= pw; else Lb *= pw;
  }
  if (rem > 1n) { if (rem % 3n === 2n) Lu *= rem; else Lb *= rem; }
  return { Lb, Lu };
}
function lcmBig(a, b) { return (a / gcdBig(a, b)) * b; }

const fibers = [
  { N: 1729n, xs: [1n, 9n], ys: [12n, 10n] },
  { N: 15170835645n, xs: [517n, 709n, 1733n], ys: [2468n, 2456n, 2152n] }
];
for (const fib of fibers) {
  for (let i = 0; i < fib.xs.length; i++) {
    const x = fib.xs[i], y = fib.ys[i];
    assert.equal(x ** 3n + y ** 3n, fib.N);
    assert.equal(gcdBig(x, y), 1n);
  }
  const L = fib.xs.reduce((acc, x) => lcmBig(acc, x), 1n);
  const { Lb, Lu } = factorSupportMod3Big(L);
  const M = fib.xs.length;
  const lhs = Number(Lb) ** 3 * Number(Lu);
  const rhs = Math.pow(Number(fib.N), 1 - 20 / (M - 1));
  assert.ok(lhs > rhs, `Fiber N=${fib.N} failed L_b^3 L_u > N^{1-20/(M-1)}`);
  console.log(`  Fiber N=${fib.N} (M=${M}): L=${L}, L_b=${Lb}, L_u=${Lu}, L_b^3*L_u=${lhs.toExponential(4)} > N^{1-20/(M-1)}=${rhs.toExponential(4)}`);
}

// Saddle optimization checks
const t1 = (Math.sqrt(33) - 5) / 4;
const f1 = Math.pow(t1, -0.5) / (1 - t1) * (1 + 2 * t1);
assert.ok(Math.abs(f1 - 3.9081674) < 1e-6);
assert.ok(Math.pow(t1, -0.5) * Math.pow(f1, 7) < 2 * Math.pow(4, 7), 'Must beat 2*4^s at s=7');
const f0 = Math.pow(1 / 3, -0.5) / (1 - 1 / 3);
assert.ok(Math.abs(f0 - 3 * Math.sqrt(3) / 2) < 1e-12);
assert.ok(Math.sqrt(3) * f0 < 2 * (8 / 3), 'All-inert must beat 2*(8/3)^s already at s=1');
console.log(`  Saddle bases: alpha=1 -> t*=${t1.toFixed(6)}, base=${f1.toFixed(6)}; alpha=0 -> t*=1/3, base=${f0.toFixed(6)}`);

console.log('\n=== 3. Runge + Parity-Split 3-Descent + Sidon-Quotient Synthesis ===');

// Sieve primes up to 400 and check explicit small-k improvement
const PMAX = 400;
const isPrime = new Uint8Array(PMAX + 1).fill(1);
isPrime[0] = isPrime[1] = 0;
for (let p = 2; p * p <= PMAX; p++) if (isPrime[p]) for (let q = p * p; q <= PMAX; q += p) isPrime[q] = 0;

let pi1 = 0, pi2 = 0, piTotal = 0;
for (let n = 2; n <= PMAX; n++) {
  if (!isPrime[n]) continue;
  piTotal++;
  if (n % 3 === 1) pi1++;
  else if (n % 3 === 2) pi2++;
  if (n % 2 === 0 && n >= 20) {
    const newExp = 0.75 * (2 * pi1 + pi2 + 1) + Math.log2(1.5);
    const oldExp = 2 * piTotal + 2;
    assert.ok(newExp < oldExp, `Expected strict improvement at 2k=${n}`);
  }
}
console.log(`  At 2k=${PMAX}: pi=${piTotal} (1mod3:${pi1}, 2mod3:${pi2}); binary exponent ${(0.75*(2*pi1+pi2+1)+Math.log2(1.5)).toFixed(3)} vs old ${2*piTotal+2}, asymptotic base 2^(9/8)=${Math.pow(2, 9/8).toFixed(6)}`);

console.log('\n=== 4. Pareto Frontier & Exact 4/27 Algebraic Supremum ===');

const wMinKap = { a: 0.0112, b: 0.000089, beta: 0.041, tau: 0.0002, gam: 0.0008 };
{
  const sumL = LamS(wMinKap.a, wMinKap.b) + LamQ(wMinKap.beta, wMinKap.tau, wMinKap.gam);
  const A = Fsph(wMinKap.a) - Fsph(wMinKap.b);
  const B = H2(wMinKap.beta) + wMinKap.beta * Math.LN2 - H3(wMinKap.tau, wMinKap.gam, 1 - wMinKap.tau - wMinKap.gam);
  const kap = 2 * A + B;
  assert.ok(sumL > 0.5, `LamS+LamQ=${sumL} <= 0.5`);
  assert.ok(kap < 0.312425, `kap=${kap}`);
  console.log(`  Min-kappa witness: LamS+LamQ=${sumL.toFixed(7)}, A=${A.toFixed(7)}, B=${B.toFixed(7)}, kappa=${kap.toFixed(7)} (vs 0.313453)`);
}

const wPareto = { a: 0.013, b: 0.00017, beta: 0.037, tau: 0.0001, gam: 0.0007 };
{
  const sumL = LamS(wPareto.a, wPareto.b) + LamQ(wPareto.beta, wPareto.tau, wPareto.gam);
  const A = Fsph(wPareto.a) - Fsph(wPareto.b);
  const B = H2(wPareto.beta) + wPareto.beta * Math.LN2 - H3(wPareto.tau, wPareto.gam, 1 - wPareto.tau - wPareto.gam);
  const kap = 2 * A + B;
  const lam = Math.log(1 + Math.exp(B)) / 3;
  const alphaMin = (0.30 - lam) / (kap - lam);
  const rMin = (0.30 - lam + (lam - B) * alphaMin) / A;
  assert.ok(sumL > 0.5, `LamS+LamQ=${sumL} <= 0.5`);
  assert.ok(alphaMin > 0.74687 && rMin > 1.49374);
  console.log(`  Pareto witness (sigma=0.30): LamS+LamQ=${sumL.toFixed(7)}, alphaMin=${alphaMin.toFixed(6)}, r_d/X>=${rMin.toFixed(6)} (vs 0.727077, 1.45415)`);
}

// Exact BigInt algebraic verification for E(r, k) <= 2r/9 + 4/27 for ALL 4 <= r <= 5000
for (let r = 4n; r <= 5000n; r++) {
  const m = r / 4n;
  const j = r % 4n;
  const k = (j === 0n) ? m : m + 1n;
  assert.ok(k >= 1n && 2n * k < r, `Invalid k=${k} at r=${r}`);
  const lhsNum = 4n * (6n * r + 4n) * (r + 2n * k) * (r + 1n - k) - 27n * r * r * (r + 2n);
  let polyExpected;
  if (j === 0n) polyExpected = 96n * m;
  else if (j === 1n) polyExpected = 132n * m + 39n;
  else if (j === 2n) polyExpected = 144n * m + 80n;
  else polyExpected = 132n * m + 105n;
  assert.equal(lhsNum, polyExpected, `Mismatch at r=${r}`);
  assert.ok(lhsNum > 0n);
}
console.log('  Verified exact BigInt 4-residue polynomial identities P_j(m) > 0 for all 4 <= r <= 5000 (tightening 1/3 -> 4/27).');

console.log('\nALL ASSERTIONS PASSED.');
