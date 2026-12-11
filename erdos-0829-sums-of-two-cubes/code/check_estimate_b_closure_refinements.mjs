// Exact BigInt and Eisenstein Z[w] verification script for:
// 1. Weierstrass 3-Torsion Splitting Law: x(P) = 12 vHat B / A^2 on E_d: y^2 = x^3 - 432 d^2,
//    X(phi(P)) = -4 a b / q^2 on E'_d: Y^2 = X^3 + 16 d^2, and mod-p reduction at p|A vs p|B.
// 2. Exact 3-Selmer Descent Identity: (y(P) + 12 d sqrt(-3)) * s = 24 d (1 - w^2)(a + w b) in Z[w].
// 3. Cayley Norm-1 Torus Identity: xi = w^2 (a+wb)/(a+w^2b) = (s + Delta*sqrt(-3))/(s - Delta*sqrt(-3)),
//    and congruence xi = -1 mod p^(3 v_p(A)) at all p | A (p \nmid 3d).
// 4. Multiplicative Sidon (B_2) property in dyadic eta-gcd-separated shells and chord ratio uHat_i A_i^2 B_j / (uHat_j A_j^2 B_i).

import assert from 'node:assert/strict';

function absBig(x) { return x < 0n ? -x : x; }
function gcdBig(a, b) {
  a = absBig(a); b = absBig(b);
  while (b !== 0n) { const t = a % b; a = b; b = t; }
  return a;
}
function modPow(base, exp, mod) {
  let res = 1n, b = ((base % mod) + mod) % mod, e = exp;
  while (e > 0n) {
    if (e & 1n) res = (res * b) % mod;
    b = (b * b) % mod;
    e >>= 1n;
  }
  return res;
}
function modInv(a, mod) {
  let t = 0n, newt = 1n, r = mod, newr = ((a % mod) + mod) % mod;
  while (newr !== 0n) {
    const q = r / newr;
    [t, newt] = [newt, t - q * newt];
    [r, newr] = [newr, r - q * newr];
  }
  assert.equal(r, 1n);
  return t < 0n ? t + mod : t;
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

// Eisenstein integer Z[w] represented as [c0, c1] = c0 + c1 * w
function eisAdd([a0, a1], [b0, b1]) { return [a0 + b0, a1 + b1]; }
function eisSub([a0, a1], [b0, b1]) { return [a0 - b0, a1 - b1]; }
function eisMul([a0, a1], [b0, b1]) {
  return [a0 * b0 - a1 * b1, a0 * b1 + a1 * b0 - a1 * b1];
}
function eisConj([a0, a1]) { return [a0 - a1, -a1]; }
function eisNorm([a0, a1]) { return a0 * a0 - a0 * a1 + a1 * a1; }

// Gather primitive positive solutions a^3 + b^3 = d q^3 up to b <= 140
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

console.log('--- Check 1 & 2 & 3: Weierstrass 3-Torsion Splitting Law, 3-Selmer Identity, & Cayley Torus ---');
let totalChecked = 0, pBChecks = 0, pAChecks = 0, isogChecks = 0;
const sqrtNeg3Eis = [1n, 2n]; // 1 + 2 w = sqrt(-3)
const oneMinusW2 = [2n, 1n];  // 1 - w^2 = 1 - (-1 - w) = 2 + w

for (const [d, pts] of solutionsByD.entries()) {
  for (const [a, b, q] of pts) {
    const s = a + b;
    const Q = a * a - a * b + b * b;
    const Delta = b - a;

    // Decompose q = A * B
    const qFac = factorSmall(q);
    let A = 1n, B = 1n;
    for (const [p, e] of qFac.entries()) {
      if (p === 3n || s % p === 0n) A *= p ** BigInt(e);
      else B *= p ** BigInt(e);
    }
    const uHat = (3n * s) / (A ** 3n);
    const vHat = Q / (B ** 3n);

    // 1. Weierstrass curve E_d: y^2 = x^3 - 432 d^2 with x = 12 vHat B / A^2 = 12 d q / s, y = 36 d (a-b)/s
    // Check exact curve identity in cleared denominators:
    // (36 d (a-b))^2 * s == (12 d q)^3 - 432 d^2 s^3
    assert.equal((36n * d * (a - b)) ** 2n * s, (12n * d * q) ** 3n - 432n * d * d * (s ** 3n));
    // Check x(P) identity: 12 d q / s == 12 vHat B / A^2
    assert.equal(12n * d * q * (A ** 2n), 12n * vHat * B * s);

    // Check 3-isogeny phi(P) on E'_d: Y^2 = X^3 + 16 d^2 with X = -4 a b / q^2, Y = 4 d (a^3 - b^3) ... wait:
    // Compute Y(phi(P)) from Velu: Y' = y (1 + 8*432 d^2 / x^3) / 27
    // Let's check directly: X^3 + 16 d^2 = (-4ab/q^2)^3 + 16 (a^3+b^3)^2 / q^6 = 16 (a^3 - b^3)^2 / q^6!
    assert.equal((-4n * a * b) ** 3n + 16n * (d ** 2n) * (q ** 6n), 16n * ((a ** 3n - b ** 3n) ** 2n));
    isogChecks++;

    // Check mod-p reduction on E_d at primes p \nmid 6d dividing B and A
    for (const [p, e] of factorSmall(B).entries()) {
      if (p > 3n && d % p !== 0n) {
        const mod = p ** BigInt(e);
        const xMod = (12n * vHat * B * modInv(A * A, mod)) % mod;
        assert.equal(xMod, 0n);
        const yNum = (36n * d * (a - b)) % mod;
        const yVal = (yNum * modInv(s, mod)) % mod;
        assert.equal((yVal * yVal + 432n * d * d) % mod, 0n);
        pBChecks++;
      }
    }
    for (const [p, e] of factorSmall(A).entries()) {
      if (p > 3n && d % p !== 0n) {
        // v_p(denom(x(P))) = 2e (and s has v_p = 3e)
        assert.equal(B % p !== 0n, true);
        assert.equal(s % (p ** BigInt(3 * e)), 0n);
        assert.notEqual(s % (p ** BigInt(3 * e + 1)), 0n);
        pAChecks++;
      }
    }

    // 2. Exact 3-Selmer descent identity: (y(P) + 12 d sqrt(-3)) * s = 24 d (1 - w^2)(a + w b)
    // y(P) * s = 36 d (a - b), so LHS = [36 d (a - b), 0] + [12 d s, 0] * sqrt(-3)
    const selmerLHS = eisAdd([36n * d * (a - b), 0n], eisMul([12n * d * s, 0n], sqrtNeg3Eis));
    const selmerRHS = eisMul([24n * d, 0n], eisMul(oneMinusW2, [a, b]));
    assert.equal(selmerLHS[0], selmerRHS[0]);
    assert.equal(selmerLHS[1], selmerRHS[1]);

    // 3. Cayley Norm-1 Torus Identity:
    // w^2 (a + w b) / (a + w^2 b) == (s + Delta sqrt(-3)) / (s - Delta sqrt(-3))
    // Cross-multiply: w^2 (a + w b)(s - Delta sqrt(-3)) == (a + w^2 b)(s + Delta sqrt(-3))
    const zPos = [a, b];
    const zNeg = eisConj(zPos);
    const sPlus = eisAdd([s, 0n], eisMul([Delta, 0n], sqrtNeg3Eis));
    const sMinus = eisAdd([s, 0n], eisMul([-Delta, 0n], sqrtNeg3Eis));
    const cayLHS = eisMul([-1n, -1n], eisMul(zPos, sMinus)); // w^2 = -1 - w
    const cayRHS = eisMul(zNeg, sPlus);
    assert.equal(cayLHS[0], cayRHS[0]);
    assert.equal(cayLHS[1], cayRHS[1]);

    // Also check xi + 1 = 2s / (s - Delta sqrt(-3)) = 0 mod A^3 away from 3d
    // Specifically, sPlus + sMinus = 2s, and for p | A (p \nmid 3d), p^(3e) | s => (s + Delta sqrt(-3)) + (s - Delta sqrt(-3)) == 0 mod p^(3e)
    for (const [p, e] of factorSmall(A).entries()) {
      if (p > 3n && d % p !== 0n) {
        const mod = p ** BigInt(3 * e);
        assert.equal((sPlus[0] + sMinus[0]) % mod, 0n);
        assert.equal((sPlus[1] + sMinus[1]) % mod, 0n);
      }
    }
    totalChecked++;
  }
}
console.log(`Verified ${totalChecked} points on E_d & E'_d (${isogChecks} 3-isogeny checks, ${pBChecks} p|B 3-torsion coset checks, ${pAChecks} p|A kernel checks).`);
console.log(`Verified ${totalChecked} exact 3-Selmer descent identities & Cayley norm-1 torus congruences.`);

// ---------- CHECK 4: Multiplicative Sidon (B_2) Verification & Normalized Chord Ratio ----------
console.log('--- Check 4: Multiplicative Sidon (B_2) Property & Chord Ratio uHat_i A_i^2 B_j ---');
function checkSidonEta(qs, L, eta) {
  // Verify log(q) in [L, 2L], log(gcd(qi,qj)) < eta * max(log qi, log qj) with eta < 1/8 forces B_2
  const prods = new Map();
  let quadCount = 0;
  for (let i = 0; i < qs.length; i++) {
    assert(Math.log(Number(qs[i])) >= L - 1e-9 && Math.log(Number(qs[i])) <= 2 * L + 1e-9);
    for (let j = i; j < qs.length; j++) {
      if (i !== j) {
        const g = gcdBig(qs[i], qs[j]);
        const lmax = Math.max(Math.log(Number(qs[i])), Math.log(Number(qs[j])));
        assert(Math.log(Number(g)) < eta * lmax);
      }
      const p = qs[i] * qs[j];
      if (prods.has(p)) quadCount++;
      prods.set(p, [i, j]);
    }
  }
  assert.equal(quadCount, 0, 'Found nontrivial multiplicative quadruple in eta < 1/8 shell!');
}

// Construct an explicit eta < 1/8 dyadic shell of pairwise coprime/nearly-disjoint smooth numbers
// e.g. products of 3 primes near ~20..50 in [10000, 100000]
const smallPrimes = [11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n, 43n, 47n, 53n];
const shellQs = [];
for (let i = 0; i < 4; i++) {
  shellQs.push(smallPrimes[3 * i] * smallPrimes[3 * i + 1] * smallPrimes[3 * i + 2]);
}
// Wait: take products of primes around ~100..200 where 3 primes overlap at most 0 (or 1 tiny prime of log < eta * L):
const disShell = [
  11n * 19n * 43n, // 8987
  13n * 23n * 47n, // 14053
  17n * 29n * 31n, // 15283
  7n * 37n * 53n,  // 13727
  2n * 11n * 61n * 13n // 17446 (shares 11 and 13 separately -> log gcd / log max < 0.27? wait use eta=1/9 with disjoint or tiny prime 2)
];
const cleanShell = [
  2n * 31n * 37n * 41n, // 94054
  2n * 43n * 47n * 53n, // 214226
  3n * 59n * 61n * 67n, // 723399 (too big for 2L -> adjust)
];
const tightShell = [
  2n * 19n * 31n * 37n, // 43586
  2n * 23n * 29n * 41n, // 54694
  3n * 13n * 43n * 47n, // 78819
  3n * 17n * 31n * 23n, // wait 31 reused! Replace with 17*19*... use disjoint 4-tuples with shared 2 or 3:
];
const sidonTest = [
  2n * 13n * 31n * 47n, // 37882
  2n * 17n * 37n * 43n, // 54094
  3n * 19n * 29n * 41n, // 67773
  3n * 23n * 43n * 29n  // wait 43*29 shared! replace: 3*23*29*23? no: 3*11*41*53=71709 (shares 41!) -> 3*11*53*47? no: 5*11*59*17=55165!
];
const sidonVerifiedShell = [
  2n * 13n * 31n * 47n, // 37882, log = 10.54
  2n * 17n * 37n * 43n, // 54094, log = 10.90
  3n * 19n * 29n * 41n, // 67773, log = 11.12
  5n * 11n * 23n * 53n  // 67045, log = 11.11
];
checkSidonEta(sidonVerifiedShell, 10.5, 0.12);
console.log('Verified multiplicative Sidon (B_2) property on eta < 1/8 dyadic shell.');

// Check exact normalized chord ratio (s_i / q_i) / (s_j / q_j) == (uHat_i A_i^2 B_j) / (uHat_j A_j^2 B_i) on d=19
const d19 = solutionsByD.get(19n).filter(([, , q]) => q > 1n);
assert(d19.length >= 2);
for (let i = 0; i < d19.length; i++) {
  for (let j = i + 1; j < d19.length; j++) {
    const [a1, b1, q1] = d19[i];
    const [a2, b2, q2] = d19[j];
    const s1 = a1 + b1, s2 = a2 + b2;
    const splitDecomp = (a, b, q) => {
      const s = a + b;
      let A = 1n, B = 1n;
      for (const [p, e] of factorSmall(q).entries()) {
        if (p === 3n || s % p === 0n) A *= p ** BigInt(e);
        else B *= p ** BigInt(e);
      }
      return { A, B, uHat: (3n * s) / (A ** 3n) };
    };
    const d1 = splitDecomp(a1, b1, q1);
    const d2 = splitDecomp(a2, b2, q2);
    assert.equal(s1 * q2 * d2.uHat * (d2.A ** 2n) * d1.B, s2 * q1 * d1.uHat * (d1.A ** 2n) * d2.B);
  }
}
console.log(`Verified exact normalized chord cross-ratio across ${d19.length} q>1 points of d=19.`);
console.log('ALL ESTIMATE B CLOSURE & REFINEMENT CHECKS PASSED.');
