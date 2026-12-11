// Standalone exact verifier for:
//   Conic stereographic inversion, hyperbola-sector Hecke cancellation,
//   mod-2 spherical packing, and supersingular torsion bounds.
// Checks all algebraic identities, divisibilities, numerical constants,
// square-ratio Hecke pairs, and finite-field supersingular/CM torsion orders.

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

function isSquareFreeBig(n) {
  for (let p = 2n; p * p <= n; p++) {
    if (n % (p * p) === 0n) return false;
  }
  return true;
}

function modPow(a, e, m) {
  let r = 1;
  a = ((a % m) + m) % m;
  while (e > 0) {
    if (e & 1) r = (r * a) % m;
    a = (a * a) % m;
    e >>= 1;
  }
  return r;
}

function isPrime(n) {
  if (n < 2) return false;
  for (let p = 2; p * p <= n; p++) {
    if (n % p === 0) return false;
  }
  return true;
}

// ---------------------------------------------------------------------------
// 1. Verify Theorem 1: Conic stereographic inversion & G1 | 2 c p3^3
// ---------------------------------------------------------------------------
function verifyConicInversion() {
  // Enumerate all primitive cube sums a^3 + b^3 = N with 1 <= b < a <= 150
  const byN = new Map();
  for (let a = 2n; a <= 150n; a++) {
    for (let b = 1n; b < a; b++) {
      if (gcd(a, b) !== 1n) continue;
      const N = a ** 3n + b ** 3n;
      if (!byN.has(N)) byN.set(N, []);
      byN.get(N).push([a, b]);
    }
  }

  let pairsChecked = 0;
  let trivialP0Hits = 0;
  let maxScaledRatio = 0;

  for (const [N, reps] of byN.entries()) {
    if (reps.length < 2 || !isSquareFreeBig(N)) continue;
    for (let i = 0; i < reps.length; i++) {
      for (let j = i + 1; j < reps.length; j++) {
        let [a1, b1] = reps[i];
        let [a2, b2] = reps[j];
        if (a1 + b1 > a2 + b2) {
          [a1, b1, a2, b2] = [a2, b2, a1, b1];
        }
        const s1 = a1 + b1;
        const s2 = a2 + b2;
        const g = gcd(s1, s2);
        const u = s1 / g;
        const v = s2 / g;
        const D = u * v;
        if (!isSquareFreeBig(D)) continue;

        const tT1 = a1 - b1;
        const tT2 = a2 - b2;
        const tZ = g;
        const c = (v ** 3n - u ** 3n) / 3n;
        assert.equal((v ** 3n - u ** 3n) % 3n, 0n);
        assert.equal(u * tT1 * tT1 - v * tT2 * tT2, c * tZ * tZ);

        // Find a0^2 + 3 b0^2 = 4 D with b0 > 0
        let a0 = null;
        let b0 = null;
        for (let b = 1n; 3n * b * b <= 4n * D; b++) {
          const rem = 4n * D - 3n * b * b;
          const rt = BigInt(Math.floor(Math.sqrt(Number(rem))));
          if (rt * rt === rem) {
            a0 = rt;
            b0 = b;
            break;
          }
        }
        assert.ok(a0 !== null && b0 > 0n);

        const p1 = u * a0 + 2n * v * v;
        const p2 = v * a0 + 2n * u * u;
        const p3 = 3n * b0;
        assert.equal(u * p1 * p1 - v * p2 * p2, c * p3 * p3);
        assert.equal(gcd(u * v, 2n * c * p3 ** 3n), 1n);

        const rx = p3 * tT1 - p1 * tZ;
        const ry = p3 * tT2 - p2 * tZ;
        if (rx === 0n && ry === 0n) {
          trivialP0Hits++;
          continue;
        }
        const gxy = gcd(rx, ry);
        const x = rx / gxy;
        const y = ry / gxy;

        const Zq = p3 * (u * x * x - v * y * y);
        const T1q = -u * p1 * x * x + 2n * v * p2 * x * y - v * p1 * y * y;
        const T2q = u * p2 * x * x - 2n * u * p1 * x * y + v * p2 * y * y;

        // Verify the exact four linear identities (4) and two quadratic identities (5)
        const L1 = u * p1 * x - v * p2 * y;
        const L2 = p2 * x - p1 * y;
        assert.equal(p3 * T1q - p1 * Zq, -2n * p3 * L1 * x);
        assert.equal(p3 * T2q - p2 * Zq, -2n * p3 * L1 * y);
        assert.equal(p3 * T2q + p2 * Zq, 2n * u * p3 * L2 * x);
        assert.equal(p3 * T1q + p1 * Zq, 2n * v * p3 * L2 * y);

        assert.equal(
          2n * u * c * p3 ** 3n * x * x,
          -u * p1 * (p3 * T1q - p1 * Zq) - v * p2 * (p3 * T2q + p2 * Zq)
        );
        assert.equal(
          2n * v * c * p3 ** 3n * y * y,
          -v * p2 * (p3 * T2q - p2 * Zq) - u * p1 * (p3 * T1q + p1 * Zq)
        );

        const G0 = gcd(gcd(T1q, T2q), Zq);
        const u0 = gcd(G0, u);
        const v0 = gcd(G0, v);
        assert.equal(x % v0, 0n);
        assert.equal(y % u0, 0n);
        const G1 = G0 / (u0 * v0);
        assert.equal((2n * c * p3 ** 3n) % G1, 0n);

        // Scaled coordinates x' = x / v0, y' = y / u0 and reduced sextic F'
        const xp = x / v0;
        const yp = y / u0;
        const Zp = Zq / (u0 * v0);
        const T1p = T1q / (u0 * v0);
        const T2p = T2q / (u0 * v0);
        assert.equal(gcd(gcd(T1p, T2p), Zp), G1);

        const absF = 2n * u * (Zp < 0n ? -Zp : Zp) * (u * u * Zp * Zp + 3n * T1p * T1p);
        assert.equal(absF % N, 0n);
        const cubeG = absF / N;
        assert.ok(cubeG === G1 ** 3n || cubeG === (2n * G1) ** 3n);

        const Hprime = Number(xp < 0n ? -xp : xp) > Number(yp < 0n ? -yp : yp)
          ? Number(xp < 0n ? -xp : xp)
          : Number(yp < 0n ? -yp : yp);
        const ratio = Hprime / (Number(D) * Math.pow(Number(N), 1 / 6));
        if (ratio > maxScaledRatio) maxScaledRatio = ratio;
        pairsChecked++;
      }
    }
  }

  // Numerical exponent checks for Theorem 1
  const yExp = 2 + Math.sqrt(6) / 2;
  const xExp = 1 / (2 * Math.sqrt(6));
  const at100 = xExp + yExp / 100;
  const maxTheta = (1 / 3 - xExp) / yExp;
  assert.ok(Math.abs(yExp - 3.224744871391589) < 1e-12);
  assert.ok(yExp < 3.23);
  assert.ok(at100 < 0.23638);
  assert.ok(maxTheta > 0.04);

  console.log(
    `[Theorem 1] Conic identities, G1 | 2cp3^3, and F' = G'^3 N verified on ${pairsChecked} square-free pairs (${trivialP0Hits} base-point hits); max H'/(D N^{1/6}) = ${maxScaledRatio.toFixed(4)}; Y_exp=${yExp.toFixed(6)}, B(X,X^{1/100}) exp=${at100.toFixed(6)}, max theta=${maxTheta.toFixed(6)}`
  );
}

// ---------------------------------------------------------------------------
// 2. Verify Theorem 2: Unitary c-splitting & hyperbola sector C_4(X)
// ---------------------------------------------------------------------------
function verifyHeckeSplitting() {
  // Construct genuine primitive pairs with s2/s1 = (v/u)^2 via the parametric forms of Hecke traces
  const uvList = [
    [31n, 37n],
    [37n, 43n],
    [61n, 67n],
  ];

  let witnessPairs = 0;
  for (const [u, v] of uvList) {
    assert.equal(gcd(u, v), 1n);
    assert.ok(v ** 3n < 2n * u ** 3n);
    const D = (v ** 6n - u ** 6n) / 3n;

    // Find CRT residue x0 mod (u * v) where u || (x^2 + D) and v || (D - x^2)
    let x0u = null, x0v = null;
    for (let t = 1n; t < u; t++) {
      if ((t * t + D) % u === 0n && (t * t + D) % (u * u) !== 0n) { x0u = t; break; }
    }
    for (let t = 1n; t < v; t++) {
      if ((D - t * t) % v === 0n && (D - t * t) % (v * v) !== 0n) { x0v = t; break; }
    }
    assert.ok(x0u !== null && x0v !== null);
    let x0 = x0u;
    while (x0 % v !== x0v) x0 += u;
    const modUV = u * v;
    const yBase = 1n;
    const xApprox = BigInt(Math.round(Math.sqrt(Number(D))));
    const baseStart = xApprox - (xApprox % modUV) + x0;
    for (let k = -40n; k <= 40n; k++) {
      const x = baseStart + k * modUV;
      const y = yBase;
      if (x <= 0n || gcd(x, y) !== 1n) continue;
      const Aplus = v * (2n * u ** 3n * x * y + (x * x + D * y * y));
      const Aminus = v * (2n * u ** 3n * x * y - (x * x + D * y * y));
      const Bplus = u * (2n * v ** 3n * x * y + (D * y * y - x * x));
      const Bminus = u * (2n * v ** 3n * x * y - (D * y * y - x * x));
      if (Aminus <= 0n || Bminus <= 0n) continue;

      const gA = gcd(Aplus, Aminus);
      const gB = gcd(Bplus, Bminus);
      if (gA !== gB) continue;
      const a1 = Aplus / gA;
      const b1 = Aminus / gA;
      const a2 = Bplus / gB;
      const b2 = Bminus / gB;
      if (gcd(a1, b1) !== 1n || gcd(a2, b2) !== 1n) continue;
      const N1 = a1 ** 3n + b1 ** 3n;
      const N2 = a2 ** 3n + b2 ** 3n;
      assert.equal(N1, N2);

      const s1 = a1 + b1;
      const s2 = a2 + b2;
      const gS = gcd(s1, s2);
      if (s1 / gS !== u * u || s2 / gS !== v * v) continue;
      const c = gS;
      const t1 = a1 - b1;
      const t2 = a2 - b2;
      const d1 = u * t1 - v * t2;
      const d2 = u * t1 + v * t2;
      assert.ok(d1 > 0n && d2 > 0n);
      assert.equal(d1 * d2, c * c * D);
      assert.ok(d1 + d2 === 2n * u * t1 && d1 + d2 < 2n * c * u ** 3n);

      // Verify Lemma 2.1: odd part of c is coprime to gcd(d1, d2)
      let cOdd = c;
      while (cOdd % 2n === 0n) cOdd /= 2n;
      const g12 = gcd(d1, d2);
      assert.equal(gcd(cOdd, g12), 1n);

      // Verify 2-adic dichotomy (Lemma 2.1): v_2(D) >= 3, and if a = v_2(c) >= 2 then min(v_2(d1), v_2(d2)) <= 2
      let v2D = 0n;
      let tmpD = D;
      while (tmpD % 2n === 0n) { v2D++; tmpD /= 2n; }
      assert.ok(v2D >= 3n);
      let a2Exp = 0n;
      let tmpc = c;
      while (tmpc % 2n === 0n) { a2Exp++; tmpc /= 2n; }
      let v1 = 0n, v2 = 0n;
      let tmp1 = d1, tmp2 = d2;
      while (tmp1 % 2n === 0n) { v1++; tmp1 /= 2n; }
      while (tmp2 % 2n === 0n) { v2++; tmp2 /= 2n; }
      if (a2Exp >= 2n) {
        assert.ok((v1 < v2 ? v1 : v2) <= 2n);
      }

      // Extract (c1, c2), (b1, b2), eta in {1/4, 1/2, 1, 2, 4} and check hyperbola bounds (9)
      const c1Odd = gcd(cOdd, d1);
      const c2Odd = gcd(cOdd, d2);
      assert.equal(c1Odd * c2Odd, cOdd);
      const d1Odd = tmp1;
      const d2Odd = tmp2;
      const b1Odd = d1Odd / (c1Odd * c1Odd);
      const b2Odd = d2Odd / (c2Odd * c2Odd);
      assert.equal(b1Odd * b2Odd, tmpD);

      let c1, c2, db1, db2, etaNum;
      if (a2Exp === 0n) {
        c1 = c1Odd; c2 = c2Odd;
        db1 = b1Odd * (1n << v1);
        db2 = b2Odd * (1n << v2);
        etaNum = 1;
      } else if (a2Exp === 1n) {
        etaNum = 1;
        if (v1 >= 2n) {
          c1 = 2n * c1Odd; c2 = c2Odd;
          db1 = b1Odd * (1n << (v1 - 2n));
          db2 = b2Odd * (1n << v2);
        } else {
          c1 = c1Odd; c2 = 2n * c2Odd;
          db1 = b1Odd * (1n << v1);
          db2 = b2Odd * (1n << (v2 - 2n));
        }
      } else {
        if (v1 <= v2) {
          c1 = c1Odd; c2 = (1n << a2Exp) * c2Odd;
          db1 = b1Odd; db2 = b2Odd * (1n << v2D);
          etaNum = Number(1n << v1);
        } else {
          c1 = (1n << a2Exp) * c1Odd; c2 = c2Odd;
          db1 = b1Odd * (1n << v2D); db2 = b2Odd;
          etaNum = 1 / Number(1n << v2);
        }
      }
      assert.equal(c1 * c2, c);
      assert.equal(db1 * db2, D);
      assert.ok([0.25, 0.5, 1, 2, 4].includes(etaNum));
      const L1 = Number(db2) / (8 * Number(u) ** 3);
      const L2 = (8 * Number(u) ** 3) / Number(db1);
      const ratioC = Number(c1) / Number(c2);
      assert.ok(L1 < ratioC && ratioC < L2);
      witnessPairs++;
    }
  }
  assert.ok(witnessPairs >= 20);

  // Direct brute-force check of hyperbola-sector lattice count vs upper bound
  for (const R of [50, 200, 1000]) {
    for (const [L1, L2] of [[0.3, 1.8], [2.5, 9.0], [0.08, 0.7]]) {
      let exact = 0;
      const T0 = Math.sqrt(R / L2);
      const T1 = Math.sqrt(R / L1);
      for (let c2 = 1; c2 <= R; c2++) {
        for (let c1 = 1; c1 * c2 <= R; c1++) {
          if (c1 > L1 * c2 && c1 < L2 * c2) exact++;
        }
      }
      const boundMain = R * (2 + 0.5 * Math.log(L2 / L1));
      const boundPts = Math.min(R, Math.floor(T1));
      assert.ok(exact <= boundMain + boundPts + 1e-9);
    }
  }
  console.log(`[Theorem 2] Unitary c-splitting & hyperbola bounds verified on ${witnessPairs} square-ratio pairs and hyperbola tests`);
}

// ---------------------------------------------------------------------------
// 3. Verify Theorem 3: Mod-2 cosets + KL(5/8) on E_B
// ---------------------------------------------------------------------------
function K_sph(s) {
  const sinT = Math.sqrt(1 - s * s);
  const A = (1 - sinT) / (2 * sinT);
  return (1 + A) * Math.log(1 + A) - A * Math.log(A);
}

function verifyMod2Packing() {
  const s = 5 / 8;
  const k58 = K_sph(s);
  const base = 2 * Math.exp(k58);
  const log2Base = Math.log2(base);
  assert.ok(Math.abs(k58 - 0.4257022233903075) < 1e-12);
  assert.ok(Math.abs(base - 3.0613298221119933) < 1e-12);
  assert.ok(base < 3.062);
  assert.ok(Math.abs(log2Base - 1.6141584865806022) < 1e-12);
  assert.ok(log2Base < 1.615);
  console.log(
    `[Theorem 3] Mod-2 KL(5/8) base = ${base.toFixed(10)} (< 3.062), log2(base) = ${log2Base.toFixed(10)} (< 1.615)`
  );
}

// ---------------------------------------------------------------------------
// 4. Verify Theorem 4: Supersingular inert torsion + CM split torsion
// ---------------------------------------------------------------------------
function ellipticPts(p, d) {
  const c = ((-432 * d * d) % p + p) % p;
  const pts = [[0, 0, true]];
  for (let x = 0; x < p; x++) {
    const rhs = (x * x * x + c) % p;
    if (rhs === 0) {
      pts.push([x, 0, false]);
    } else if (modPow(rhs, (p - 1) >> 1, p) === 1) {
      for (let y = 1; y <= (p - 1) >> 1; y++) {
        if ((y * y) % p === rhs) {
          pts.push([x, y, false], [x, p - y, false]);
          break;
        }
      }
    }
  }
  return pts;
}

function addPt(P, Q, p) {
  if (P[2]) return Q;
  if (Q[2]) return P;
  const [x1, y1] = P;
  const [x2, y2] = Q;
  if (x1 === x2 && (y1 + y2) % p === 0) return [0, 0, true];
  const lam =
    x1 === x2 && y1 === y2
      ? (((3 * x1 * x1) % p) * modPow(2 * y1, p - 2, p)) % p
      : (((y2 - y1 + p) % p) * modPow(x2 - x1, p - 2, p)) % p;
  const x3 = (lam * lam - x1 - x2 + 2 * p) % p;
  const y3 = (lam * (x1 - x3 + p) - y1 + p) % p;
  return [x3, y3, false];
}

function mulPt(k, P, p) {
  let R = [0, 0, true];
  let A = P;
  while (k > 0) {
    if (k & 1) R = addPt(R, A, p);
    A = addPt(A, A, p);
    k >>= 1;
  }
  return R;
}

function verifySupersingularAndSplitTorsion() {
  let inertCount = 0;
  let splitJCount = 0;
  let minInertCoeff = Infinity;
  let minSplitJCoeff = Infinity;

  for (let p = 5; p < 200; p++) {
    if (!isPrime(p)) continue;
    for (const d of [1, 2, 5, 7, 11]) {
      if (d % p === 0) continue;
      const pts = ellipticPts(p, d);
      let tor2 = 0, tor9 = 0, tor18 = 0;
      for (const P of pts) {
        if (mulPt(2, P, p)[2]) tor2++;
        if (mulPt(9, P, p)[2]) tor9++;
        if (mulPt(18, P, p)[2]) tor18++;
      }
      if (p % 3 === 2) {
        assert.equal(pts.length, p + 1);
        const g9 = (p + 1) % 9 === 0 ? 9 : 3;
        assert.equal(tor2, 2);
        assert.equal(tor9, g9);
        assert.equal(tor18, 2 * g9);
        const coeff = (3 * 324) / tor18;
        const expectedCoeff = (p + 1) % 9 === 0 ? 54 : 162;
        assert.equal(coeff, expectedCoeff);
        if (coeff < minInertCoeff) minInertCoeff = coeff;
        inertCount++;
      } else {
        // Check split prime in J (neither 2-torsion nor 9-torsion full)
        if (tor2 < 4 && tor9 < 81) {
          assert.equal(tor2, 1);
          assert.ok(tor9 <= 27);
          const coeff = (3 * 324) / tor18;
          assert.ok(coeff >= 36);
          if (coeff < minSplitJCoeff) minSplitJCoeff = coeff;
          splitJCount++;
        }
      }
    }
  }
  assert.equal(minInertCoeff, 54);
  assert.equal(minSplitJCoeff, 36);
  console.log(
    `[Theorem 4] Verified ${inertCount} inert supersingular curves (min coeff=${minInertCoeff}) and ${splitJCount} split J-curves (min coeff=${minSplitJCoeff})`
  );
}

verifyConicInversion();
verifyHeckeSplitting();
verifyMod2Packing();
verifySupersingularAndSplitTorsion();
console.log("ALL CHECKS PASSED");
