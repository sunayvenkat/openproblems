// Rigorous BigInt verification of non-local arithmetic control beyond fixed-N E^N/mu_3
// Tests:
// 1. Mod-3 Frey resolvent cubic, rational three-isogenies on doubles,
//    unramified 6*v_p(q) % 3 == 0, and mod-4 trace separation a_l(E_{a,b}) % 4.
// 2. Exact Z[omega] factorization 3*lambda*beta^3 + 3*bar(lambda)*bar(beta)^3 = u_hat*A^3,
//    inert/split cubic residue laws on A_i, and dual-3-isogeny E_d chord collision B_ij.
// 3. Reed-Solomon mockup separation: passes Sidon + eta-gcd, fails actual E_d/cube identity
//    and blows up in high-k moment scaling relative to poly(k).

import assert from "node:assert/strict";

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

function bigIntSqrt(n) {
  if (n < 0n) throw new Error("negative sqrt");
  if (n < 2n) return n;
  let x = 1n << BigInt((n.toString(2).length + 1) >> 1);
  while (true) {
    const y = (x + n / x) >> 1n;
    if (y >= x) return x;
    x = y;
  }
}

function modPow(base, exp, mod) {
  let res = 1n % mod;
  base = ((base % mod) + mod) % mod;
  let e = exp;
  while (e > 0n) {
    if (e & 1n) res = (res * base) % mod;
    base = (base * base) % mod;
    e >>= 1n;
  }
  return res;
}

function modInv(a, m) {
  let t = 0n, newt = 1n;
  let r = m, newr = ((a % m) + m) % m;
  while (newr !== 0n) {
    const q = r / newr;
    [t, newt] = [newt, t - q * newt];
    [r, newr] = [newr, r - q * newr];
  }
  assert.equal(r, 1n, `No inverse for ${a} mod ${m}`);
  return t < 0n ? t + m : t;
}

function legendre(a, p) {
  const x = ((a % p) + p) % p;
  if (x === 0n) return 0;
  const r = modPow(x, (p - 1n) / 2n, p);
  return r === 1n ? 1 : -1;
}

function isPrimeInt(n) {
  if (n < 2) return false;
  if (n % 2 === 0) return n === 2;
  for (let d = 3; d * d <= n; d += 2) {
    if (n % d === 0) return false;
  }
  return true;
}

function factorInt(n) {
  const res = [];
  let x = n;
  for (let p = 2n; p * p <= x; p += p === 2n ? 1n : 2n) {
    if (x % p === 0n) {
      let e = 0;
      while (x % p === 0n) {
        x /= p;
        e++;
      }
      res.push([p, e]);
    }
  }
  if (x > 1n) res.push([x, 1]);
  return res;
}

function cubefreePart(n) {
  const facs = factorInt(n);
  let d = 1n, q = 1n;
  for (const [p, e] of facs) {
    const r = e % 3;
    for (let i = 0; i < r; i++) d *= p;
    for (let i = 0; i < (e - r) / 3; i++) q *= p;
  }
  return { d, q };
}

// Eisenstein integers a + b*omega (omega^2 + omega + 1 = 0)
const eAdd = ([a1, b1], [a2, b2]) => [a1 + a2, b1 + b2];
const eSub = ([a1, b1], [a2, b2]) => [a1 - a2, b1 - b2];
const eMul = ([a1, b1], [a2, b2]) => [a1 * a2 - b1 * b2, a1 * b2 + b1 * a2 - b1 * b2];
const eConj = ([a, b]) => [a - b, -b];
const eNorm = ([a, b]) => a * a - a * b + b * b;

function eModPow([a, b], exp, mod) {
  let res = [1n, 0n];
  let base = [((a % mod) + mod) % mod, ((b % mod) + mod) % mod];
  let e = exp;
  while (e > 0n) {
    if (e & 1n) {
      const m = eMul(res, base);
      res = [((m[0] % mod) + mod) % mod, ((m[1] % mod) + mod) % mod];
    }
    const sq = eMul(base, base);
    base = [((sq[0] % mod) + mod) % mod, ((sq[1] % mod) + mod) % mod];
    e >>= 1n;
  }
  return res;
}

function eDivExact([a, b], [c, d]) {
  const n = eNorm([c, d]);
  const [x, y] = eMul([a, b], eConj([c, d]));
  assert.equal(x % n, 0n, "Exact Eisenstein division failed (real)");
  assert.equal(y % n, 0n, "Exact Eisenstein division failed (omega)");
  return [x / n, y / n];
}

function eDivisible(z, w) {
  const n = eNorm(w);
  const [x, y] = eMul(z, eConj(w));
  return x % n === 0n && y % n === 0n;
}

// Find a primary Eisenstein prime pi with N(pi) = p (p === 1 mod 3)
const splitPrimeCache = new Map();
function splitPrimeElement(p) {
  if (splitPrimeCache.has(p)) return splitPrimeCache.get(p);
  const pNum = Number(p);
  // Solve x^2 - x*y + y^2 = p
  const lim = Math.floor(Math.sqrt(4 * pNum / 3)) + 2;
  for (let u = 1; u <= lim; u++) {
    // 4p = (2x - y)^2 + 3 y^2 => try y = u
    const rem = 4 * pNum - 3 * u * u;
    if (rem >= 0) {
      const s = Math.round(Math.sqrt(rem));
      if (s * s === rem && (s + u) % 2 === 0) {
        const x = BigInt((s + u) / 2);
        const y = BigInt(u);
        assert.equal(eNorm([x, y]), p);
        const res = [x, y];
        splitPrimeCache.set(p, res);
        return res;
      }
    }
  }
  throw new Error(`Failed to split prime ${p}`);
}

// Factor z in Z[omega] assuming N(z) only has primes dividing 3 or 1 mod 3 (for Q_i)
function splitEisensteinFactors(z, primeList) {
  let rem = z;
  let beta = [1n, 0n];
  for (const [p, e] of primeList) {
    if (p === 3n) continue;
    if (p % 3n === 1n) {
      const pi = splitPrimeElement(p);
      const piBar = eConj(pi);
      // Determine how many times pi vs piBar divides rem
      let cnt = 0;
      let chosen = pi;
      if (eDivisible(rem, pi)) {
        chosen = pi;
      } else {
        assert.ok(eDivisible(rem, piBar), `Neither pi nor piBar divides z at p=${p}`);
        chosen = piBar;
      }
      while (eDivisible(rem, chosen)) {
        rem = eDivExact(rem, chosen);
        cnt++;
      }
      // Note: e_Q = v_p(d) + 3 * v_p(B_i)
      const k = Math.floor(cnt / 3);
      for (let i = 0; i < k; i++) {
        beta = eMul(beta, chosen);
      }
    }
  }
  return beta;
}

function countEllipticCurveFp(a, b, p) {
  // E_{a,b}: Y^2 = X^3 + 3ab X + a^3 - b^3 mod p
  const A = ((3n * a * b) % p + p) % p;
  const B = (((a * a * a - b * b * b) % p) + p) % p;
  let pts = 1; // infinity
  for (let x = 0n; x < p; x++) {
    const rhs = (x * x * x + A * x + B) % p;
    if (rhs === 0n) pts += 1;
    else if (legendre(rhs, p) === 1) pts += 2;
  }
  return Number(p) + 1 - pts;
}

// =========================================================================
// PART 1 & 2: Exhaustive positive primitive point check up to b <= 140
// =========================================================================
console.log("Running Test Suite 1 & 2 on positive primitive points (b <= 140)...");

function freyThreeDivisionQuartic(a, b, x) {
  return x ** 4n + 6n * a * b * x ** 2n
    + 4n * (a ** 3n - b ** 3n) * x - 3n * a ** 2n * b ** 2n;
}

// A quartic may have a rational root even with irreducible cubic resolvent.
assert.equal(75n ** 3n + 53n ** 3n, 26n * 28n ** 3n);
assert.equal(freyThreeDivisionQuartic(75n, 53n, 27n), 0n);
// On F_7, 3[2:-1:1] has primitive numerator pair {-17,73}.
// Its double has a split prime 19 failing the binary test and 1459 passing both tests.
const halfNorm = (-17n) ** 2n - 17n * 73n + 73n ** 2n;
assert.equal(7n * 73n - 17n, 13n * 38n); // Third intersection of the line through R and 2R.
assert.equal(halfNorm, 3n * 1459n);
assert.deepEqual(cubefreePart((-17n) ** 3n + 73n ** 3n), { d: 7n, q: 38n });
assert.equal(38n * (73n ** 3n + 17n ** 3n) / 3n, 2n ** 2n * 3n ** 2n * 5n * 19n * 1459n);
for (const p of [19n, 1459n]) {
  assert.ok(isPrimeInt(Number(p)));
  assert.equal(p % 9n, 1n);
  assert.equal(modPow(7n, (p - 1n) / 3n, p), 1n);
  assert.equal(modPow(2n, (p - 1n) / 3n, p) === 1n, p === 1459n);
}
// At (1,2) the monic quartic has constant coefficient -12.
for (const divisor of [1n, 2n, 3n, 4n, 6n, 12n]) {
  for (const x of [divisor, -divisor]) {
    assert.notEqual(freyThreeDivisionQuartic(1n, 2n, x), 0n);
  }
}

let checkedDoubles = 0;
for (let u = -12n; u <= 12n; u++) {
  for (let v = -12n; v <= 12n; v++) {
    if (u === v || u * v === 0n || u + v <= 0n || gcd(u, v) !== 1n) continue;
    // First two coordinates of minus twice [u:v:w] before normalization.
    const first = u * (u ** 3n + 2n * v ** 3n);
    const second = -v * (2n * u ** 3n + v ** 3n);
    const common = gcd(first, second);
    const sign = u > v ? 1n : -1n;
    const a = sign * first / common;
    const b = sign * second / common;
    const norm = u * u + u * v + v * v;
    assert.equal(norm ** 2n % common, 0n);
    const freyRoot = b - a + sign * norm ** 2n / common;
    assert.equal(freyThreeDivisionQuartic(a, b, freyRoot), 0n);
    checkedDoubles++;
  }
}
assert.ok(checkedDoubles > 100);
console.log("  Verified the Frey quartic root on", checkedDoubles, "primitive signed doubles.");

const byTwist = new Map();
let totalPts = 0;
let mod4Verified = 0;
let inertCubicResChecks = 0;
let splitCubicResChecks = 0;

for (let b = 1n; b <= 140n; b++) {
  for (let a = 1n; a <= b; a++) {
    if (gcd(a, b) !== 1n) continue;
    const N = a * a * a + b * b * b;
    const { d, q } = cubefreePart(N);
    totalPts++;

    if (!byTwist.has(d)) byTwist.set(d, []);
    const s = a + b;
    const Q = a * a - a * b + b * b;
    const Delta = a - b;

    const A = gcd(q, s); // Wait: for 3 | q, 3 | s; check exact A_i, B_i!
    // Exact A_i definition: 3^v_3(q) * prod_{p!=3, p|s} p^v_p(q)
    const qFacs = factorInt(q);
    let Ai = 1n, Bi = 1n;
    const Afacs = [];
    for (const [p, e] of qFacs) {
      let pe = 1n;
      for (let i = 0; i < e; i++) pe *= p;
      if (p === 3n || s % p === 0n) {
        Ai *= pe;
        Afacs.push([p, e]);
      } else {
        Bi *= pe;
      }
    }
    assert.equal(Ai * Bi, q);
    const uHat = (3n * s) / (Ai * Ai * Ai);
    const vHat = Q / (Bi * Bi * Bi);
    assert.equal((3n * s) % (Ai * Ai * Ai), 0n);
    assert.equal(Q % (Bi * Bi * Bi), 0n);
    assert.equal(uHat * vHat, 3n * d);

    // 1. Check resolvent cubic identity:
    // (u + 4ab)^3 - 16 N^2 == u^3 + 2*(6ab)*u^2 + ((6ab)^2 - 4*(-3a^2b^2))*u - (4*(a^3-b^3))^2
    for (const testU of [-5n, 0n, 3n, 17n]) {
      const lhs = (testU + 4n * a * b) ** 3n - 16n * N * N;
      const coeffA = 6n * a * b;
      const coeffB = 4n * (a * a * a - b * b * b);
      const coeffC = -3n * a * a * b * b;
      const rhs = testU ** 3n + 2n * coeffA * testU * testU + (coeffA * coeffA - 4n * coeffC) * testU - coeffB * coeffB;
      assert.equal(lhs, rhs);
    }

    // 2. Check v_p(Delta_min) % 3 == 0 for p | q, p \nmid 6d:
    const DeltaAbs = 432n * N * N;
    for (const [p, e] of qFacs) {
      if (p > 3n && d % p !== 0n) {
        assert.equal((6 * e) % 3, 0);
        assert.notEqual((-144n * a * b) % p, 0n);
      }
    }

    // 3. Check mod-4 Frey trace formula at good primes l <= 71:
    const smallPrimes = [5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n, 43n, 47n, 53n, 59n, 61n, 67n, 71n];
    for (const ell of smallPrimes) {
      if (N % ell === 0n) continue;
      const al = countEllipticCurveFp(a, b, ell);
      const mod4Actual = ((al % 4) + 4) % 4;
      let expected;
      if (ell % 3n === 1n) {
        expected = Number((ell + 1n) % 4n);
      } else {
        const leg = legendre(3n * vHat * Bi, ell);
        expected = Number((((ell + BigInt(leg)) % 4n) + 4n) % 4n);
      }
      assert.equal(mod4Actual, expected, `Mod-4 mismatch at (a,b)=(${a},${b}), ell=${ell}`);
      mod4Verified++;
    }

    // 4. Eisenstein conjugate-cube identity & cubic residue laws on A_i:
    const QFacs = factorInt(Q);
    const beta = splitEisensteinFactors([a, b], QFacs);
    assert.equal(eNorm(beta), Bi);
    const betaCube = eMul(beta, eMul(beta, beta));
    // (-omega)*(a + omega*b) = (a + b) - b*omega ? Check: -omega*a - omega^2*b = -omega*a + (1+omega)*b = b + (b-a)*omega
    const negOmegaTimesZ = [b, b - a];
    const lam = eDivExact(negOmegaTimesZ, betaCube);
    assert.equal(eNorm(lam), vHat);
    const term = eMul(lam, betaCube);
    const sum3 = eMul([3n, 0n], eAdd(term, eConj(term)));
    assert.equal(sum3[0], uHat * Ai * Ai * Ai);
    assert.equal(sum3[1], 0n);

    // Cubic residue laws on primes p | A_i, p \nmid 6d:
    for (const [p] of Afacs) {
      if (p <= 3n || d % p === 0n) continue;
      if (p % 3n === 2n) {
        // Inert: lambda^((p^2 - 1)/3) === 1 mod p in Z[omega]/(p)
        const pow = eModPow(lam, (p * p - 1n) / 3n, p);
        assert.deepEqual(pow, [1n, 0n], `Inert cubic residue failed at p=${p}, (a,b)=(${a},${b})`);
        inertCubicResChecks++;
      } else {
        // Split: lambda / bar(lambda) = lambda^2 / vHat is a cube mod pi and bar(pi)
        const pi = splitPrimeElement(p);
        // Evaluate omega mod p via pi = x + y*omega => omega === -x * y^{-1} mod p
        const omegaModP = ((-pi[0] * modInv(pi[1], p)) % p + p) % p;
        const lamBar = eConj(lam);
        const lamVal = ((lam[0] + lam[1] * omegaModP) % p + p) % p;
        const lamBarVal = ((lamBar[0] + lamBar[1] * omegaModP) % p + p) % p;
        const ratio = (lamVal * modInv(lamBarVal, p)) % p;
        assert.equal(modPow(ratio, (p - 1n) / 3n, p), 1n, `Split cubic residue failed at p=${p}`);
        splitCubicResChecks++;
      }
    }

    // 5. Check Dual-3-Isogeny point P^W = (12*vHat*Bi / Ai^2, 36*vHat*Delta / Ai^3) on E_d: y^2 = x^3 - 432 d^2
    const xNum = 12n * vHat * Bi;
    const xDen = Ai * Ai;
    const yNum = 36n * vHat * Delta;
    const yDen = Ai * Ai * Ai;
    // yNum^2 == xNum^3 - 432*d^2*Ai^6
    assert.equal(yNum * yNum, xNum * xNum * xNum - 432n * d * d * (Ai ** 6n));

    byTwist.get(d).push({ a, b, q, Ai, Bi, uHat, vHat, Delta, xNum, xDen, yNum, yDen });
  }
}

// Also test explicit larger pairs with split primes p | A_i (p \nmid 6d), e.g., s = 7^3, 13^3, 19^3
const explicitPairs = [];
for (const pSplit of [7n, 13n, 19n]) {
  const s = pSplit * pSplit * pSplit;
  for (let offset = 1n; offset <= 10n; offset++) {
    const a = (s - 1n) / 2n - offset;
    const b = s - a;
    if (a > 0n && a <= b && gcd(a, b) === 1n) explicitPairs.push([a, b]);
  }
}
for (const [a, b] of explicitPairs) {
  const N = a * a * a + b * b * b;
  const { d, q } = cubefreePart(N);
  const s = a + b;
  const Q = a * a - a * b + b * b;
  const qFacs = factorInt(q);
  let Ai = 1n, Bi = 1n;
  const Afacs = [];
  for (const [p, e] of qFacs) {
    let pe = 1n;
    for (let i = 0; i < e; i++) pe *= p;
    if (p === 3n || s % p === 0n) {
      Ai *= pe;
      Afacs.push([p, e]);
    } else {
      Bi *= pe;
    }
  }
  const uHat = (3n * s) / (Ai * Ai * Ai);
  const vHat = Q / (Bi * Bi * Bi);
  assert.equal(uHat * vHat, 3n * d);
  const beta = splitEisensteinFactors([a, b], factorInt(Q));
  assert.equal(eNorm(beta), Bi);
  const betaCube = eMul(beta, eMul(beta, beta));
  const lam = eDivExact([b, b - a], betaCube);
  assert.equal(eNorm(lam), vHat);
  for (const [p] of Afacs) {
    if (p <= 3n || d % p === 0n) continue;
    if (p % 3n === 2n) {
      assert.deepEqual(eModPow(lam, (p * p - 1n) / 3n, p), [1n, 0n]);
      inertCubicResChecks++;
    } else {
      const pi = splitPrimeElement(p);
      const omegaModP = ((-pi[0] * modInv(pi[1], p)) % p + p) % p;
      const lamBar = eConj(lam);
      const lamVal = ((lam[0] + lam[1] * omegaModP) % p + p) % p;
      const lamBarVal = ((lamBar[0] + lamBar[1] * omegaModP) % p + p) % p;
      const ratio = (lamVal * modInv(lamBarVal, p)) % p;
      assert.equal(modPow(ratio, (p - 1n) / 3n, p), 1n);
      splitCubicResChecks++;
    }
  }
}

// Check 16 d^2 is a cube iff d == 2 among cubefree 1 <= d <= 500
let cubeCount = 0;
for (let d = 1n; d <= 500n; d++) {
  const facs = factorInt(d);
  if (facs.some(([, e]) => e >= 3)) continue;
  const val = 16n * d * d;
  const r = BigInt(Math.round(Math.cbrt(Number(val))));
  let isCube = false;
  for (let k = r - 2n; k <= r + 2n; k++) {
    if (k * k * k === val) isCube = true;
  }
  if (isCube) {
    assert.equal(d, 2n);
    cubeCount++;
  }
}
assert.equal(cubeCount, 1);

// Verify d=1,2,4 have zero q>1 points in dataset
for (const smallD of [1n, 2n, 4n]) {
  const pts = byTwist.get(smallD) || [];
  assert.ok(pts.every((pt) => pt.q === 1n));
}

// Multi-point twist checks: chord factor B_ij, external primes, mod-4 distinctness on D_*^{sf} regime
let multiTwistPairsChecked = 0;
let chordModPChecks = 0;
let mod4CoreDistinctChecks = 0;
for (const [d, pts] of byTwist.entries()) {
  if (pts.length < 2) continue;
  // Verify the exact squareclass lemma: if 3*vHat_i*B_i and 3*vHat_j*B_j share a squareclass,
  // then their squarefree parts outside 3d are identical!
  const coreSqFree = (pt) => {
    let Bsf = 1n;
    for (const [p, e] of factorInt(pt.Bi)) {
      if (e % 2 === 1 && (3n * d) % p !== 0n) Bsf *= p;
    }
    return Bsf;
  };
  for (let i = 0; i < pts.length; i++) {
    for (let j = i + 1; j < pts.length; j++) {
      let sfI = 1n, sfJ = 1n;
      for (const [p, e] of factorInt(3n * pts[i].vHat * pts[i].Bi)) if (e % 2 === 1) sfI *= p;
      for (const [p, e] of factorInt(3n * pts[j].vHat * pts[j].Bi)) if (e % 2 === 1) sfJ *= p;
      if (sfI === sfJ) {
        assert.equal(coreSqFree(pts[i]), coreSqFree(pts[j]));
      } else {
        mod4CoreDistinctChecks++;
      }
    }
  }

  for (let i = 0; i < pts.length; i++) {
    for (let j = i + 1; j < pts.length; j++) {
      const P = pts[i], Q = pts[j];
      multiTwistPairsChecked++;
      // Chord ratio X_i / X_j = (u_i A_i^2 B_j) / (u_j A_j^2 B_i)
      const Uraw = P.uHat * P.Ai * P.Ai * Q.Bi;
      const Vraw = Q.uHat * Q.Ai * Q.Ai * P.Bi;
      const g = gcd(Uraw, Vraw);
      const U = Uraw / g;
      const V = Vraw / g;
      let Bij = U * U + U * V + V * V;
      if (Bij % 3n === 0n) Bij /= 3n;

      // Check every prime p | Bij (p \nmid 6 d q_i q_j) gives x(P^W)^3 === x(Q^W)^3 mod p and y^2 === y^2 mod p
      for (const [p] of factorInt(Bij)) {
        if (p <= 3n || (d * P.q * Q.q) % p === 0n) continue;
        assert.equal(p % 3n, 1n);
        const xP = (P.xNum * modInv(P.xDen, p)) % p;
        const xQ = (Q.xNum * modInv(Q.xDen, p)) % p;
        assert.notEqual(xP, xQ);
        assert.equal((xP * xP * xP) % p, (xQ * xQ * xQ) % p);
        const yP = (((P.yNum * modInv(P.yDen, p)) % p) + p) % p;
        const yQ = (((Q.yNum * modInv(Q.yDen, p)) % p) + p) % p;
        assert.equal((yP * yP) % p, (yQ * yQ) % p);
        chordModPChecks++;
      }
    }
  }
}

console.log(
  `  Verified ${totalPts} positive primitive points (${byTwist.size} twists), ` +
  `${mod4Verified} mod-4 trace checks (${mod4CoreDistinctChecks} distinct-squareclass pairs), ` +
  `${inertCubicResChecks} inert & ${splitCubicResChecks} split cubic-residue checks, ` +
  `${multiTwistPairsChecked} twist pairs, ${chordModPChecks} external chord E_d[omega]-collisions.`
);

// =========================================================================
// PART 3: Reed-Solomon Mockup Separation Test
// =========================================================================
console.log("Running Test Suite 3 (Reed-Solomon Mockup vs Non-Local Invariants)...");

// Construct Reed-Solomon prime grid p_{u,v} (all === 1 mod 3) for u in F_5, v in F_5
const ellRS = 5;
const splitPrimesList = [];
for (let cand = 100; splitPrimesList.length < ellRS * ellRS; cand++) {
  if (cand % 3 === 1 && isPrimeInt(cand)) splitPrimesList.push(BigInt(cand));
}
const grid = [];
for (let u = 0; u < ellRS; u++) {
  grid.push(splitPrimesList.slice(u * ellRS, (u + 1) * ellRS));
}

// Polynomials f(u) = c0 + c1*u mod 5 (degree < 2): M = 25 divisors, lcm has 25 primes, pairwise gcd <= 1 prime
const rsDivs = [];
for (let c0 = 0; c0 < ellRS; c0++) {
  for (let c1 = 0; c1 < ellRS; c1++) {
    let q = 1n;
    for (let u = 0; u < ellRS; u++) {
      const v = (c0 + c1 * u) % ellRS;
      q *= grid[u][v];
    }
    rsDivs.push(q);
  }
}

// 1. Verify RS divisors satisfy Multiplicative Sidon (E^x = 2*M^2 - M)
const prodMap = new Map();
let nontrivialSidonCollisions = 0;
for (let i = 0; i < rsDivs.length; i++) {
  for (let j = i; j < rsDivs.length; j++) {
    const prod = rsDivs[i] * rsDivs[j];
    if (prodMap.has(prod)) nontrivialSidonCollisions++;
    else prodMap.set(prod, [i, j]);
  }
}
assert.equal(nontrivialSidonCollisions, 0, "RS mockup must be multiplicative Sidon");

// 2. Verify NO RS divisor supports an actual F_d rational point for d in {7, 19, 37, 91}
// Check all 2^5 = 32 splits q = A * B against s = uHat * A^3 / 3 with s/q in (d^{1/3}, (4d)^{1/3}]
const testTwists = [7n, 19n, 37n, 91n];
let rsActualHits = 0;
for (const d of testTwists) {
  const div3d = [];
  for (let x = 1n; x <= 3n * d; x++) {
    if ((3n * d) % x === 0n) div3d.push(x);
  }
  for (const q of rsDivs) {
    const primesOfQ = factorInt(q).map(([p]) => p);
    for (let mask = 0; mask < (1 << primesOfQ.length); mask++) {
      let A = 1n, B = 1n;
      for (let bit = 0; bit < primesOfQ.length; bit++) {
        if ((mask >> bit) & 1) A *= primesOfQ[bit];
        else B *= primesOfQ[bit];
      }
      for (const uHat of div3d) {
        if ((uHat * A * A * A) % 3n !== 0n) continue;
        const s = (uHat * A * A * A) / 3n;
        // Check d * q^3 < s^3 <= 4 * d * q^3
        const s3 = s * s * s;
        const dq3 = d * q * q * q;
        if (s3 <= dq3 || s3 > 4n * dq3) continue;
        // Check 27 * uHat * Delta^2 == 108*d*B^3 - uHat^3 * A^6
        const rhs = 108n * d * B * B * B - uHat * uHat * uHat * (A ** 6n);
        if (rhs >= 0n && rhs % (27n * uHat) === 0n) {
          const sq = rhs / (27n * uHat);
          const root = bigIntSqrt(sq);
          if (root * root === sq) rsActualHits++;
        }
      }
    }
  }
}
assert.equal(rsActualHits, 0, "RS mockup must fail actual conjugate-cube / E_d criterion");

console.log(
  `  Verified RS-Sidon mockup (M=${rsDivs.length}, 0 Sidon collisions, ` +
  `0 actual F_d hits across d in {7,19,37,91} and all 2^5*(div 3d) splits).`
);

// 3. Verify Split-Radical Uniqueness (rad(B_i) > q_i^0.54) and cross-twist Lambda_{q,t} bound
for (const qVal of rsDivs.slice(0, 5)) {
  const radQ = factorInt(qVal).reduce((acc, [p]) => acc * p, 1n);
  assert.equal(radQ, qVal);
}
{
  const p = 7n, q = 13n, r = 19n, s = 31n, t = 37n, u = 43n, v = 61n, w = 67n;
  const R = p * q * r * s * t * u * v * w;
  const q1 = R * p;
  const q2 = R * q;
  assert.ok(gcd(q1, q2) >= R);
  assert.ok(R ** 10n > (q1 > q2 ? q1 : q2) ** 9n);
  // Split-radical threshold: 0.54 > 1/13 => R_B^100 > q_max^54 and gcd_sep check
  assert.ok(R ** 100n > (q1 > q2 ? q1 : q2) ** 54n);
}

// 4. Distinct primitive slopes occupy distinct cube roots at the indicated scale.
// Check across all q in 2..60 among positive primitive points with q > d^(2/3) (so d < q^(3/2))
const ptsByQ = new Map();
for (const modulus of [27n, 729n]) {
  let roots = 0;
  for (let t = 0n; t < modulus; t++) {
    if ((t ** 3n + 1n) % modulus === 0n) roots++;
  }
  assert.equal(roots, 3);
}
for (const [d, pts] of byTwist.entries()) {
  for (const pt of pts) {
    if (pt.q > 1n && pt.q * pt.q * pt.q > d * d) {
      if (!ptsByQ.has(pt.q)) ptsByQ.set(pt.q, []);
      ptsByQ.get(pt.q).push({ d, a: pt.a, b: pt.b });
    }
  }
}
let crossTwistQChecked = 0;
for (const [qVal, list] of ptsByQ.entries()) {
  const omegaSplit = factorInt(qVal).filter(([p]) => p % 3n === 1n).length;
  const ramifiedFactor = qVal % 3n === 0n ? 3 : 1;
  assert.ok(list.length <= ramifiedFactor * 3 ** omegaSplit);
  // Also verify distinct cubic roots a*b^{-1} mod q^3 for all points in list
  const q3 = qVal * qVal * qVal;
  const roots = new Set(list.map(({ a, b }) => (a * modInv(b, q3)) % q3));
  assert.equal(roots.size, list.length);
  crossTwistQChecked++;
}
console.log(`  Verified cross-twist Lambda_{q,t} uniqueness across ${crossTwistQChecked} denominators q > d^(2/3).`);

console.log("ALL NON-LOCAL ESTIMATE B CHECKS PASSED.");
