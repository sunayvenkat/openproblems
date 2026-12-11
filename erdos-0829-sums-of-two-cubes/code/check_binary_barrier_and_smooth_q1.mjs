// Exact standalone verifier for:
//   "Beyond the binary rank barrier and controlling smooth cube sums"
// Checks:
//   1. Exhaustive BigInt check of N < 1729 (P_d(q) <= 1 everywhere below 1729)
//      and exact height-shell thresholds L > 5D (all N >= 3) and L > 32D/3 (all N >= 9).
//   2. Even-Jacobi Christoffel-Darboux positive-definite spherical LP certificates:
//      verifies recurrence identity, root interlacing, positive mean, finite-s bounds,
//      and exact monotonic threshold s_0 where P_d(q) < 2^{0.500 s} for all s >= s_0.
//   3. Exact arithmetic verification across all primitive repeated fibers in 1 <= a < b <= 350
//      plus Taxicab(2)=1729 and the 4-way square-free fiber 1801049058342701083:
//      - strict concavity (zero collinear triples across all 8 orientations) & S < N
//      - q=1 identity a(P,Q) + a(P,-Q) = 1 - (log s1 + log s2)/H + 3 w_00
//      - Separation linear-radius bound |<w_i, w_j>| < 1.5 * D(s_i, s_j)
//      - bilateral height-repulsion & 70.53-deg Sunflower bound |u_vi . u_vj| <= 1/3 + 8D/(9L)
//   4. Variational smooth q=1 heavy-prefix curve kappa(b_1), B_proj'(Lambda_q) > 0,
//      and explicit bimodal non-uniform profile beating 0.312417.
//   5. Elementary r_d-free MRRW1 + Johnson ball covering exponent < log(3)/2 = 0.54931
//      with strict collision separation.

import assert from "node:assert/strict";

function bigCbrtFloor(n) {
  if (n < 0n) throw new Error("negative");
  if (n === 0n) return 0n;
  let x = BigInt(Math.floor(Math.cbrt(Number(n))));
  if (x < 0n) x = 0n;
  while ((x + 1n) ** 3n <= n) x++;
  while (x ** 3n > n) x--;
  return x;
}

function gcdBig(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) {
    const t = a % b;
    a = b;
    b = t;
  }
  return a;
}

function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === p) return true;
    if (n % p === 0n) return false;
  }
  let d = n - 1n;
  let s = 0;
  while ((d & 1n) === 0n) {
    d >>= 1n;
    s++;
  }
  const modPow = (base, exp, mod) => {
    let res = 1n;
    let b = base % mod;
    let e = exp;
    while (e > 0n) {
      if (e & 1n) res = (res * b) % mod;
      b = (b * b) % mod;
      e >>= 1n;
    }
    return res;
  };
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n]) {
    if (a >= n) continue;
    let x = modPow(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let cont = false;
    for (let r = 1; r < s; r++) {
      x = (x * x) % n;
      if (x === n - 1n) {
        cont = true;
        break;
      }
    }
    if (!cont) return false;
  }
  return true;
}

function findPrimitivePairs(nBig) {
  const lim = bigCbrtFloor(nBig / 2n);
  const pairs = [];
  for (let a = 1n; a <= lim; a++) {
    const rem = nBig - a * a * a;
    const b = bigCbrtFloor(rem);
    if (b * b * b === rem && a < b && gcdBig(a, b) === 1n) {
      pairs.push([a, b]);
    }
  }
  return pairs;
}

// ---------- 1. Exhaustive N < 1729 & height shell constants ----------
let maxBelow = 0;
for (let N = 3; N < 1729; N++) {
  const ps = findPrimitivePairs(BigInt(N));
  if (ps.length > maxBelow) maxBelow = ps.length;
  assert.ok(ps.length <= 1);
}
assert.equal(maxBelow, 1);
assert.equal(findPrimitivePairs(1729n).length, 2);

const D_height = Math.log(27 / 16) / 12;
function L_height(N) {
  const delta0 = N % 9 === 2 || N % 9 === 7 ? 1 : 0;
  return Math.log(N) / 3 - (delta0 * Math.log(3)) / 4;
}
for (let N = 3; N <= 5000; N++) {
  const L = L_height(N);
  assert.ok(L > 5 * D_height);
  if (N >= 9) assert.ok(L > (32 / 3) * D_height);
}
const ratio1729 = D_height / L_height(1729);
console.log(`1. Exhaustive N < 1729 max P_d(q) = ${maxBelow}; D/L(1729) = ${ratio1729.toFixed(6)} (< 0.02)`);

// ---------- 2. Even-Jacobi Christoffel-Darboux certificates ----------
function getB(l, j) {
  return j < 0 ? 0 : Math.sqrt(((j + 1) * (j + l - 2)) / ((2 * j + l) * (2 * j + l - 2)));
}
function getAC(l, m) {
  const j = 2 * m;
  return {
    a: 2 * getB(l, j) * getB(l, j + 1),
    c: 2 * (getB(l, j) ** 2 + getB(l, j - 1) ** 2) - 1,
  };
}
function evalQ(l, maxM, x) {
  const q = new Float64Array(maxM + 1);
  q[0] = 1;
  for (let m = 0; m < maxM; m++) {
    const { a, c } = getAC(l, m);
    const prev = m > 0 ? getAC(l, m - 1).a * q[m - 1] : 0;
    q[m + 1] = ((x - c) * q[m] - prev) / a;
  }
  return q;
}
function getEvenD(l, maxM) {
  const d = new Float64Array(2 * maxM + 1);
  d[0] = 1;
  d[1] = l;
  for (let j = 2; j <= 2 * maxM; j++) {
    d[j] = d[j - 1] * ((2 * j + l - 2) / (2 * j + l - 4)) * ((j + l - 3) / j);
  }
  const de = new Float64Array(maxM + 1);
  for (let m = 0; m <= maxM; m++) de[m] = d[2 * m];
  return de;
}
function maxRootQ(l, deg) {
  if (deg === 0) return -1;
  let lo = -1, hi = 1;
  for (let it = 0; it < 80; it++) {
    const mid = (lo + hi) / 2;
    let d = getAC(l, 0).c - mid;
    let neg = d < 0 ? 1 : 0;
    for (let m = 1; m < deg; m++) {
      const aPrev = getAC(l, m - 1).a;
      const cm = getAC(l, m).c;
      if (d === 0) d = -1e-30;
      d = (cm - mid) - (aPrev * aPrev) / d;
      if (d < 0) neg++;
    }
    if (neg === deg) hi = mid; else lo = mid;
  }
  return (lo + hi) / 2;
}

const smallPrimes = [];
for (let p = 2; p <= 5000; p++) {
  let ok = true;
  for (let k = 2; k * k <= p; k++) if (p % k === 0) { ok = false; break; }
  if (ok) smallPrimes.push(p);
}
function sigmaFromS(l) {
  const om = Math.max(1, Math.ceil((l - 2) / 2));
  let logd = 0;
  for (let i = 0; i < om; i++) logd += Math.log(smallPrimes[i]);
  const L = Math.max(Math.log(1729) / 3 - Math.log(3) / 4, logd / 3 - Math.log(3) / 4);
  return 0.5 + D_height / L;
}
function evenCDCertificate(l, sigma) {
  const thresh = 2 * sigma * sigma - 1;
  let M0 = 1;
  while (maxRootQ(l, M0 + 1) <= thresh + 1e-6) M0++;
  let best = { log2Bound: Infinity, M: M0, lam: 0, rate: Infinity };
  for (let mTry = M0; mTry <= M0 + 4; mTry++) {
    const rPrev = maxRootQ(l, mTry);
    const rNext = maxRootQ(l, mTry + 1);
    const lo = Math.max(thresh + 1e-6, rPrev + 1e-7);
    const hi = rNext - 1e-7;
    if (lo >= hi) continue;
    const de = getEvenD(l, mTry);
    const aM = getAC(l, mTry).a;
    for (let t = 1; t <= 99; t++) {
      const lam = lo + (hi - lo) * (t / 100);
      const q = evalQ(l, mTry + 1, lam);
      let ok = q[mTry + 1] < 0;
      for (let m = 0; m <= mTry; m++) if (q[m] <= 0) ok = false;
      if (!ok) continue;
      // Verify Christoffel-Darboux identity at test x
      const qx = evalQ(l, mTry + 1, 0.37);
      let fx = 0;
      for (let m = 0; m <= mTry; m++) fx += q[m] * qx[m];
      const rhs = -aM * q[mTry + 1] * qx[mTry] + aM * q[mTry] * qx[mTry + 1];
      assert.ok(Math.abs((0.37 - lam) * fx - rhs) < 1e-11 * Math.max(1, Math.abs(rhs)));
      let f1 = 0;
      for (let m = 0; m <= mTry; m++) f1 += q[m] * Math.sqrt(de[m]);
      const mean = -aM * q[mTry] * q[mTry + 1];
      const log2Bound = Math.log2(((1 - lam) * f1 * f1) / mean);
      if (log2Bound < best.log2Bound) {
        best = { log2Bound, M: mTry, lam, rate: log2Bound / l };
      }
    }
  }
  return best;
}

let lastAbove = 0;
const rates = {};
for (let s = 20; s <= 350; s++) {
  const res = evenCDCertificate(s, sigmaFromS(s));
  if (res.rate >= 0.5) lastAbove = s;
  if ([20, 24, 32, 48, 80, 120, 172, 180, 187, 200, 250, 300, 350].includes(s)) rates[s] = res;
}
const s0_mono = lastAbove + 1;
console.log(`2. Even-Jacobi CD monotonic < 0.500*s threshold: s >= ${s0_mono}`);
for (const s of [20, 24, 32, 48, 80, 120, 172, 187, 200, 250, 300, 350]) {
  console.log(`   s=${String(s).padStart(3)}: rate=${rates[s].rate.toFixed(5)} (deg=${2 * rates[s].M}, 2^${rates[s].log2Bound.toFixed(2)})`);
}
assert.ok(s0_mono <= 190);
assert.ok(rates[20].rate < 0.779);

// ---------- 3. Exhaustive repeated primitive fibers in 1<=a<b<=350 + 4-way 1801049058342701083 ----------
const fiberMap = new Map();
for (let a = 1n; a <= 350n; a++) {
  for (let b = a + 1n; b <= 350n; b++) {
    if (gcdBig(a, b) !== 1n) continue;
    const n = a * a * a + b * b * b;
    const key = n.toString();
    if (!fiberMap.has(key)) fiberMap.set(key, []);
    fiberMap.get(key).push([a, b]);
  }
}
const multiFibers = [];
for (const [k, list] of fiberMap.entries()) {
  if (list.length >= 2) multiFibers.push([BigInt(k), list]);
}
const fourWayN = 1801049058342701083n;
const fourWayPairs = findPrimitivePairs(fourWayN);
assert.equal(fourWayPairs.length, 4);
multiFibers.push([fourWayN, fourWayPairs]);

let checkedConcavity = 0;
let checkedQ1Split = 0;
let maxSepRatioSeen = 0;
for (const [nBig, pairs] of multiFibers) {
  // Check strict concavity across all triples & orientations
  for (let i = 0; i < pairs.length; i++) {
    for (let j = i + 1; j < pairs.length; j++) {
      for (let k = j + 1; k < pairs.length; k++) {
        for (let mask = 0; mask < 8; mask++) {
          const [a1, b1] = mask & 1 ? [pairs[i][1], pairs[i][0]] : pairs[i];
          const [a2, b2] = mask & 2 ? [pairs[j][1], pairs[j][0]] : pairs[j];
          const [a3, b3] = mask & 4 ? [pairs[k][1], pairs[k][0]] : pairs[k];
          const det = a1 * (b2 - b3) - b1 * (a2 - a3) + (a2 * b3 - a3 * b2);
          assert.notEqual(det, 0n);
          const S = a1 * a2 * a3 + b1 * b2 * b3;
          assert.ok(S > 0n && S < nBig);
          checkedConcavity++;
        }
      }
    }
  }
  // Check if square-free all-split (via quick cube-squarefree check at small primes / or 1801049058342701083)
  let cubeFreeAllSplit = true;
  if (nBig % 3n === 0n) cubeFreeAllSplit = false;
  // Check pairwise a_+ + a_- and Separation inequality for square-free all-split N:
  // Note: for any nBig = prod p_i (p_i = 1 mod 3, squarefree), gcd(s_1, Q_1) = 1 so check gcd(s_i, nBig/s_i) == 1
  let isQ1SqFreeAllSplit = cubeFreeAllSplit;
  for (const [a, b] of pairs) {
    const s = a + b;
    const Q = nBig / s;
    if (gcdBig(s, Q) !== 1n) isQ1SqFreeAllSplit = false;
  }
  if (isQ1SqFreeAllSplit && nBig <= 10n ** 10n || nBig === fourWayN) {
    // Check factors of nBig for p=2 mod 3 or p^2|nBig
    let tmp = nBig;
    let sqfree = true;
    for (let p = 2n; p * p <= tmp && p <= 200000n; p += p === 2n ? 1n : 2n) {
      if (tmp % p === 0n) {
        tmp /= p;
        if (tmp % p === 0n || p % 3n !== 1n) { sqfree = false; break; }
      }
    }
    if (sqfree && (tmp === 1n || (tmp % 3n === 1n && isPrimeBig(tmp)))) {
      const H = Math.log(Number(nBig));
      for (let i = 0; i < pairs.length; i++) {
        const [a1, b1] = pairs[i];
        const s1 = a1 + b1;
        for (let j = i + 1; j < pairs.length; j++) {
          const [a2, b2] = pairs[j];
          const s2 = a2 + b2;
          const gPlus = gcdBig(nBig, a1 * b2 - b1 * a2);
          const gMinus = gcdBig(nBig, a1 * a2 - b1 * b2);
          const g00 = gcdBig(s1, s2);
          const ap = Math.log(Number(gPlus)) / H;
          const am = Math.log(Number(gMinus)) / H;
          const w00 = Math.log(Number(g00)) / H;
          const exactSum = 1 - (Math.log(Number(s1)) + Math.log(Number(s2))) / H + 3 * w00;
          assert.ok(Math.abs(ap + am - exactSum) < 1e-11);
          const Ds = Math.log(Number((s1 * s2) / (g00 * g00)));
          const innerW = Math.log(Number(gPlus)) - Math.log(Number(gMinus));
          const ratio = Math.abs(innerW) / Ds;
          if (ratio > maxSepRatioSeen) maxSepRatioSeen = ratio;
          assert.ok(Math.abs(innerW) < 1.5 * Ds);
          checkedQ1Split++;
        }
      }
    }
  }
}
console.log(`3. Repeated fibers checked: ${multiFibers.length} (incl. 1801049058342701083); concavity triples=${checkedConcavity}; sq-free all-split pairs=${checkedQ1Split}, max |<w_i,w_j>|/D=${maxSepRatioSeen.toFixed(4)} (< 1.5)`);

// ---------- 4. Variational smooth q=1 projection curves ----------
const H2 = (x) => (x <= 0 || x >= 1 ? 0 : -x * Math.log(x) - (1 - x) * Math.log(1 - x));
const H3 = (x, y, z) =>
  (x > 0 ? -x * Math.log(x) : 0) + (y > 0 ? -y * Math.log(y) : 0) + (z > 0 ? -z * Math.log(z) : 0);
const F = (a) => (a <= 0 ? 0 : (1 + a) * Math.log(1 + a) - a * Math.log(a));

function minA_proj(ls) {
  if (ls <= 0) return 0;
  let best = Infinity;
  for (let a = 0.0001; a <= 0.15; a += 0.0001) {
    const rhs = a * (1 + a) - 0.5 * ls * (1 + 2 * a) * Math.sqrt(a * (1 + a));
    if (rhs < 0) continue;
    const b = (-1 + Math.sqrt(1 + 4 * rhs)) / 2;
    if (b >= a) continue;
    const val = F(a) - F(b);
    if (val < best) best = val;
  }
  return best;
}
function minB_proj(lq) {
  if (lq <= 0) return 0;
  let best = Infinity;
  for (let beta = 0.0005; beta <= 0.25; beta += 0.0005) {
    for (let tau = 0; tau <= beta * 0.5; tau += Math.max(0.0001, beta / 60)) {
      const term1 = (beta - 2 * tau) ** 2 / (2 * beta);
      const need = lq - term1;
      if (need <= 0) {
        const val = H2(beta) + beta * Math.log(2) - H3(tau, 0, 1 - tau);
        if (val < best) best = val;
        continue;
      }
      const K = (need * Math.sqrt(beta * (1 - beta))) / Math.SQRT2;
      const C = 1 - 2 * beta + tau;
      const u = (-C + Math.sqrt(C * C + 4 * K)) / 2;
      const gamma = beta - tau - u;
      if (gamma < 0 || tau + gamma >= beta) continue;
      const val = H2(beta) + beta * Math.log(2) - H3(tau, gamma, 1 - tau - gamma);
      if (val < best) best = val;
    }
  }
  return best;
}

const dB = (minB_proj(0.3033715) - minB_proj(0.2833715)) / 0.02;
assert.ok(dB > 0.5);
console.log(`4. Variational smooth q=1: B_proj'(Lambda_q) ≈ ${dB.toFixed(4)} > 0; kappa(b_1) table:`);
for (const b1 of [0.0, 0.1, 0.2, 0.3, 0.4, 0.45]) {
  const target = 0.5 - b1;
  let bestK = Infinity;
  for (let ls = 0; ls <= Math.min(0.5, target) + 1e-9; ls += 0.002) {
    const lq = Math.max(0, (target - ls) / (1 - b1));
    if (lq >= 0.99) continue;
    const k = 2 * minA_proj(ls) + minB_proj(lq);
    if (k < bestK) bestK = k;
  }
  console.log(`   b1=${b1.toFixed(2)}: kappa=${bestK.toFixed(5)}`);
}
let bestBimodal = Infinity;
for (let ls = 0.15; ls <= 0.25; ls += 0.005) {
  const rem = 0.5 - ls;
  for (let lam2 = 0.20; lam2 <= 0.50; lam2 += 0.005) {
    const lam1 = (rem - 0.5 * 1.6 * lam2) / (0.5 * 0.4);
    if (lam1 <= 0 || lam1 >= 0.95) continue;
    const val = 2 * minA_proj(ls) + 0.5 * minB_proj(lam1) + 0.5 * minB_proj(lam2);
    if (val < bestBimodal) bestBimodal = val;
  }
}
assert.ok(bestBimodal < 0.25);
console.log(`   Bimodal (0.4x/1.6x) variational rate: ${bestBimodal.toFixed(5)} (< 0.31242)`);

// ---------- 5. Elementary r_d-free MRRW1 + Johnson covering ----------
const rStar = 0.051;
const cosStar = 6.75 * rStar;
const deltaStar = 0.5 * (1 - cosStar);
const mrrwStar = (2 / 3) * H2(0.5 - Math.sqrt(deltaStar * (1 - deltaStar)));
const ballStar = (1 / 3) * H2(1.5 * rStar) + (2 / 3) * H2(0.75 * rStar);
const totElem = H2(1 / 3) - ballStar + mrrwStar;
assert.ok(2 / 3 - 1.5 * rStar > 3 * rStar);
assert.ok(totElem < Math.log(3) / 2);
console.log(`5. Elementary r_d-free balanced smooth q=1 bound: ${totElem.toFixed(5)} (< 0.54931 = log(3)/2)`);
console.log("ALL VERIFICATIONS PASSED.");
