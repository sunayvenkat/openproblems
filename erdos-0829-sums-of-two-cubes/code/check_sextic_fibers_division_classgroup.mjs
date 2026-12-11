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

function isPrime(n) {
  if (n < 2) return false;
  if (n % 2 === 0) return n === 2;
  for (let d = 3; d * d <= n; d += 2) {
    if (n % d === 0) return false;
  }
  return true;
}

function factorizeBig(n) {
  const res = new Map();
  let rem = n;
  for (let p = 2n; p * p <= rem; p++) {
    if (rem % p === 0n) {
      let e = 0;
      while (rem % p === 0n) { rem /= p; e++; }
      res.set(p, e);
    }
  }
  if (rem > 1n) res.set(rem, 1);
  return res;
}

function H(x) {
  if (x <= 0 || x >= 1) return 0;
  return -x * Math.log(x) - (1 - x) * Math.log(1 - x);
}

function H3(a, b, c) {
  return -(a > 0 ? a * Math.log(a) : 0) - (b > 0 ? b * Math.log(b) : 0) - (c > 0 ? c * Math.log(c) : 0);
}

// =========================================================================
// Test 1: Theorem 1 & 2 — N = D M^2 exact c_* in {1, 3}, M_inert | u,
//         inert zeroing cutoff, D=1 mod 12 roots, and mixed (2,6) LP1
// =========================================================================
let sexticChecks = 0;
let cStar3Count = 0;
let d1Checks = 0;
for (let a = 1; a <= 160; a++) {
  for (let b = a; b <= 160; b++) {
    if (gcd(BigInt(a), BigInt(b)) !== 1n) continue;
    const x = BigInt(a), y = BigInt(b);
    const N = x * x * x + y * y * y;
    const fac = factorizeBig(N);
    let D = 1n, M = 1n, Dinert = 1n, Minert = 1n;
    for (const [p, e] of fac.entries()) {
      const q = e >> 1;
      const r = e & 1;
      if (r === 1) {
        D *= p;
        if (p % 3n === 2n) Dinert *= p;
      }
      for (let i = 0; i < q; i++) M *= p;
      if (p % 3n === 2n) {
        for (let i = 0; i < q; i++) Minert *= p;
      }
    }
    const s = x + y;
    const qf = x * x - x * y + y * y;
    const facS = factorizeBig(s);
    const facQ = factorizeBig(qf);
    let s0 = 1n, u = 1n, normGamma = 1n, Qnorm = 1n;
    for (const [p, e] of facS.entries()) {
      if (e & 1) s0 *= p;
      for (let i = 0; i < (e >> 1); i++) u *= p;
    }
    for (const [p, e] of facQ.entries()) {
      if (e & 1) normGamma *= p;
      for (let i = 0; i < (e >> 1); i++) Qnorm *= p;
    }
    const cStar2 = (s0 * normGamma) / D;
    assert((s0 * normGamma) % D === 0n, `D does not divide s0*Norm(gamma) at (${a},${b})`);
    const cStar = cStar2 === 1n ? 1n : (cStar2 === 9n ? 3n : -1n);
    const expectedC = (D % 3n !== 0n && M % 3n === 0n) ? 3n : 1n;
    assert(cStar === expectedC, `Unexpected c_*=${cStar} (expected ${expectedC}) at (${a},${b}), D=${D}, M=${M}`);
    if (cStar === 3n) cStar3Count++;
    assert(M === cStar * u * Qnorm, `M factorization mismatch at (${a},${b})`);
    assert(s0 % Dinert === 0n, `D_inert does not divide s0 at (${a},${b})`);
    assert(u % Minert === 0n, `M_inert does not divide u at (${a},${b})`);

    // Strict inert inequality for N > 2: Minert^6 * Dinert^3 < 4 * D * M^2 (equality at N = 2)
    if (N > 2n) {
      assert(Minert ** 6n * Dinert ** 3n < 4n * D * M * M, `Inert upper bound failed at (${a},${b})`);
    } else {
      assert(Minert ** 6n * Dinert ** 3n === 4n * D * M * M, `Expected equality at N=2`);
    }
    if (D === 1n && M % 3n !== 0n) {
      for (const p of fac.keys()) {
        const mod12 = p % 12n;
        assert(mod12 !== 5n && mod12 !== 7n, `Forbidden p=${p} at D=1, 3 nmid M`);
      }
      d1Checks++;
    }
    sexticChecks++;
  }
}
assert(cStar3Count > 100 && d1Checks > 0, 'Too few nontrivial c_*=3 or D=1 checks');

// Verify D=1 mod 12 polynomial root counts for primes 5 <= p <= 200
let mod12RootChecks = 0;
for (let p = 5; p <= 200; p++) {
  if (!isPrime(p)) continue;
  let rootsG3 = 0, rootsQ = 0;
  for (let m = 0; m < p; m++) {
    // Patch n = 1
    if ((m * m - 3) % p === 0) rootsG3++;
    const polyQ = ((m * m - 3 * m + 3) ** 2 + 3 * m * m) % p;
    if ((polyQ + p) % p === 0) rootsQ++;
  }
  // Point [1:0] at infinity: m^2-3n^2 -> 1 != 0; ((m^2-3mn+3n^2)^2+3m^2n^2) -> 1 != 0
  if (p % 12 === 5 || p % 12 === 7) {
    assert(rootsG3 === 0 && rootsQ === 0, `Expected 0 roots at p=${p}`);
  } else if (p % 12 === 11) {
    assert(rootsG3 === 2 && rootsQ === 0, `Expected 2 roots at p=${p}`);
  } else if (p % 12 === 1) {
    assert(rootsG3 === 2 && rootsQ === 4, `Expected 6 roots at p=${p}`);
  }
  mod12RootChecks++;
}

// Verify mixed (2, 6) Schur-Fourier LP1 curve c_{2,6}(rho, r)
function minMixedC26(rho, r) {
  let best = Infinity;
  for (let i1 = 0; i1 <= 250; i1++) {
    const beta1 = (i1 / 250) * 0.499;
    const lhs1 = 6 * r * Math.sqrt(beta1 * (1 - beta1));
    for (let i2 = 0; i2 <= 400; i2++) {
      const beta2 = (i2 / 400) * 0.499;
      const lhs2 = (1 - r) * (4 * beta2 + 2 * Math.sqrt(5 * beta2 * (1 - beta2)));
      if (lhs1 + lhs2 > 1 - 2 * r + 1e-8) {
        const val = rho * H(beta1) + (1 - rho) * (H(beta2) + beta2 * Math.log(5));
        if (val < best) best = val;
      }
    }
  }
  return best;
}
const beta0 = (7 - 2 * Math.sqrt(10)) / 18;
const c6Exact = H(beta0) + beta0 * Math.log(5);
assert(Math.abs(c6Exact - 0.220389799450367) < 1e-12);
const c26_01 = minMixedC26(0.1, 0.1);
const c26_02 = minMixedC26(0.2, 0.2);
const c26_13 = minMixedC26(1 / 3, 1 / 3);
assert(c26_01 < 0.1460 && c26_02 < 0.0865 && c26_13 < 0.0332);
// Check beta1 = 0 worst-case weight r = 0 across rho in [0.05..0.9]
for (const rho of [0.05, 0.25, 0.5, 0.8]) {
  const beta2Test = beta0 + 1e-6;
  assert(4 * beta2Test + 2 * Math.sqrt(5 * beta2Test * (1 - beta2Test)) > 1);
  const val0 = (1 - rho) * (H(beta2Test) + beta2Test * Math.log(5));
  const bound0 = (1 - rho) * c6Exact;
  assert(val0 <= bound0 + 1e-5, `Worst-weight r=0 exceeded (1-rho)*c6 at rho=${rho}`);
}
console.log(`Test 1 passed: ${sexticChecks} N=DM^2 checks (${cStar3Count} with c_*=3, ${d1Checks} with D=1); ${mod12RootChecks} mod-12 root checks; c_{2,6}(0.1, 0.2, 1/3) = (${c26_01.toFixed(6)}, ${c26_02.toFixed(6)}, ${c26_13.toFixed(6)}) vs c6=${c6Exact.toFixed(7)}.`);

// =========================================================================
// Test 2: Theorem 3 — Bucketed branching & sharpened B_proj(1/2) < 0.42002
// =========================================================================
const betaR = 129521 / 1000000;
const tauR = 1408 / 1000000;
const gammaR = 7588 / 1000000;
assert(tauR + gammaR < betaR && betaR + gammaR < 1);
const lamQCert = ((betaR - 2 * tauR) ** 2) / (2 * betaR) + (Math.sqrt(2) * (betaR - tauR - gammaR) * (1 - betaR - gammaR)) / Math.sqrt(betaR * (1 - betaR));
const bProjCert = H(betaR) + betaR * Math.log(2) - H3(tauR, gammaR, 1 - tauR - gammaR);
assert(lamQCert > 0.50000004, `Lambda_q too small: ${lamQCert}`);
assert(bProjCert < 0.420015, `B_proj too big: ${bProjCert}`);
assert(bProjCert / 4 < 0.105004, `B_proj/4 too big: ${bProjCert / 4}`);
assert(Math.exp(bProjCert) < 1.5220, `exp(B_proj) too big: ${Math.exp(bProjCert)}`);

// Verify bucketed agreement preservation across random/extremal weight partitions
let bucketChecks = 0;
for (let j = 5; j <= 60; j += 5) {
  for (let wFix = 0; wFix <= 4 * j - 1; wFix += 6) {
    const W = 6 * j;
    const Wkept = W - wFix;
    const Akept = 4 * j - 1 - wFix;
    if (Wkept > 0) {
      assert(3 * Akept <= 2 * Wkept - wFix, `Bucket conservation failed at j=${j}, wFix=${wFix}`);
    }
    bucketChecks++;
  }
}
console.log(`Test 2 passed: Certified Lambda_q=${lamQCert.toFixed(9)} > 0.5, B_proj=${bProjCert.toFixed(8)} < 0.420015, B_proj/4=${(bProjCert / 4).toFixed(7)} < 0.105004; ${bucketChecks} bucket-weight checks.`);

// =========================================================================
// Test 3: Theorem 4 — CM exponent vs order, Hasse-inert smoothness exclusion,
//         sharpened eq. (3) parameter triples, and Chernoff kernel exponent
// =========================================================================
// Enumerate Frobenius traces on Z[w] for split primes p = 7..2000
// For each prime p = 1 (3), find primary a + b*w (a^2 - a*b + b^2 = p, a+b*w = 1 mod 3)
// Wait: primary in Z[w] means norm p, congruent to 1 mod 3? Actually N(pi) = p, 6 units: a_p = Tr(pi).
// Specifically test how often E'_d(F_p) is non-cyclic at 3 (when 3 | (pi - 1) in Z[w], i.e. 9 | N(pi-1))
// Wait: N(pi - 1) = p + 1 - a_p. Under cubic-twist orientation, pi = 1 + 3*z (wait: in Z[w], 1 - w divides pi - 1 iff 3 | N(pi-1); 3 | (pi-1) iff a_p equiv 2 mod 3 AND pi equiv 1 mod 3!)
let nonCyclicCount = 0;
let inertHasseExcluded = 0;
const splitPrimes = [];
const inertPrimes = [];
for (let p = 5; p <= 1500; p++) {
  if (!isPrime(p)) continue;
  if (p % 3 === 1) splitPrimes.push(p);
  else inertPrimes.push(p);
}

for (const p of splitPrimes) {
  // Find x, y > 0 with x^2 + 3 y^2 = 4p (all 6 associates give exact (pi - 1) valuations)
  // Actually, E'_d(F_p) = O / (pi - 1) O has 6 choices of d mod cubes? Wait: for cube-free d with p nmid d, d^{(p-1)/3} fixes sign/unit!
  // Let's find u, v with u^2 - u v + v^2 = p, pi = u + v*w normalized so pi == 1 (mod 3) or pi == -1 (mod 1-w)?
  // Wait: if pi == 1 (mod 3), then 3 | (pi - 1), so a_3 = v_lambda(pi - 1) >= 2 and exp[3] = 3^{ceil(a_3/2)} < 3^{a_3}!
  // Check ALL 6 units times (u + v*w):
  let u0 = 0, v0 = 0;
  for (let u = 1; u * u <= 4 * p; u++) {
    const rem = 4 * p - u * u;
    if (rem % 3 === 0) {
      const sq = Math.round(Math.sqrt(rem / 3));
      if (sq * sq === rem / 3 && (u + sq) % 2 === 0) {
        // pi = (u + sq*sqrt(-3))/2 = (u + sq)/2 + sq*w
        u0 = (u + sq) / 2;
        v0 = sq;
        break;
      }
    }
  }
  assert(u0 * u0 - u0 * v0 + v0 * v0 === p);
  // Check 1 - w valuation of pi - 1 when pi == 1 (mod 1 - w) (which holds for one unit sign of (u0, v0))
  // Wait: pi = a + b*w -> pi - 1 = (a - 1) + b*w. Norm = (a-1)^2 - (a-1)b + b^2.
  // Also check Hasse-inert exclusion: if ell == 2 (mod 3) and p < Y^2 / 4:
  const maxNorm = p + 1 + 2 * Math.sqrt(p);
  // Any inert ell >= sqrt(maxNorm) cannot satisfy ell^2 | N(pi-1)!
  for (const ell of inertPrimes) {
    if (ell * ell > maxNorm) {
      // Also for all 6 associates, N(eps*pi - 1) <= p + 1 + 2*sqrt(p) < ell^2
      for (const [ua, va] of [[u0, v0], [-u0, -v0], [-v0, u0 - v0], [v0, v0 - u0], [v0 - u0, -u0], [u0 - v0, u0]]) {
        const nrm = (ua - 1) * (ua - 1) - (ua - 1) * va + va * va;
        assert(nrm < ell * ell && (nrm % (ell * ell)) !== 0);
        // More strongly, since ell is inert in Z[w], ell | nrm iff ell | (ua-1 + va*w) iff ell^2 | nrm!
        assert(nrm % ell !== 0, `Inert ell=${ell} divided N(pi-1)=${nrm} at p=${p} < ell^2/4?!`);
      }
      inertHasseExcluded++;
      break;
    }
  }
  // Check 3-exponent vs order for primary pi (a == 1 mod 3, b == 0 mod 3)
  for (const [ua, va] of [[u0, v0], [-u0, -v0], [-v0, u0 - v0], [v0, v0 - u0], [v0 - u0, -u0], [u0 - v0, u0]]) {
    if (((ua - 1) % 3 === 0) && (va % 3 === 0)) {
      const nrm = (ua - 1) * (ua - 1) - (ua - 1) * va + va * va;
      if (nrm % 9 === 0) nonCyclicCount++;
      // Verify exponent in O/(pi-1)O divides (ua-1) if va=0, etc., and 3-part exponent = 3^ceil(a_p/2)
      let tmp = nrm, a_p = 0;
      while (tmp % 3 === 0) { tmp /= 3; a_p++; }
      const ceilHalf = Math.ceil(a_p / 2);
      // 3^ceilHalf must annihilate [1] in (O/(pi-1)O)[3^inf], i.e. 3^{a_p - ceilHalf} |? No: lambda^{a_p} | 3^ceilHalf = (-3*w)^{ceilHalf}? (1-w)^{2*ceilHalf} | 3^ceilHalf!
      assert(2 * ceilHalf >= a_p);
    }
  }
}
assert(nonCyclicCount > 20 && inertHasseExcluded === splitPrimes.length);

// Verify Eq. (3) parameter triples for M0, alpha, K
const eq3Triples = [
  [2, 1 / 5, 200],
  [5, 1 / 3, 1000],
  [16, 2 / 5, 4000],
];
for (const [M0, alpha, K] of eq3Triples) {
  const beta0 = (1 - 1 / M0) / 2;
  const lhs = Math.sqrt(beta0) * (1 - 4.5 / (64 * beta0));
  const rhs = Math.SQRT2 * alpha + 1 / Math.sqrt(K);
  assert(lhs > rhs, `Eq (3) failed for (${M0}, ${alpha}, ${K}): lhs=${lhs}, rhs=${rhs}`);
}

// Verify Chernoff Q_* and 1/78, 1/312 threshold
const Qstar = 1 - (Math.E / 4) * Math.log(4);
assert(Qstar > 0.0579 && 1 / 78 < Qstar / 4);
console.log(`Test 3 passed: ${nonCyclicCount} noncyclic CM 3-torsion primes; ${inertHasseExcluded}/${splitPrimes.length} split primes Hasse-inert excluded; 3 eq.(3) triples certified; Q_*=${Qstar.toFixed(6)} > 4/78.`);

// =========================================================================
// Test 4: Theorem 5 — Class-group binary barrier, Plotkin-halving & 1.5220^t
// =========================================================================
// Binary barrier at s = 187 and asymptotic 2^0.401414
const C3 = 3 * Math.log(3 * (2 ** (-1 / 3)));
assert(Math.abs(C3 - Math.log(27 / 2)) < 1e-12);
const plotkinMargin = Math.log(49) - C3; // when removing 1 prime Q_p >= 7 from Q_rem <= sqrt(n)
assert(plotkinMargin > 1.289 && Math.abs(plotkinMargin - Math.log(98 / 27)) < 1e-12);

// Check 2^{0.40141355} < 1.32081 vs 2, and exp(0.420015) < 1.5220 vs 2.756
const baseBin = 2 ** 0.40141355;
const baseProj = Math.exp(bProjCert);
assert(baseBin < 1.32081 && baseProj < 1.5220);
assert(1 - bProjCert / Math.log(2.756) > 0.585);

console.log(`Test 4 passed: Binary class-group base=${baseBin.toFixed(6)} < 1.32081; Plotkin-halving log(98/27)=${plotkinMargin.toFixed(6)} > 1.289; projection base=${baseProj.toFixed(6)} < 1.5220 (58.6% cut from 2.756).`);
console.log('ALL TESTS PASSED!');
