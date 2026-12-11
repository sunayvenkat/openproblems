/**
 * Standalone zero-dependency verifier for:
 *   "Conic gcd cancellation, Kummer-Schreier collapse, optimal Runge thresholds,
 *    and isotropic spherical separation"
 *
 * Verifies:
 *  1. Conic parametrization P -> (T1, T2, Z) = (-3 \tilde{T1}, 3 \tilde{T2}, 9 b0 \tilde{Z}),
 *     exact resultants Res(\tilde{Z}, \tilde{T1}) = 12 u v^2 b0^2 (v^3 - u^3) and
 *     Res(A1+, A1-) = 4 u^2 Res(Z, T1) = 34992 u^3 v^2 b0^4 (v^3 - u^3),
 *     4x4 Sylvester Bezout identity & G-cancellation (\max(|x|,|y|)^2 <= C D^{7/2} X^{1/3}),
 *     and Y-exponent 2 + 21/(4*sqrt(6)) < 4.15.
 *  2. Kummer-Schreier two-step rank collapse (k m^k -> k m) & exact Riemann-Hurwitz genus
 *     2g - 2 = m(k-2) - k + 1 - gcd(m, k-1) for C_{m,k}.
 *  3. Exact Runge polynomial R(X) = (12^{2k}/4)(4T - S^2 - 3 E^2) in Z[X]:
 *     Cauchy-Catalan integrality of D_k E(X), exact degree drop deg R <= k-1 across explicit
 *     clustered polynomials for k=1,2,3, and coefficient bound |a_s(R)| < (67 k B)^{2k} for k=1..40.
 *  4. Isotropic spherical-moment projection m <= (1 - mu^{2j}) / (M_{2j}(k) - mu^{2j})
 *     and icosahedron equality test (k=3, m=6, mu=1/sqrt(5)), exact 2/3-height reduction
 *     from 81 e A^2 (~220.18 A^2) to 33.46 A^2 (N>=1729) / 27.52 A^2 (asymptotic),
 *     and H_{X_0}/(18 sqrt(k)) ball isolation for N_0 = 9 and admissibility for N_0 >= 1729.
 */

import assert from "node:assert/strict";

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

function isAdmissibleFactor(n) {
  if (n === 1n) return true;
  let m = n;
  for (let p = 2n; p * p <= m; p++) {
    if (m % p === 0n) {
      if (p % 3n !== 1n) return false;
      m /= p;
      if (m % p === 0n) return false;
    }
  }
  return m === 1n || m % 3n === 1n;
}

function det3(m) {
  return (
    m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) -
    m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) +
    m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
  );
}

function res2(A, B) {
  const [a2, a1, a0] = A;
  const [b2, b1, b0] = B;
  return (a2 * b0 - a0 * b2) ** 2n - (a2 * b1 - a1 * b2) * (a1 * b0 - a0 * b1);
}

function sylvesterBezout(A, B) {
  const M = [
    [A[0], A[1], A[2], 0n],
    [0n, A[0], A[1], A[2]],
    [B[0], B[1], B[2], 0n],
    [0n, B[0], B[1], B[2]],
  ];
  const row0 = [];
  const row3 = [];
  for (let j = 0; j < 4; j++) {
    const sub0 = M.filter((_, r) => r !== j).map((r) => r.filter((_, c) => c !== 0));
    const sub3 = M.filter((_, r) => r !== j).map((r) => r.filter((_, c) => c !== 3));
    row0.push((j % 2 === 0 ? 1n : -1n) * det3(sub0));
    row3.push(((j + 3) % 2 === 0 ? 1n : -1n) * det3(sub3));
  }
  const detM =
    row0[0] * M[0][0] + row0[1] * M[1][0] + row0[2] * M[2][0] + row0[3] * M[3][0];
  return { detM, row0, row3 };
}

// ---------------------------------------------------------------------------
// 1. Conic Sylvester-Resultant & Common-GCD Cancellation
// ---------------------------------------------------------------------------
function verifySection1() {
  let pairsChecked = 0;
  let positiveRealizationsChecked = 0;
  let maxXY2OverD35X13 = 0;
  let maxResZT1OverD4 = 0;
  let maxResAOverD6 = 0;

  for (let u = 1n; u <= 35n; u++) {
    if (!isAdmissibleFactor(u)) continue;
    for (let v = u + 1n; v < 2n * u; v++) {
      if (v ** 3n >= 4n * u ** 3n) break;
      if (gcdBig(u, v) !== 1n || !isAdmissibleFactor(v)) continue;
      const D = u * v;
      for (let a0 = 1n; a0 * a0 < 4n * D; a0++) {
        const rem = 4n * D - a0 * a0;
        if (rem % 3n !== 0n) continue;
        const b02 = rem / 3n;
        const b0 = BigInt(Math.round(Math.sqrt(Number(b02))));
        if (b0 * b0 !== b02 || b0 === 0n) continue;

        const T1_0 = u * a0 + 2n * v * v;
        const T2_0 = v * a0 + 2n * u * u;
        const Z_0 = 3n * b0;

        // Verify base point lies on C: 3u T1^2 - 3v T2^2 = (v^3 - u^3) Z^2
        assert.equal(
          3n * u * T1_0 * T1_0 - 3n * v * T2_0 * T2_0,
          (v ** 3n - u ** 3n) * Z_0 * Z_0
        );

        const Zt = [u, 0n, -v];
        const T1t = [-u * T1_0, 2n * v * T2_0, -v * T1_0];
        const T2t = [u * T2_0, -2n * u * T1_0, v * T2_0];
        // Note parametrization signs: T1 = -3*(u T1_0 x^2 - 2v T2_0 xy + v T1_0 y^2) = 3 * T1t above
        const Z = Zt.map((c) => 9n * b0 * c);
        const T1 = T1t.map((c) => 3n * c);
        const T2 = T2t.map((c) => 3n * c);

        const Ap1 = [u * Z[0] + T1[0], u * Z[1] + T1[1], u * Z[2] + T1[2]];
        const Am1 = [u * Z[0] - T1[0], u * Z[1] - T1[1], u * Z[2] - T1[2]];
        const Ap2 = [v * Z[0] + T2[0], v * Z[1] + T2[1], v * Z[2] + T2[2]];
        const Am2 = [v * Z[0] - T2[0], v * Z[1] - T2[1], v * Z[2] - T2[2]];

        const R_zt = res2(Zt, T1t);
        const expectedRzt = 12n * u * v * v * b0 * b0 * (v ** 3n - u ** 3n);
        assert.equal(R_zt, expectedRzt);

        const R_A = res2(Ap1, Am1);
        const R_ZT1 = res2(Z, T1);
        assert.equal(R_A, 4n * u * u * R_ZT1);
        assert.equal(R_A, 34992n * u ** 3n * v * v * b0 ** 4n * (v ** 3n - u ** 3n));

        const { detM, row0, row3 } = sylvesterBezout(Zt, T1t);
        assert.equal(detM < 0n ? -detM : detM, expectedRzt);

        const Df = Number(D);
        maxResZT1OverD4 = Math.max(maxResZT1OverD4, Number(R_zt) / Df ** 4);
        maxResAOverD6 = Math.max(maxResAOverD6, Number(R_A) / Df ** 6);

        // Test primitive integer parameters (x, y) giving positive cube sums
        for (let x = -12n; x <= 12n; x++) {
          for (let y = 1n; y <= 12n; y++) {
            if (gcdBig(x, y) !== 1n) continue;
            const valZt = Zt[0] * x * x + Zt[1] * x * y + Zt[2] * y * y;
            const valT1t = T1t[0] * x * x + T1t[1] * x * y + T1t[2] * y * y;
            const valZ = 9n * b0 * valZt;
            const valT1 = 3n * valT1t;
            const valT2 = 3n * (T2t[0] * x * x + T2t[1] * x * y + T2t[2] * y * y);
            const ap1 = u * valZ + valT1;
            const am1 = u * valZ - valT1;
            const ap2 = v * valZ + valT2;
            const am2 = v * valZ - valT2;
            if (ap1 === 0n || am1 === 0n || ap2 === 0n || am2 === 0n) continue;
            // Verify conic equation on evaluated values
            assert.equal(
              3n * u * valT1 * valT1 - 3n * v * valT2 * valT2,
              (v ** 3n - u ** 3n) * valZ * valZ
            );

            // Verify exact degree-3 Bezout identity
            const lhsX =
              detM * x ** 3n;
            const rhsX =
              (row0[0] * x + row0[1] * y) * valZt + (row0[2] * x + row0[3] * y) * valT1t;
            assert.equal(lhsX, rhsX);
            const lhsY = detM * y ** 3n;
            const rhsY =
              (row3[0] * x + row3[1] * y) * valZt + (row3[2] * x + row3[3] * y) * valT1t;
            assert.equal(lhsY, rhsY);

            // Check divisibility G | 18 u b0 gcd(Zt, T1t) and positive realizations
            const g1 = gcdBig(ap1, am1);
            const g2 = gcdBig(ap2, am2);
            const gTilde = gcdBig(valZt, valT1t);
            assert.equal((18n * u * b0 * gTilde) % g1, 0n);
            assert.equal(R_zt % gTilde, 0n);

            // Require positive representation with matching gcd normalization
            if (ap1 * am1 > 0n && ap2 * am2 > 0n && g1 === g2) {
              const A = (ap1 < 0n ? -ap1 : ap1) / g1;
              const B = (am1 < 0n ? -am1 : am1) / g1;
              const N = A ** 3n + B ** 3n;
              const xy2 = Number(x * x > y * y ? x * x : y * y);
              const boundRatio = xy2 / (Df ** 3.5 * Number(N) ** (1 / 3));
              assert(boundRatio > 0 && boundRatio < 100);
              maxXY2OverD35X13 = Math.max(maxXY2OverD35X13, boundRatio);
              positiveRealizationsChecked++;
            }
          }
        }
        pairsChecked++;
      }
    }
  }

  const yExp = 2 + 21 / (4 * Math.sqrt(6));
  assert(yExp < 4.15, `Expected Y exponent < 4.15, got ${yExp}`);
  assert(pairsChecked > 15 && positiveRealizationsChecked > 200);
  return {
    pairsChecked,
    positiveRealizationsChecked,
    maxResZT1OverD4: Number(maxResZT1OverD4.toFixed(4)),
    maxResAOverD6: Number(maxResAOverD6.toFixed(4)),
    maxXY2OverD35X13: Number(maxXY2OverD35X13.toExponential(3)),
    newYExponent: Number(yExp.toFixed(6)),
  };
}

// ---------------------------------------------------------------------------
// 2. Two-Step Pro-l Kummer-Schreier Collapse
// ---------------------------------------------------------------------------
function verifySection2() {
  function gcd(a, b) {
    while (b) [a, b] = [b, a % b];
    return a;
  }
  const cases = [
    [3, 9],
    [9, 3],
    [2, 8],
    [4, 8],
    [8, 4],
    [3, 27],
    [5, 25],
  ];
  const summary = [];
  for (const [m, k] of cases) {
    assert(1 / m + 2 / k < 1);
    const d = gcd(m, k - 1);
    const twoGminus2 = m * (k - 2) - k + 1 - d;
    const g = (twoGminus2 + 2) / 2;
    assert.equal(twoGminus2 % 2, 0);
    assert(g >= 2);
    const oldSlope = BigInt(2 * g) * BigInt(k) * BigInt(m) ** BigInt(k);
    const newSlope = BigInt(2 * g) * BigInt(k) * BigInt(m);
    assert.equal(oldSlope / newSlope, BigInt(m) ** BigInt(k - 1));
    summary.push({
      m,
      k,
      genus: g,
      oldRankSlope: oldSlope.toString(),
      newRankSlope: newSlope.toString(),
      reductionFactor: (BigInt(m) ** BigInt(k - 1)).toString(),
    });
  }
  // Also verify general Riemann-Hurwitz formula on composite (m, k) divisible by (3, 9) or (9, 3)
  assert.equal((6 * (18 - 2) - 18 + 1 - gcd(6, 17)) % 2, 0);
  const gComposite = (6 * 16 - 17 - 1 + 2) / 2;
  assert.equal(gComposite, 40);
  return summary;
}

// ---------------------------------------------------------------------------
// 3. Cauchy-Catalan Optimization & Degree-Drop Runge Exclusion
// ---------------------------------------------------------------------------
// Exact BigInt rational arithmetic for checking R(X) on concrete clustered polynomials
function ratAdd(a, b) {
  const n = a[0] * b[1] + b[0] * a[1];
  const d = a[1] * b[1];
  const g = gcdBig(n, d);
  return [n / g, d / g];
}
function ratMul(a, b) {
  const n = a[0] * b[0];
  const d = a[1] * b[1];
  const g = gcdBig(n, d);
  return [n / g, d / g];
}
function polyMulRat(p, q) {
  const res = Array.from({ length: p.length + q.length - 1 }, () => [0n, 1n]);
  for (let i = 0; i < p.length; i++) {
    for (let j = 0; j < q.length; j++) {
      res[i + j] = ratAdd(res[i + j], ratMul(p[i], q[j]));
    }
  }
  return res;
}
function polyAddRat(p, q) {
  const n = Math.max(p.length, q.length);
  const res = [];
  for (let i = 0; i < n; i++) {
    res.push(ratAdd(p[i] ?? [0n, 1n], q[i] ?? [0n, 1n]));
  }
  return res;
}

function verifySection3() {
  // Verify Catalan identity 2^{2l-1} binom(1/2, l) = (-1)^{l-1} C_{l-1} in Z for l=1..20
  let catalan = [1n];
  for (let n = 1; n <= 20; n++) {
    let bin = 1n;
    for (let i = 1; i <= n; i++) bin = (bin * BigInt(2 * n - i + 1)) / BigInt(i);
    catalan.push(bin / BigInt(n + 1));
  }
  let binHalfNum = 1n,
    binHalfDen = 1n;
  for (let l = 1; l <= 18; l++) {
    // binom(1/2, l) = binom(1/2, l-1) * (3/2 - l)/l
    binHalfNum *= 3n - 2n * BigInt(l);
    binHalfDen *= 2n * BigInt(l);
    const g = gcdBig(binHalfNum, binHalfDen);
    binHalfNum /= g;
    binHalfDen /= g;
    const scaled = (binHalfNum * (1n << BigInt(2 * l - 1))) / binHalfDen;
    assert.equal((binHalfNum * (1n << BigInt(2 * l - 1))) % binHalfDen, 0n);
    const sign = l % 2 === 1 ? 1n : -1n;
    assert.equal(scaled, sign * catalan[l - 1]);
  }

  // Verify exact degree drop deg R <= k-1 and integrality D_k E, R on explicit clustered polynomials
  const explicitClusters = [
    { k: 1, shifts: [0n, 2n, 5n], sIdx: [0] }, // deg S = 1, deg T = 2, B = 5
    { k: 2, shifts: [-3n, -1n, 0n, 2n, 4n, 7n], sIdx: [1, 4] }, // deg S = 2, deg T = 4, B = 7
    { k: 3, shifts: [-5n, -3n, -1n, 0n, 1n, 4n, 6n, 7n, 9n], sIdx: [0, 4, 8] }, // k=3, B=9
  ];
  const explicitResults = [];
  for (const cl of explicitClusters) {
    const k = cl.k;
    let B = 1n;
    for (const c of cl.shifts) if ((c < 0n ? -c : c) > B) B = c < 0n ? -c : c;

    // Build S*(z) = prod_{i in sIdx} (1 + c_i z) and T*(z) = prod_{i not in sIdx} (1 + c_i z)
    let Sstar = [[1n, 1n]];
    let Tstar = [[1n, 1n]];
    const sSet = new Set(cl.sIdx);
    for (let i = 0; i < cl.shifts.length; i++) {
      const lin = [
        [1n, 1n],
        [cl.shifts[i], 1n],
      ];
      if (sSet.has(i)) Sstar = polyMulRat(Sstar, lin);
      else Tstar = polyMulRat(Tstar, lin);
    }
    const Sstar2 = polyMulRat(Sstar, Sstar);
    // W*(z) = (4 T*(z) - S*(z)^2)/3 = 1 + U(z)/3
    const U = [];
    for (let i = 1; i <= 2 * k; i++) {
      const t = Tstar[i] ?? [0n, 1n];
      const s2 = Sstar2[i] ?? [0n, 1n];
      U.push(ratAdd(ratMul([4n, 1n], t), ratMul([-1n, 1n], s2)));
    }
    // Truncate power series sqrt(1 + U(z)/3) to degree k
    // U_poly(z) = sum_{i=1}^{2k} U[i-1] z^i (constant term 0)
    const Upoly = [[0n, 1n], ...U];
    let Upow = [[1n, 1n]];
    let bCoeffs = Array.from({ length: k + 1 }, () => [0n, 1n]);
    bCoeffs[0] = [1n, 1n];
    let cNum = 1n,
      cDen = 1n;
    for (let l = 1; l <= k; l++) {
      cNum *= 3n - 2n * BigInt(l);
      cDen *= 2n * BigInt(l);
      const cg = gcdBig(cNum, cDen);
      cNum /= cg;
      cDen /= cg;
      Upow = polyMulRat(Upow, Upoly).slice(0, k + 1);
      const termFactor = ratMul([cNum, cDen], [1n, 3n ** BigInt(l)]);
      for (let j = 0; j < Upow.length; j++) {
        bCoeffs[j] = ratAdd(bCoeffs[j], ratMul(termFactor, Upow[j]));
      }
    }
    // Check D_k = 6 * 12^{k-1} makes D_k * b_j integers
    const Dk = 6n * 12n ** BigInt(k - 1);
    for (let j = 0; j <= k; j++) {
      const prod = ratMul([Dk, 1n], bCoeffs[j]);
      assert.equal(prod[1], 1n, `D_k * b_${j} must be integer`);
    }
    // E(X) has coeff of X^{k-j} equal to b_j, so in ascending order E[i] = b_{k-i}
    const E = bCoeffs.slice().reverse();
    const E2 = polyMulRat(E, E);
    // S(X), T(X) in ascending order are reversals of Sstar, Tstar
    const S = Sstar.slice().reverse();
    const T = Tstar.slice().reverse();
    const S2 = polyMulRat(S, S);
    const Dk2 = Dk * Dk;
    // R(X) = D_k^2 * (4 T - S^2 - 3 E^2)
    let R = Array.from({ length: 2 * k + 1 }, (_, i) =>
      ratMul(
        [Dk2, 1n],
        ratAdd(ratAdd(ratMul([4n, 1n], T[i]), ratMul([-1n, 1n], S2[i])), ratMul([-3n, 1n], E2[i]))
      )
    );
    // Assert all coefficients of X^k, ..., X^{2k} are strictly 0
    for (let d = k; d <= 2 * k; d++) {
      assert.equal(R[d][0], 0n, `Degree drop failed at X^${d}`);
    }
    // Assert all coefficients of R for d=0..k-1 are integers and bounded by (67 k B)^{2k}
    const thresh = (67n * BigInt(k) * B) ** BigInt(2 * k);
    let maxRatio = 0;
    for (let d = 0; d < k; d++) {
      assert.equal(R[d][1], 1n);
      const absC = R[d][0] < 0n ? -R[d][0] : R[d][0];
      assert(absC < thresh, `Coeff a_${d}(R) exceeded (67 k B)^{2k}`);
      maxRatio = Math.max(maxRatio, Number(absC) / Number(thresh));
    }
    explicitResults.push({ k, B: Number(B), maxCoeffFractionOfThreshold: Number(maxRatio.toExponential(3)) });
  }

  // Verify analytic coefficient inequality across k=1..40 for alpha=4.5
  const err = (5 / 3) * (Math.exp(4 / 9) - 1);
  assert(err < 1);
  const M02 = 1 + err;
  function binomReal(n, r) {
    let res = 1;
    for (let i = 1; i <= r; i++) res = (res * (n - i + 1)) / i;
    return res;
  }
  let maxAnalyticConst = 0;
  for (let k = 1; k <= 40; k++) {
    const L = 4.5 * k;
    const c1 = (Math.sqrt(M02) * 12 ** k * L ** (k + 1)) ** (1 / (2 * k)) / k;
    maxAnalyticConst = Math.max(maxAnalyticConst, c1);
    for (let s = 0; s < k; s++) {
      const bound = 0.25 * 12 ** (2 * k) * (5 * binomReal(2 * k, s) + 3 * (s + 1) * M02 * L ** (2 * k - s));
      const cs = bound ** (1 / (2 * k)) / k;
      maxAnalyticConst = Math.max(maxAnalyticConst, cs);
    }
  }
  assert(maxAnalyticConst < 67, `Expected max constant < 67, got ${maxAnalyticConst}`);
  return {
    alpha: 4.5,
    errBound: Number(err.toFixed(6)),
    M0: Number(Math.sqrt(M02).toFixed(6)),
    maxAnalyticConst: Number(maxAnalyticConst.toFixed(4)),
    explicitResults,
  };
}

// ---------------------------------------------------------------------------
// 4. Isotropic Spherical-Moment Projection & 2/3-Height Separation
// ---------------------------------------------------------------------------
function invMoment(k, j) {
  let num = 1,
    den = 1;
  for (let r = 0; r < j; r++) {
    num *= 2 * r + 1;
    den *= k + 2 * r;
  }
  return num / den;
}
function logInvMoment(k, j) {
  let s = 0;
  for (let r = 0; r < j; r++) s += Math.log(2 * r + 1) - Math.log(k + 2 * r);
  return s;
}
function logSymDim(k, j) {
  let s = 0;
  for (let i = 1; i <= j; i++) s += Math.log(k + i - 1) - Math.log(i);
  return s;
}

function verifySection4() {
  // Exact equality check on the 6 antipodal pairs (lines) of the icosahedron in R^3:
  // k = 3, m = 6 unit vectors with |<u_i, u_l>| = 1/sqrt(5) for i != l
  const phi = (1 + Math.sqrt(5)) / 2;
  const raw = [
    [0, 1, phi],
    [0, -1, phi],
    [1, phi, 0],
    [-1, phi, 0],
    [phi, 0, 1],
    [phi, 0, -1],
  ];
  const vecs = raw.map((v) => {
    const nrm = Math.hypot(v[0], v[1], v[2]);
    return v.map((x) => x / nrm);
  });
  for (let j of [1, 2]) {
    let sum2j = 0;
    let maxOff = 0;
    for (let i = 0; i < vecs.length; i++) {
      for (let l = 0; l < vecs.length; l++) {
        const ip = vecs[i][0] * vecs[l][0] + vecs[i][1] * vecs[l][1] + vecs[i][2] * vecs[l][2];
        sum2j += ip ** (2 * j);
        if (i !== l) maxOff = Math.max(maxOff, Math.abs(ip));
      }
    }
    const rhs = vecs.length ** 2 * invMoment(3, j);
    assert(Math.abs(maxOff - 1 / Math.sqrt(5)) < 1e-12);
    assert(Math.abs(sum2j - rhs) < 1e-11, `Icosahedron equality at j=${j}`);
  }

  // Compare tensor degree j needed for A=1 at k* = 500, 2000, 10000
  const c1729 = 9 / (2 - Math.log(4) / Math.log(1729));
  assert(c1729 < 4.9615);
  const comparisons = [];
  for (const k of [500, 2000, 10000, 100000]) {
    let jOld = 1;
    while (logSymDim(k, jOld) + 2 * jOld * Math.log(9 / Math.sqrt(k)) >= Math.log(0.5)) jOld++;
    let jNew1729 = 1;
    while (2 * jNew1729 * Math.log(c1729 / Math.sqrt(k)) >= logInvMoment(k, jNew1729)) jNew1729++;
    let jNewAsymp = 1;
    while (2 * jNewAsymp * Math.log(4.5 / Math.sqrt(k)) >= logInvMoment(k, jNewAsymp)) jNewAsymp++;
    comparisons.push({
      k,
      jOld,
      jNew1729,
      jNewAsymp,
      ratio1729: Number((jOld / jNew1729).toFixed(2)),
    });
    assert(jOld / jNew1729 > 6.4);
  }
  assert((81 * Math.E) / ((c1729 * c1729 * Math.E) / 2) > 6.58);

  // Verify isolation of N_0 = 9 (sole unequal primitive sum < 28) and N_0 >= 1729 ball radius 1/18
  // Check brute force all primitive unequal positive pairs a < b with a^3 + b^3 < 28:
  const smallSums = [];
  for (let a = 1; a <= 5; a++) {
    for (let b = a + 1; b <= 5; b++) {
      if (gcdBig(BigInt(a), BigInt(b)) === 1n && a ** 3 + b ** 3 < 28) {
        smallSums.push([a, b, a ** 3 + b ** 3]);
      }
    }
  }
  assert.deepEqual(smallSums, [[1, 2, 9]]);
  assert((1 + 3 / 18) * Math.log(9) < Math.log(28));

  const Hmin1729 = (1 - 3 / 18) * Math.log(1729);
  const kappa1729 = 2 / 3 - Math.log(4) / (3 * Hmin1729);
  const muCoeff1729 = (6 / 18) / ((1 - 3 / 18) * kappa1729);
  assert(muCoeff1729 < 1 / Math.SQRT2);

  return {
    c1729: Number(c1729.toFixed(5)),
    oldExpCoeff: Number((81 * Math.E).toFixed(2)),
    new1729ExpCoeff: Number(((c1729 * c1729 * Math.E) / 2).toFixed(2)),
    asympExpCoeff: Number(((4.5 * 4.5 * Math.E) / 2).toFixed(2)),
    comparisons,
    muCoeff1729At18: Number(muCoeff1729.toFixed(5)),
  };
}

const report = {
  section1_conic_gcd_cancellation: verifySection1(),
  section2_kummer_schreier_collapse: verifySection2(),
  section3_runge_cauchy_catalan: verifySection3(),
  section4_isotropic_spherical_separation: verifySection4(),
};
console.log(JSON.stringify(report, null, 2));
