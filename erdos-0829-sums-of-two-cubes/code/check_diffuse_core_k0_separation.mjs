// Exact BigInt and Eisenstein-integer verification script for:
// 1. H_norm d-independent doubling height & clean k - k_0 (q > 1) vs k_0 = P_d(1) separation
// 2. Eisenstein 1/3 : 2/3 splitting rigidity, prime-power exclusion < d^(2/3), and injective A_i, B_i
// 3. Zero-external-prime 3-term Eisenstein S-unit cube equation & reduced surface 3 u Delta^2 = 4 d B^3 - u^3 A^6
// 4. Asymmetric prime-overlap lemma & signed Q_i-Gram Welch correlation bound
// 5. Projective chord addition P_i +/- P_j on F_d and formal-group multiple valuation

import assert from 'node:assert/strict';

function absBig(x) { return x < 0n ? -x : x; }
function gcdBig(a, b) {
  a = absBig(a); b = absBig(b);
  while (b !== 0n) { const t = a % b; a = b; b = t; }
  return a;
}
function maxBig(a, b) { return a >= b ? a : b; }
function logBig(n) {
  assert(n > 0n);
  const s = n.toString(16);
  const bits = s.length * 4;
  const shift = Math.max(0, bits - 52);
  const top = Number(n >> BigInt(shift));
  return Math.log(top) + shift * Math.LN2;
}

function factorSmall(n) {
  const res = new Map();
  if (n <= 9007199254740991n) {
    let x = Math.abs(Number(n));
    for (let p = 2; p * p <= x; p += (p === 2 ? 1 : 2)) {
      if (x % p === 0) {
        let e = 0;
        while (x % p === 0) { x /= p; e++; }
        res.set(BigInt(p), e);
      }
    }
    if (x > 1) res.set(BigInt(x), (res.get(BigInt(x)) || 0) + 1);
    return res;
  }
  let x = absBig(n);
  for (let p = 2n; p * p <= x; p += (p === 2n ? 1n : 2n)) {
    if (x % p === 0n) {
      let e = 0;
      while (x % p === 0n) { x /= p; e++; }
      res.set(p, e);
    }
  }
  if (x > 1n) res.set(x, (res.get(x) || 0) + 1);
  return res;
}

function isCubefree(d) {
  for (const [, e] of factorSmall(d)) if (e >= 3) return false;
  return true;
}

// Doubling map Psi(A/B) = - B (2A+B)^3 / (A (A+2B)^3) for u = a^3/b^3
function doubleU(A, B) {
  let num = -B * (2n * A + B) ** 3n;
  let den = A * (A + 2n * B) ** 3n;
  const g = gcdBig(num, den);
  return { A: num / g, B: den / g, gcd: g };
}

function hNorm(a, b, rounds = 6) {
  let A = a ** 3n;
  let B = b ** 3n;
  const g0 = gcdBig(A, B);
  A /= g0; B /= g0;
  for (let j = 0; j < rounds; j++) {
    const next = doubleU(A, B);
    A = next.A; B = next.B;
  }
  const M = maxBig(absBig(A), absBig(B));
  return logBig(M) / (4 ** rounds);
}

// Projective addition P + Q on F_d: X^3 + Y^3 = d Z^3
function addFd(P, Q, d) {
  const [a1, b1, q1] = P;
  const [a2, b2, q2] = Q;
  if (a1 === a2 && b1 === b2 && q1 === q2) {
    // Tangent doubling: -2P has (X:Y) = (a(a^3+2b^3) : -b(2a^3+b^3)), wait:
    // Wait: let's use exact tangent: a^2 X + b^2 Y = d q^2 Z
    const Xneg = -a1 * (a1 ** 3n + 2n * b1 ** 3n);
    const Yneg = b1 * (2n * a1 ** 3n + b1 ** 3n);
    //Wait: check Xneg^3 + Yneg^3 = ... easier: a^2 X + b^2 Y = d q^2 Z
    const X2 = Yneg, Y2 = Xneg; // swap to negate -2P -> 2P
    const Z2_num = a1 * a1 * Xneg + b1 * b1 * Yneg;
    // Actually Z(-2P) = (a1^2 Xneg + b1^2 Yneg)/(d q1^2); Z(2P) = Z(-2P)
    const numX = X2 * d * q1 * q1;
    const numY = Y2 * d * q1 * q1;
    const numZ = Z2_num;
    const g = gcdBig(gcdBig(numX, numY), numZ);
    let x = numX / g, y = numY / g, z = numZ / g;
    if (z < 0n) { x = -x; y = -y; z = -z; }
    assert.equal(x ** 3n + y ** 3n, d * z ** 3n);
    return [x, y, z];
  }
  if (a1 === b2 && b1 === a2 && q1 === q2) return [1n, -1n, 0n];
  const lam = a1 * a2 * a2 + b1 * b2 * b2 - d * q1 * q2 * q2;
  const mu = -(a1 * a1 * a2 + b1 * b1 * b2 - d * q1 * q1 * q2);
  // 2nd + 3rd intersection point -(P+Q) = (a1*lam + a2*mu, b1*lam + b2*mu, q1*lam + q2*mu)
  // Swap X <-> Y to get P + Q
  const X = b1 * lam + b2 * mu;
  const Y = a1 * lam + a2 * mu;
  const Z = q1 * lam + q2 * mu;
  const g = gcdBig(gcdBig(X, Y), Z);
  let x = X / g, y = Y / g, z = Z / g;
  if (z < 0n) { x = -x; y = -y; z = -z; }
  assert.equal(x ** 3n + y ** 3n, d * z ** 3n);
  return [x, y, z];
}
function negFd([a, b, q]) { return [b, a, q]; }

// Eisenstein integer Z[w] represented as c0 + c1 * w, w^2 + w + 1 = 0
function eisAdd([a0, a1], [b0, b1]) { return [a0 + b0, a1 + b1]; }
function eisSub([a0, a1], [b0, b1]) { return [a0 - b0, a1 - b1]; }
function eisMul([a0, a1], [b0, b1]) {
  // (a0 + a1 w)(b0 + b1 w) = a0 b0 + (a0 b1 + a1 b0) w + a1 b1 (-1 - w)
  return [a0 * b0 - a1 * b1, a0 * b1 + a1 * b0 - a1 * b1];
}
function eisConj([a0, a1]) {
  // conj(w) = w^2 = -1 - w => a0 + a1(-1-w) = (a0 - a1) + (-a1) w
  return [a0 - a1, -a1];
}
function eisNorm([a0, a1]) { return a0 * a0 - a0 * a1 + a1 * a1; }
function eisPow(z, e) {
  let res = [1n, 0n];
  for (let i = 0; i < e; i++) res = eisMul(res, z);
  return res;
}
function eisDivExact(a, b) {
  // a / b assuming b | a in Z[w]
  const nb = eisNorm(b);
  const num = eisMul(a, eisConj(b));
  assert.equal(num[0] % nb, 0n);
  assert.equal(num[1] % nb, 0n);
  return [num[0] / nb, num[1] / nb];
}
function eisRem(a, b) {
  const nb = eisNorm(b);
  const [n0, n1] = eisMul(a, eisConj(b));
  // Round n0/nb and n1/nb to nearest integer
  const roundDiv = (num, den) => {
    const neg = (num < 0n) !== (den < 0n);
    const an = absBig(num), ad = absBig(den);
    let q = (an + ad / 2n) / ad;
    return neg ? -q : q;
  };
  const q = [roundDiv(n0, nb), roundDiv(n1, nb)];
  return eisSub(a, eisMul(q, b));
}
function eisGcd(a, b) {
  while (b[0] !== 0n || b[1] !== 0n) {
    const r = eisRem(a, b);
    a = b; b = r;
  }
  return a;
}

// Find a primary/split Eisenstein prime above p = 1 mod 3
function splitPrimeEis(p) {
  if (p === 3n) return [1n, -1n];
  assert.equal(p % 3n, 1n);
  // Find x with x^2 + x + 1 = 0 mod p by simple search/power
  const pn = Number(p);
  let r = -1n;
  for (let t = 2n; t < p; t++) {
    // compute t^((p-1)/3) mod p
    let base = t, exp = (p - 1n) / 3n, res = 1n;
    while (exp > 0n) {
      if (exp & 1n) res = (res * base) % p;
      base = (base * base) % p;
      exp >>= 1n;
    }
    if (res !== 1n) { r = res; break; }
  }
  assert(r !== -1n);
  const g = eisGcd([p, 0n], [r, -1n]); // gcd(p, r - w) where w - r = 0 mod p? r^2+r+1 = 0 mod p => (r - w) | p
  assert.equal(eisNorm(g), p);
  return g;
}

// ---------- CHECK 1: Doubling Map & H_norm Bounds ----------
console.log('--- Check 1: Doubling Map & H_norm Universal Enclosure ---');
let maxUnitRatio = 0, minUnitRatio = Infinity;
for (let A = -40n; A <= 40n; A++) {
  for (let B = -40n; B <= 40n; B++) {
    if (A === 0n && B === 0n) continue;
    if (gcdBig(A, B) !== 1n) continue;
    const M = maxBig(absBig(A), absBig(B));
    const num = -B * (2n * A + B) ** 3n;
    const den = A * (A + 2n * B) ** 3n;
    const g = gcdBig(num, den);
    assert(27n % g === 0n, `gcd ${g} does not divide 27 for (${A},${B})`);
    const Mnext = maxBig(absBig(num), absBig(den));
    const ratio = Number(Mnext) / Number(M ** 4n);
    assert(ratio >= 1 / 8 - 1e-12 && ratio <= 27 + 1e-12, `ratio ${ratio} out of [1/8, 27]`);
    if (ratio < minUnitRatio) minUnitRatio = ratio;
    if (ratio > maxUnitRatio) maxUnitRatio = ratio;
  }
}
console.log(`Exhaustive |A|,|B|<=40 coprime check: gcd|27 holds, ratio in [${minUnitRatio.toFixed(4)}, ${maxUnitRatio.toFixed(4)}] subset [0.1250, 27.0000].`);

// Gather primitive positive solutions a^3 + b^3 = d q^3 across cubefree d
const solutionsByD = new Map();
const MAX_B = 140;
for (let a = 1; a <= MAX_B; a++) {
  for (let b = a; b <= MAX_B; b++) {
    const ba = BigInt(a), bb = BigInt(b);
    if (gcdBig(ba, bb) !== 1n) continue;
    const sum = ba ** 3n + bb ** 3n;
    const fac = factorSmall(sum);
    let d = 1n, q = 1n;
    for (const [p, e] of fac.entries()) {
      const e3 = Math.floor(e / 3);
      const rem = e % 3;
      if (rem > 0) d *= p ** BigInt(rem);
      if (e3 > 0) q *= p ** BigInt(e3);
    }
    if (!solutionsByD.has(d)) solutionsByD.set(d, []);
    solutionsByD.get(d).push([ba, bb, q]);
  }
}

// Verify H_norm enclosure and k - k0 gap on all found solutions and signed multiples
let maxErrLow = -Infinity, maxErrHigh = -Infinity, totalPtsChecked = 0;
let twistsWithBoth = 0;
for (const [d, pts] of solutionsByD.entries()) {
  const q1Pts = pts.filter(([, , q]) => q === 1n);
  const q4Pts = pts.filter(([, , q]) => q >= 4n);
  for (const [a, b, q] of pts) {
    const hn = hNorm(a, b, 4);
    const ldq = logBig(d * q ** 3n);
    const diff = hn - ldq;
    assert(diff >= -Math.log(12) - 0.02 && diff <= Math.log(3) + 0.02,
      `H_norm enclosure failed for d=${d}, (${a},${b},${q}): diff=${diff}`);
    maxErrLow = Math.max(maxErrLow, -diff);
    maxErrHigh = Math.max(maxErrHigh, diff);
    totalPtsChecked++;

    // Also test non-torsion signed chord differences/doublings when d >= 3
    if (d >= 3n) {
      const P2 = addFd([a, b, q], [a, b, q], d);
      const hn2 = hNorm(P2[0], P2[1], 3);
      const ldq2 = logBig(d * P2[2] ** 3n);
      assert(hn2 >= ldq2 - Math.log(48) - 0.05,
        `Signed H_norm lower bound failed for 2P at d=${d}, P2=${P2}`);
      // Check additivity: H_norm(2P) == 4 * H_norm(P)
      assert(Math.abs(hn2 - 4 * hn) < 0.05, `Doubling scaling mismatch: ${hn2} vs ${4 * hn}`);
    }
  }
  if (q1Pts.length > 0 && q4Pts.length > 0) {
    const maxQ1 = Math.max(...q1Pts.map(([a, b]) => hNorm(a, b, 4)));
    const minQ4 = Math.min(...q4Pts.map(([a, b]) => hNorm(a, b, 4)));
    assert(minQ4 > maxQ1, `Height gap failed for d=${d}: minQ4=${minQ4} <= maxQ1=${maxQ1}`);
    twistsWithBoth++;
  }
}
console.log(`Checked ${totalPtsChecked} primitive positive points: H_norm - log(dq^3) in [-${maxErrLow.toFixed(4)}, +${maxErrHigh.toFixed(4)}] subset [-${Math.log(12).toFixed(4)}, +${Math.log(3).toFixed(4)}].`);
console.log(`Strict q=1 vs q>=4 H_norm height gap verified on ${twistsWithBoth} multi-denominator twists.`);

// ---------- CHECK 2 & 3: Eisenstein 1/3:2/3 Rigidity, Prime-Power Exclusion, & 3-Term Cube Descent ----------
console.log('--- Check 2 & 3: 1/3:2/3 Split Rigidity, Prime-Power Bound, & Eisenstein S-Unit Descent ---');
let primePowerChecked = 0;
let maxPpRatio = 0;
let eisChecked = 0;
for (const [d, pts] of solutionsByD.entries()) {
  for (const [a, b, q] of pts) {
    const s = a + b;
    const Q = a * a - a * b + b * b;
    assert.equal(s * Q, d * q ** 3n);
    const gSQ = gcdBig(s, Q);
    assert(gSQ === 1n || gSQ === 3n);

    // Decompose q = A * B
    const qFac = factorSmall(q);
    let A = 1n, B = 1n;
    for (const [p, e] of qFac.entries()) {
      if (p === 3n || s % p === 0n) {
        A *= p ** BigInt(e);
      } else {
        assert.equal(p % 3n, 1n);
        assert.equal(Q % p, 0n);
        B *= p ** BigInt(e);
      }
    }
    assert.equal(A * B, q);
    assert.equal(gcdBig(A, B), 1n);
    assert.equal((3n * s) % (A ** 3n), 0n);
    assert.equal(Q % (B ** 3n), 0n);
    const uHat = (3n * s) / (A ** 3n);
    const vHat = Q / (B ** 3n);
    assert.equal(uHat * vHat, 3n * d);

    // Check reduced surface: 27 uHat (b-a)^2 = 108 d B^3 - uHat^3 A^6
    const Delta = b - a;
    assert.equal(27n * uHat * Delta * Delta, 108n * d * B ** 3n - (uHat ** 3n) * (A ** 6n));

    // Check 1/3 : 2/3 logarithmic balance & universal A, B lower bounds
    if (B > 0n && A > 0n) {
      const shift = Math.log(Number(B)) - 2 * Math.log(Number(A)) - Math.log(Number(uHat) / (3 * (Number(d) ** (1 / 3))));
      assert(shift > -Math.log(4) / 3 - 1e-9 && shift < 1e-9, `Balance failed for (${a},${b},${q}): ${shift}`);
      assert(Number(A) > Number(q) ** (1 / 3) / (Number(d) ** (2 / 9)) - 1e-9);
      assert(Number(B) > Number(q) ** (2 / 3) / ((108 * Number(d)) ** (1 / 9)) - 1e-9);
    }

    // Check prime-power exclusion < d^(2/3)
    if (qFac.size === 1 && q > 1n) {
      primePowerChecked++;
      const bound = Number(d) ** (2 / 3);
      assert(Number(q) < bound, `Prime power q=${q} >= d^(2/3)=${bound} for d=${d}, (${a},${b},${q})`);
      maxPpRatio = Math.max(maxPpRatio, Number(q) / bound);
    }

    // Eisenstein factorization a + w b = nu * beta^3
    const z = [a, b];
    let beta = [1n, 0n];
    for (const [p, e] of factorSmall(B).entries()) {
      const pi = splitPrimeEis(p);
      const piBar = eisConj(pi);
      // Check which of pi or piBar divides z = a + w b
      const rem1 = eisRem(z, pi);
      const chosen = (rem1[0] === 0n && rem1[1] === 0n) ? pi : piBar;
      assert.equal(eisRem(z, chosen)[0], 0n);
      assert.equal(eisRem(z, chosen)[1], 0n);
      beta = eisMul(beta, eisPow(chosen, e));
    }
    assert.equal(eisNorm(beta), B);
    const beta3 = eisPow(beta, 3);
    const nu = eisDivExact(z, beta3);
    assert.equal(eisNorm(nu), vHat);
    // lambda = -w * nu => 3*lam*beta^3 + 3*conj(lam*beta^3) = uHat * A^3
    const lam = eisMul([0n, -1n], nu);
    const lhs = eisAdd(eisMul(lam, beta3), eisMul(eisConj(lam), eisConj(beta3)));
    assert.equal(lhs[1], 0n);
    assert.equal(3n * lhs[0], uHat * A ** 3n);
    // Check archimedean bound: Re((3*lam/uHat)(beta/A)^3) = 1/2, Norm in (1/4, 1)
    const normFrac = Number(9n * eisNorm(lam) * eisNorm(beta3)) / Number((uHat * A ** 3n) ** 2n);
    assert(normFrac > 0.25 - 1e-12 && normFrac <= 1 + 1e-12);
    eisChecked++;
  }
}
console.log(`Verified ${eisChecked} Eisenstein S-unit descents lam*beta^3 + conj(lam*beta^3) = u*A^3 and reduced surfaces.`);
console.log(`Verified ${primePowerChecked} prime-power solutions q=p^a > 1: ALL satisfy q < d^(2/3), max ratio q/d^(2/3) = ${maxPpRatio.toFixed(4)} (tight at d=20, q=7!).`);

// ---------- CHECK 4: Asymmetric Prime-Overlap Lemma & Signed Q_i-Gram Welch Correlation ----------
console.log('--- Check 4: Asymmetric Prime-Overlap Lemma & Q_i-Gram Correlation ---');
function checkOverlap(q1, q2) {
  const f1 = factorSmall(q1);
  const f2 = factorSmall(q2);
  let sumSqrt = 0;
  for (const [p, a1] of f1.entries()) {
    const a2 = f2.get(p) || 0;
    if (a2 > 0) sumSqrt += Math.sqrt(a1 * a2) * Math.log(Number(p));
  }
  const g = gcdBig(q1, q2);
  const rhs = (Math.sqrt(logBig(q1)) + Math.sqrt(logBig(q2))) * Math.sqrt(g > 1n ? logBig(g) : 0);
  assert(sumSqrt <= rhs + 1e-12, `Overlap bound failed: ${sumSqrt} > ${rhs}`);
  return { sumSqrt, rhs };
}
// Extremal skewed pairs: 2^50 * 3^2 and 2^2 * 3^40, etc.
const skew1 = checkOverlap(2n ** 50n * 7n ** 2n, 2n ** 2n * 7n ** 30n * 13n ** 15n);
const skew2 = checkOverlap(19n ** 20n * 37n ** 1n, 19n ** 1n * 37n ** 20n * 61n ** 5n);
console.log(`Skewed prime-power overlap checks: ${skew1.sumSqrt.toFixed(3)} <= ${skew1.rhs.toFixed(3)}, ${skew2.sumSqrt.toFixed(3)} <= ${skew2.rhs.toFixed(3)}.`);

// Actual pair on multi-denominator twist (e.g. d = 1729 or largest multi-point twist found)
let bestD = null, bestPts = [];
for (const [d, pts] of solutionsByD.entries()) {
  if (pts.filter(([, , q]) => q > 1n).length > bestPts.length) {
    bestPts = pts.filter(([, , q]) => q > 1n);
    bestD = d;
  }
}
console.log(`Found multi-denominator twist d=${bestD} with ${bestPts.length} q>1 primitive points (max q=${bestPts[bestPts.length - 1][2]}).`);
for (let i = 0; i < bestPts.length; i++) {
  for (let j = i + 1; j < bestPts.length; j++) {
    checkOverlap(bestPts[i][2], bestPts[j][2]);
  }
}

// ---------- CHECK 5: Formal-Group & Saturation Check on F_d (specifically F_7, F_9, F_19, F_20, F_1729) ----------
console.log('--- Check 5: Projective Chord Addition & Multiple Valuation Preservation ---');
const testTwists = [9n, 19n, 20n, 1729n];
for (const d of testTwists) {
  const pts = solutionsByD.get(d);
  if (!pts || pts.length < 1) continue;
  const P = pts[0];
  const P2 = addFd(P, P, d);
  const P3 = addFd(P2, P, d);
  assert(Math.abs(hNorm(P3[0], P3[1], 3) - 9 * hNorm(P[0], P[1], 4)) < 0.1);
  // Check formal-group denominator divisibility: q(P) | q(2P) up to primes of 6d, and for odd p \nmid 6d, v_p(q(2P)) = v_p(q(P))
  for (const [p, e] of factorSmall(P[2]).entries()) {
    if (p > 3n && d % p !== 0n) {
      const f2 = factorSmall(P2[2]).get(p) || 0;
      const f3 = factorSmall(P3[2]).get(p) || 0;
      assert.equal(f2, e, `v_p(q(2P)) mismatch at p=${p}, d=${d}`);
      assert.equal(f3, e);
    }
  }
}
console.log('ALL DIFFUSE-CORE & K0-SEPARATION CHECKS PASSED.');
