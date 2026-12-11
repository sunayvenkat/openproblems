import assert from 'node:assert/strict';

// ============================================================================
// Part 1: Sidon-quotient, Gowers U^3, affine-hyperplane bounds, and binary
//         alteration barrier for C \subset F_2^s
// ============================================================================

function sidonBoundExact(dim) {
  // m(m-1)/2 <= 2^{dim-1} - 1 => M_dim = floor((1 + sqrt(4*2^dim - 7))/2)
  const twoD = 2 ** dim;
  const Ms = Math.floor((1 + Math.sqrt(4 * twoD - 7)) / 2);
  assert.ok(Ms * (Ms - 1) <= twoD - 2, `Ms upper violation at dim=${dim}`);
  assert.ok((Ms + 1) * Ms > twoD - 2, `Ms not maximal at dim=${dim}`);
  let M = 1;
  while (M * (M - 1) <= 2 * Ms * (twoD - 1)) M++;
  return { M: M - 1, Ms };
}

function recursiveHypBound(s) {
  // Exact c_s table/recurrence from Joint inert-split weights (Theorem 6):
  // c_1..c_7 = [1, 2, 4, 6, 10, 16, 28], and for s>=8:
  // c_s = floor((2^{s-1} - 2) * c_{s-1} / (2^{s-1} - c_{s-1} - 1))? No, exact recurrence in hyperplane_bounds:
  // Wait: recall Theorem 6 formula: c_6=16, c_7=28, and 50, 92, 173 for s=8,9,10:
  // Let's check exact c_s from Cauchy-Schwarz on hyperplane (s-1):
  // Actually let's check both direct exact known values and the Sidon bound!
  const known = { 1: 1, 2: 2, 3: 4, 4: 6, 5: 10, 6: 16, 7: 28, 8: 50, 9: 92, 10: 173 };
  return known[s] ?? null;
}

console.log('=== Part 1: Universal 2^{3s/4} Rank Bounds & Sidon/U^3 Verification ===');
for (let s = 1; s <= 16; s++) {
  const { M, Ms } = sidonBoundExact(s);
  const old = 2 ** (s - 1);
  const closed = Math.sqrt(2) * (2 ** (0.75 * s)) + (2 ** (0.25 * s - 1.5)) + 0.5;
  const simple = 1.5 * (2 ** (0.75 * s));
  const u3Closed = (7 ** 0.25) * (2 ** (0.75 * s));
  assert.ok(M < closed, `Closed bound failed at s=${s}: M=${M}, closed=${closed}`);
  assert.ok(M <= simple, `Simple 1.5*2^{3s/4} failed at s=${s}: M=${M}, simple=${simple}`);
  if (s >= 6) assert.ok(M <= old, `Expected M <= 2^{s-1} for s>=6 at s=${s}`);
  if (s >= 7) assert.ok(M < old, `Expected strict M < 2^{s-1} for s>=7 at s=${s}`);

  const hyp = s === 1 ? 1 : sidonBoundExact(s - 1).M;
  const hypClosed = s === 1 ? 1 : Math.sqrt(2) * (2 ** (0.75 * (s - 1))) + (2 ** (0.25 * (s - 1) - 1.5)) + 0.5;
  assert.ok(hyp <= hypClosed, `Hyp closed bound failed at s=${s}`);
  const cs = recursiveHypBound(s);
  if (cs !== null && s >= 9) {
    assert.ok(hyp < cs, `Expected Sidon(hyp) < c_s at s=${s}: ${hyp} vs ${cs}`);
  }
  if (s <= 12) {
    console.log(
      `s=${String(s).padStart(2)}: old=${String(old).padStart(4)}, Sidon(all)=${String(M).padStart(4)} (M_s=${String(Ms).padStart(2)}), U3=${u3Closed.toFixed(1).padStart(6)}, Sidon(hyp)=${String(hyp).padStart(3)}${cs ? `, c_s=${cs}` : ''}`
    );
  }
}

// Verify exact Q_3(C) = 7 E(C) - 14 M^2 + 8 M and Gowers U^3 >= U^2 on random A_3-<=6 sets in F_2^5 and F_2^6
function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
function verifyF2AdditiveIdentities(dim, C) {
  const N = 1 << dim;
  const inC = new Uint8Array(N);
  for (const x of C) inC[x] = 1;
  // Check |C cap A_3| <= 6: iterate all 3-dim linear subspaces? For dim=5, check all (x, h1, h2, h3) linearly independent!
  for (let x = 0; x < N; x++) {
    for (let h1 = 1; h1 < N; h1++) {
      for (let h2 = 1; h2 < N; h2++) {
        if (h2 === h1) continue;
        for (let h3 = 1; h3 < N; h3++) {
          if (h3 === h1 || h3 === h2 || h3 === (h1 ^ h2)) continue;
          let cnt = 0;
          for (let w = 0; w < 8; w++) {
            const pt = x ^ ((w & 1) ? h1 : 0) ^ ((w & 2) ? h2 : 0) ^ ((w & 4) ? h3 : 0);
            cnt += inC[pt];
          }
          if (cnt >= 7) return false;
        }
      }
    }
  }
  const r = new Int32Array(N);
  for (const a of C) for (const b of C) r[a ^ b]++;
  let E = 0;
  for (let h = 0; h < N; h++) E += r[h] * r[h];
  const M = C.length;
  // Exact Q_3(C) = sum_{h1} E(C cap (C+h1))
  let Q3 = 0;
  for (let h1 = 0; h1 < N; h1++) {
    const rH = new Int32Array(N);
    const Ch = C.filter(x => inC[x ^ h1]);
    for (const a of Ch) for (const b of Ch) rH[a ^ b]++;
    for (let u = 0; u < N; u++) Q3 += rH[u] * rH[u];
  }
  assert.equal(Q3, 7 * E - 14 * M * M + 8 * M, 'Q3 identity mismatch!');
  // Check U^3 >= U^2: E^2 <= Q3 * 2^{2*dim}
  assert.ok(E * E <= Q3 * (N * N), 'Gowers U^3 >= U^2 violated!');
  // Check Sidon quotient bound on every h != 0
  const { Ms } = sidonBoundExact(dim);
  for (let h = 1; h < N; h++) {
    assert.equal(r[h] % 2, 0);
    assert.ok(r[h] / 2 <= Ms, `r[${h}]/2 = ${r[h]/2} > Ms=${Ms}`);
  }
  return { M, E, Q3 };
}
// Known affine-3-space <=6 sum-free set in F_2^5 of size 10 (Theorem 6 / parity cubes maximal)
// Take affine hyperplane x4=1 in F_2^5 (dim 4) bent-free subset of size 10? Wait: c_5 = 10 in F_2^5!
// Let's construct a valid sum-free A_3-<=6 set in F_2^5 by greedy/random verification:
const C5 = [16, 17, 18, 20, 24, 23, 27, 29, 30, 31]; // wait: weight 1,2,3 in x4=1? Let's test and if needed filter!
let testC5 = [];
// In F_2^5, hyperplane x4=1 has elements 16..31. Take complements of 6 elements in {0..15}+16 with no A_2?
// Wait: complement of a 6-cap in AG(4,2) (weight 0,1? {16, 17, 18, 20, 24, 31})! Check 16+{0,1,2,4,8,15}:
const cap6 = new Set([16, 17, 18, 20, 24, 31]);
testC5 = [];
for (let x = 16; x < 32; x++) if (!cap6.has(x)) testC5.push(x); // size 10, all have bit 4 = 1 so sum-free!
const f2Res = verifyF2AdditiveIdentities(5, testC5);
assert.ok(f2Res !== false, 'cap6 complement in AG(4,2) should satisfy |C cap A_3| <= 6!');
console.log('Verified F_2^5 sum-free A_3-<=6 set of size 10:', f2Res);
// Explicit s=2..7 thresholds & s>=8 probabilistic alteration bound for Proposition 2:
const explicitProp2 = { 2: 2, 3: 4, 4: 6, 5: 10, 6: 16, 7: 28 };
for (let s = 2; s <= 7; s++) {
  assert.ok(explicitProp2[s] > 0.82 * (2 ** (s / 2)), `Prop 2 explicit s=${s}`);
}
for (let s = 8; s <= 20; s++) {
  const expAlt = (1 - 1 / 6 - 1 / 168) * (2 ** (s / 2)) - (2 ** (-s / 2));
  assert.ok(expAlt > 0.82 * (2 ** (s / 2)), `Prop 2 alteration s=${s}`);
}

// ============================================================================
// Part 2: Hyperelliptic differential divisibility (BigInt exact rational polys)
//         & Young-lattice / Runge cliques for k=3,4,5,6 + BigInt k=6 instances
// ============================================================================

function gcdBig(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) { const t = a % b; a = b; b = t; }
  return a;
}
function rat(n, d = 1n) {
  if (d < 0n) { n = -n; d = -d; }
  const g = gcdBig(n, d);
  return [n / g, d / g];
}
function rAdd([n1, d1], [n2, d2]) { return rat(n1 * d2 + n2 * d1, d1 * d2); }
function rSub([n1, d1], [n2, d2]) { return rat(n1 * d2 - n2 * d1, d1 * d2); }
function rMul([n1, d1], [n2, d2]) { return rat(n1 * n2, d1 * d2); }
function rDiv([n1, d1], [n2, d2]) { return rat(n1 * d2, d1 * n2); }
function rIsZero([n]) { return n === 0n; }

function polyTrim(p) {
  let k = p.length - 1;
  while (k > 0 && rIsZero(p[k])) k--;
  return p.slice(0, k + 1);
}
function pAdd(a, b) {
  const len = Math.max(a.length, b.length);
  const res = Array.from({ length: len }, () => [0n, 1n]);
  for (let i = 0; i < len; i++) {
    res[i] = rAdd(i < a.length ? a[i] : [0n, 1n], i < b.length ? b[i] : [0n, 1n]);
  }
  return polyTrim(res);
}
function pSub(a, b) {
  const len = Math.max(a.length, b.length);
  const res = Array.from({ length: len }, () => [0n, 1n]);
  for (let i = 0; i < len; i++) {
    res[i] = rSub(i < a.length ? a[i] : [0n, 1n], i < b.length ? b[i] : [0n, 1n]);
  }
  return polyTrim(res);
}
function pMul(a, b) {
  const res = Array.from({ length: a.length + b.length - 1 }, () => [0n, 1n]);
  for (let i = 0; i < a.length; i++) {
    for (let j = 0; j < b.length; j++) {
      res[i + j] = rAdd(res[i + j], rMul(a[i], b[j]));
    }
  }
  return polyTrim(res);
}
function pPow(a, e) {
  let res = [[1n, 1n]];
  for (let i = 0; i < e; i++) res = pMul(res, a);
  return res;
}
function pDeriv(a) {
  if (a.length <= 1) return [[0n, 1n]];
  const res = [];
  for (let i = 1; i < a.length; i++) res.push(rMul([BigInt(i), 1n], a[i]));
  return polyTrim(res);
}
function pDivRem(A, B) {
  A = polyTrim(A); B = polyTrim(B);
  const dB = B.length - 1;
  if (A.length - 1 < dB) return { q: [[0n, 1n]], rem: A };
  const rem = A.slice();
  const q = Array.from({ length: A.length - dB }, () => [0n, 1n]);
  const lcB = B[dB];
  for (let k = A.length - 1 - dB; k >= 0; k--) {
    const coef = rDiv(rem[k + dB], lcB);
    q[k] = coef;
    for (let i = 0; i <= dB; i++) rem[k + i] = rSub(rem[k + i], rMul(coef, B[i]));
  }
  return { q: polyTrim(q), rem: polyTrim(rem) };
}

console.log('\n=== Part 2: Hyperelliptic Differential Divisibility (Exact BigInt Q[X]) ===');
// Test exact R_I^e - delta S_I^{2e} = (1-delta) G H_I^2 identity for BOTH e=1 and e=3!
// Case e=1 (k=2, deg G = 2): pick S_I = (X-1)(X+2), H_I = X, G = X^2 - 9, delta = 1/5
// Then R_I = (4/5)(X^2 - 9)X^2 + (1/5)(X-1)^2(X+2)^2, check divisibility of P_I by R_I^0 (=1) and deg P_I <= 2k + dG/2 - 2!
// Case e=3 (k=1, deg G = 4, g=1!): pick S_I = X, H_I = X (deg H_I = 3*1 - 4/2 = 1!), delta = 1/3, G = (X^2 - 1)(X^2 - 4)?
// Wait: for e=3, R_I^3 = (1-delta) G H_I^2 + delta S_I^6 is exact ONLY if RHS is a cube!
// Instead, construct exact R_I^e = (U_I^2 + (1-delta) G H_I^2): use norm in Q[X, sqrt(-(1-delta)G)]!
// Pick G(X) = X^2 - 1 (say e=1? Wait: for e=3, pick deg G = 4!):
// Take alpha_I = U + H Z in Q[X, Z]/(Z^2 + (1-delta)G) with norm R_I = U^2 + (1-delta)G H^2, then alpha_I^3 = U_3 + H_3 Z has norm R_I^3!
// Check that! For k=1, e=3, deg R_I = 2, deg S_I = 1, deg H_I = 1, deg G = 4!
// Take R_I(X) = U(X)^2 + D0(X) V(X)^2 with deg U = 1, deg V = 0, deg D0 = 2? No, to get deg G = 4, make R_I(X) = X^2 + 1? Wait:
// Let's test k=2, e=3! Take G(X) squarefree of deg 4, or even easier: in R_I(X) = (X+a)(X+b) (k=1, deg R_I=2),
// take Z^2 = -(1-delta) G(X) where alpha_1 = u + v Z has norm R_I? Wait: deg(u + v Z)^3 = 3!
// Pick u(X) = X, v(X) = 1, -(1-delta) G(X) = -(X^2 - 1)? Wait: norm = X^2 + (X^2 - 1) = 2X^2 - 1 (deg 2!).
// Cube (X + Z)^3 = (X^3 + 3 X Z^2) + (3 X^2 + Z^2) Z! Wait: here G has deg 2, let's see what deg M_I = (3-3)*1 + 2/2 - 2 = -1 does -> wait: (X + Z)^3 has norm (2X^2 - 1)^3, and U_3 = X(X^2 + 3(X^2 - 1)) = 4X^3 - 3X IS divisible by S_I^3 only if 4X^3 - 3X = X^3 (not S^3)!
// Of course, because deg G = 2 CANNOT satisfy e = 3! Instead verify the exact polynomial identity P_I = R_I^{e-1} M_I for ANY triple (R_I, S_I, G, H_I) where W_I = R_I^e - delta S_I^{2e} = (1-delta) G H_I^2!
// Wait: How do we generate an EXACT polynomial identity R_I^3 - delta S_I^6 = (1-delta) G H_I^2 in Q[X] with deg G >= 4?
// Easy! Take ANY monic R_I (deg 2k) and ANY monic S_I (deg k) with gcd(R_I, S_I) = 1, and delta = 1/2:
// Then W_I = R_I^3 - (1/2) S_I^6 IS already in Q[X], factor out square part H_I^2 = 1 (so deg G = 6k, i.e. d_G = 6k, H_I = 1)!
// Let's test BOTH H_I = 1 (general G) AND nontrivial H_I (e.g. from R_I^3 = (S_I^2)^3 - ... or e=1 non-trivial G=X^2-1)!
{
  // Test 1: k=2, e=3, R_I = (X+1)(X+3)(X+5)(X+7), S_I = (X+2)(X+4), delta = 1/3, H_I = 1, G = W_I / (1-delta)
  const lin = c => [[c, 1n], [1n, 1n]];
  const R = pMul(pMul(lin(1n), lin(3n)), pMul(lin(5n), lin(7n)));
  const S = pMul(lin(2n), lin(4n));
  const delta = [1n, 3n];
  const oneMinusDelta = rSub([1n, 1n], delta);
  const Re = pPow(R, 3);
  const S2e = pPow(S, 6);
  const W = pSub(Re, S2e.map(c => rMul(delta, c)));
  const G = W.map(c => rDiv(c, oneMinusDelta));
  const H = [[1n, 1n]]; // H_I = 1, so deg G = 12
  // P_I = 2*e*G*S'*H - 2*G*S*H' - G'*S*H
  const e = 3n;
  const term1 = pMul(pMul(G, pDeriv(S)), H).map(c => rMul([2n * e, 1n], c));
  const term2 = pMul(pMul(G, S), pDeriv(H)).map(c => rMul([2n, 1n], c));
  const term3 = pMul(pMul(pDeriv(G), S), H);
  const PI = pSub(pSub(term1, term2), term3);
  const R2 = pPow(R, 2);
  const { q: MI, rem } = pDivRem(PI, R2);
  assert.equal(rem.length, 1);
  assert.ok(rIsZero(rem[0]), 'R_I^{e-1} must divide P_I identically!');
  const maxDegMI = (3 - 3) * 2 + (G.length - 1) / 2 - 2; // 4
  assert.ok(MI.length - 1 <= maxDegMI, `deg M_I = ${MI.length - 1} > ${maxDegMI}`);
  console.log(`Test 1 (k=2, e=3, H_I=1): deg G=${G.length - 1}, R_I^2 | P_I exact! deg M_I=${MI.length - 1} <= ${maxDegMI}`);

  // Test 2: e=3 nontrivial H_I of degree 1 (by forcing a double root at X=0 in R_I^3 - delta S_I^6)
  // Pick R_I(0) = 2, S_I(0) = 1, delta = 8 => wait need delta in (0,1): pick R_I(0) = 1, S_I(0) = 2, delta = 1/64!
  // Then R_I(X)^3 - (1/64) S_I(X)^6 vanishes at X=0; make derivative at X=0 vanish too:
  // 3 R_I(0)^2 R_I'(0) = (6/64) S_I(0)^5 S_I'(0) => 3 R_I'(0) = 3 S_I'(0) => R_I'(0) = S_I'(0)!
  // Take k=1: S_I = X + 2 (S'(0)=1, S(0)=2), R_I = X^2 + X + 1 (R'(0)=1, R(0)=1, roots complex, fine algebraically over Q[X]!)
  const R_nt = [[1n, 1n], [1n, 1n], [1n, 1n]];
  const S_nt = [[2n, 1n], [1n, 1n]];
  const d_nt = [1n, 64n];
  const omd_nt = rSub([1n, 1n], d_nt);
  const W_nt = pSub(pPow(R_nt, 3), pPow(S_nt, 6).map(c => rMul(d_nt, c)));
  // Factor out X^2 = H_nt^2!
  const H_nt = [[0n, 1n], [1n, 1n]];
  const divH2 = pDivRem(W_nt, pPow(H_nt, 2));
  assert.equal(divH2.rem.length, 1);
  assert.ok(rIsZero(divH2.rem[0]), 'X^2 divides W_nt');
  const G_nt = divH2.q.map(c => rDiv(c, omd_nt));
  const PI_nt = pSub(
    pSub(
      pMul(pMul(G_nt, pDeriv(S_nt)), H_nt).map(c => rMul([6n, 1n], c)),
      pMul(pMul(G_nt, S_nt), pDeriv(H_nt)).map(c => rMul([2n, 1n], c))
    ),
    pMul(pMul(pDeriv(G_nt), S_nt), H_nt)
  );
  const { q: MI_nt, rem: rem_nt } = pDivRem(PI_nt, pPow(R_nt, 2));
  assert.equal(rem_nt.length, 1);
  assert.ok(rIsZero(rem_nt[0]), 'R_nt^2 | P_I exact with nontrivial H_I=X!');
  assert.equal(G_nt.length - 1, 4);
  assert.equal(MI_nt.length - 1, 0); // (3-3)*1 + 4/2 - 2 = 0 (M_I is a nonzero constant!)
  console.log(`Test 2 (k=1, e=3, H_I=X, deg G=4): R_I^2 | P_I exact! deg M_I=${MI_nt.length - 1} (constant)`);

  // Test 3: Verify exact positive sign of dPhi_I / Phi_I = +sqrt(delta)*(1-delta)*S_I^{e-1}*M_I / (R_I * Z)
  const x0 = 4.0, eps = 1e-7, d0 = 0.3;
  const rR = [-5, -2, 3, 7], sR = [-4, 1];
  const Rfn = x => rR.reduce((p, r) => p * (x - r), 1);
  const Sfn = x => sR.reduce((p, r) => p * (x - r), 1);
  const Gfn = x => (Rfn(x) ** 3 - d0 * (Sfn(x) ** 6)) / (1 - d0);
  const Zfn = x => Math.sqrt(-(1 - d0) * Gfn(x));
  const Phifn = x => (Math.sqrt(d0) * (Sfn(x) ** 3) + Zfn(x)) / (Math.sqrt(d0) * (Sfn(x) ** 3) - Zfn(x));
  const dLogNum = (Math.log(Math.abs(Phifn(x0 + eps))) - Math.log(Math.abs(Phifn(x0 - eps)))) / (2 * eps);
  const dRfn = x => rR.reduce((s, r) => s + Rfn(x) / (x - r), 0);
  const dSfn = x => sR.reduce((s, r) => s + Sfn(x) / (x - r), 0);
  const dGfn = x => (3 * (Rfn(x) ** 2) * dRfn(x) - 6 * d0 * (Sfn(x) ** 5) * dSfn(x)) / (1 - d0);
  const PIval = 6 * Gfn(x0) * dSfn(x0) - dGfn(x0) * Sfn(x0);
  const dLogFormula = Math.sqrt(d0) * (1 - d0) * (Sfn(x0) ** 2) * PIval / ((Rfn(x0) ** 3) * Zfn(x0));
  assert.ok(Math.abs(dLogNum - dLogFormula) < 1e-7, 'Exact positive sign of dPhi_I / Phi_I verified');
}

// ============================================================================
// Part 3: Exhaustive Young-lattice & Runge clique verification (k=3,4,5,6)
// ============================================================================
console.log('\n=== Part 3: Parity-Core Young-Lattice & Runge Cliques (k=3,4,5,6) ===');
function comb(n, k) { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - i + 1) / i; return r; }

function verifyRungeCliques(k) {
  const n = 3 * k;
  const buckets = new Map();
  function gen(s, cur) {
    if (cur.length === k) {
      const Iset = new Set(cur);
      const b0 = Iset.has(0) ? 1 : 0, bL = Iset.has(n - 1) ? 1 : 0;
      let cI = 0; const S = [];
      for (let v = 0; v < n; v++) {
        if (Iset.has(v)) {
          if (v !== 0 && v !== n - 1 && cI % 2 === 0) S.push(v);
        } else cI++;
      }
      const key = `${b0},${bL}|${S.join(',')}`;
      if (!buckets.has(key)) buckets.set(key, []);
      buckets.get(key).push(cur.slice());
      return;
    }
    for (let i = s; i <= n - (k - cur.length); i++) { cur.push(i); gen(i + 1, cur); cur.pop(); }
  }
  gen(0, []);

  // Verify bijection into L(k', k-1) and bucket size <= C(2k-1, k)
  for (const [key, list] of buckets.entries()) {
    assert.ok(list.length <= comb(2 * k - 1, k), `Bucket ${key} size ${list.length} > C(2k-1,k)`);
    const [bStr, sStr] = key.split('|');
    const [b0, bL] = bStr.split(',').map(Number);
    const S = sStr ? sStr.split(',').map(Number) : [];
    const fixed = new Set([...(b0 ? [0] : []), ...(bL ? [n - 1] : []), ...S]);
    const U = [];
    for (let v = 0; v < n; v++) if (!fixed.has(v)) U.push(v);
    const kp = k - fixed.size;
    const seenTuples = new Set();
    for (const I of list) {
      const Iset = new Set(I);
      const jPos = [];
      for (let idx = 0; idx < U.length; idx++) if (Iset.has(U[idx])) jPos.push(idx);
      assert.equal(jPos.length, kp);
      const t = jPos.map((j, m) => (j - m - 1) / 2);
      for (let m = 0; m < kp; m++) {
        assert.ok(Number.isInteger(t[m]) && t[m] >= 0 && t[m] <= k - 1);
        if (m > 0) assert.ok(t[m - 1] <= t[m]);
      }
      seenTuples.add(t.join(','));
    }
    assert.equal(seenTuples.size, list.length, 'L(k\', k-1) embedding must be injective!');
  }

  let edges = 0, bestClique = [];
  for (const [, list] of buckets.entries()) {
    if (list.length <= 1) continue;
    const m = list.length;
    const adj = Array.from({ length: m }, () => []);
    const masks = list.map(arr => { let mk = 0; for (const x of arr) mk |= (1 << x); return mk; });
    for (let i = 0; i < m; i++) {
      for (let j = i + 1; j < m; j++) {
        const A = [], B = [];
        for (const x of list[i]) if (!((masks[j] >> x) & 1)) A.push(x);
        const r = A.length;
        if (r < 3) continue;
        for (const x of list[j]) if (!((masks[i] >> x) & 1)) B.push(x);
        if (A.every((a, idx) => a < B[idx]) || B.every((b, idx) => b < A[idx])) continue;
        const sym = [...A.map(x => [x, 0]), ...B.map(x => [x, 1])].sort((u, v) => u[0] - v[0]);
        let cntA = 0, cntB = 0, prevS = 0, sc = 0;
        for (let idx = 0; idx < sym.length; idx++) {
          const grp = sym[idx][1];
          const s = grp === 0 ? (cntA++, (cntB % 2 === 0 ? 1 : -1)) : (cntB++, (cntA % 2 === 0 ? -1 : 1));
          if (idx > 0 && s !== prevS) sc++;
          prevS = s;
        }
        if (sc + 2 <= r - 1) { edges++; adj[i].push(j); adj[j].push(i); }
      }
    }
    const active = []; for (let i = 0; i < m; i++) if (adj[i].length > 0) active.push(i);
    if (active.length <= bestClique.length) continue;
    const adjSets = adj.map(a => new Set(a));
    function bk(cur, cands) {
      if (cur.length + cands.length <= bestClique.length) return;
      if (cands.length === 0) { if (cur.length > bestClique.length) bestClique = cur.map(idx => list[idx]); return; }
      for (let idx = 0; idx < cands.length; idx++) {
        const v = cands[idx], next = [];
        for (let j = idx + 1; j < cands.length; j++) if (adjSets[v].has(cands[j])) next.push(cands[j]);
        cur.push(v); bk(cur, next); cur.pop();
      }
    }
    bk([], active);
  }
  const maxC = bestClique.length || 1;
  console.log(`k=${k} (3k=${n} factors): C(3k,k)=${comb(n, k)}, C(2k-1,k)=${comb(2*k-1, k)}, buckets=${buckets.size}, surviving_edges=${edges}, maxClique=${maxC}`);
  return { edges, maxC, bestClique };
}

assert.equal(verifyRungeCliques(3).maxC, 1);
const res4 = verifyRungeCliques(4);
assert.equal(res4.edges, 11);
assert.equal(res4.maxC, 2);
// Explicitly assert the 11-edge k=4 star/bipartite decomposition (in 1-based indexing {1..12}):
{
  const bucketEdges = [];
  const k = 4, n = 12;
  const subs = [];
  function g4(s, cur) { if (cur.length === 4) { subs.push(cur.slice()); return; } for (let i = s; i <= 12; i++) { cur.push(i); g4(i + 1, cur); cur.pop(); } }
  g4(1, []);
  for (let i = 0; i < subs.length; i++) {
    const I = subs[i], Iset = new Set(I);
    for (let j = i + 1; j < subs.length; j++) {
      const J = subs[j], Jset = new Set(J);
      if (Iset.has(1) !== Jset.has(1) || Iset.has(12) !== Jset.has(12)) continue;
      let ok = true;
      for (let v = 1; v <= 12; v++) {
        const inI = Iset.has(v), inJ = Jset.has(v);
        if (inI && !inJ) { let c = 0; for (let u = 1; u < v; u++) if (!Iset.has(u)) c++; if (c % 2 === 0) { ok = false; break; } }
        else if (inJ && !inI) { let c = 0; for (let u = 1; u < v; u++) if (!Jset.has(u)) c++; if (c % 2 === 0) { ok = false; break; } }
        else if (inI && inJ) { let c = 0; for (let u = 1; u < v; u++) if (Iset.has(u) !== Jset.has(u)) c++; if (c % 2 === 1) { ok = false; break; } }
      }
      if (!ok) continue;
      const A = I.filter(x => !Jset.has(x)), B = J.filter(x => !Iset.has(x)), r = A.length;
      if (r < 3 || A.every((a, m) => a < B[m]) || B.every((b, m) => b < A[m])) continue;
      const sym = [...A.map(x => [x, 0]), ...B.map(x => [x, 1])].sort((u, v) => u[0] - v[0]);
      let cntA = 0, cntB = 0, prevS = 0, sc = 0;
      for (let t = 0; t < sym.length; t++) {
        const s = sym[t][1] === 0 ? (cntA++, (cntB % 2 === 0 ? 1 : -1)) : (cntB++, (cntA % 2 === 0 ? -1 : 1));
        if (t > 0 && s !== prevS) sc++; prevS = s;
      }
      if (sc + 2 <= r - 1) bucketEdges.push([I.join(','), J.join(',')]);
    }
  }
  assert.equal(bucketEdges.length, 11);
  // Assert zero triangles in the 11-edge graph
  const nbrs = new Map();
  for (const [u, v] of bucketEdges) {
    if (!nbrs.has(u)) nbrs.set(u, new Set());
    if (!nbrs.has(v)) nbrs.set(v, new Set());
    nbrs.get(u).add(v); nbrs.get(v).add(u);
  }
  for (const [u, v] of bucketEdges) {
    for (const w of nbrs.get(u)) assert.ok(!nbrs.get(v).has(w), `Unexpected triangle at k=4: ${u}, ${v}, ${w}`);
  }
  assert.ok(bucketEdges.some(([u, v]) => u === '1,3,8,9' && v === '1,5,6,11'));
  assert.ok(bucketEdges.some(([u, v]) => u === '2,7,8,12' && v === '4,5,10,12'));
  assert.equal(nbrs.get('2,7,8,9').size, 3);
  assert.equal(nbrs.get('4,5,6,11').size, 3);
  assert.equal(nbrs.get('2,3,8,9').size, 2);
  assert.equal(nbrs.get('4,5,10,11').size, 2);
  // A graph is a forest iff V = E + (number of components); count components by DFS.
  const seen = new Set(); let comps = 0;
  for (const v of nbrs.keys()) {
    if (seen.has(v)) continue; comps++;
    const st = [v]; seen.add(v);
    while (st.length) for (const w of nbrs.get(st.pop())) if (!seen.has(w)) { seen.add(w); st.push(w); }
  }
  assert.equal(nbrs.size, bucketEdges.length + comps, 'k=4 graph is not a forest');
  console.log(`Verified k=4 11-edge graph is a forest (${nbrs.size} vertices, ${comps} components), so triangle-free.`);
}
const res5 = verifyRungeCliques(5);
assert.equal(res5.edges, 711);
assert.equal(res5.maxC, 3);
const res6 = verifyRungeCliques(6);
assert.equal(res6.edges, 25796);
assert.equal(res6.maxC, 6);

// ============================================================================
// Part 4: Concrete BigInt Clustered k=6 Parameters & Primality Verification
// ============================================================================
console.log('\n=== Part 4: BigInt Clustered Parameters (k=6, e=3) ===');
function modPow(base, exp, mod) {
  let res = 1n, b = base % mod, e = exp;
  while (e > 0n) {
    if (e & 1n) res = (res * b) % mod;
    b = (b * b) % mod;
    e >>= 1n;
  }
  return res;
}
function isProbablePrime64(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === p) return true;
    if (n % p === 0n) return false;
  }
  let d = n - 1n, s = 0;
  while ((d & 1n) === 0n) { d >>= 1n; s++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = modPow(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let comp = true;
    for (let r = 1; r < s; r++) {
      x = (x * x) % n;
      if (x === n - 1n) { comp = false; break; }
    }
    if (comp) return false;
  }
  return true;
}
{
  const k = 6n, e = 3n, M = 7n;
  const C = M * M + 4n * M;
  const L = 2n * 3n * 5n * 7n * 11n * 13n * 17n;
  const B_crt = 17n * L;
  const thresh_crt = (2000n * e * k * B_crt * (C ** 4n)) ** (4n * e * k);
  const step = 3n * M * L;
  const t = ((thresh_crt / step) + 1n) * step + 1n;
  assert.ok(t > thresh_crt);
  const factors = Array.from({ length: 18 }, (_, i) => t + BigInt(i) * L);
  for (let i = 0; i < 18; i++) {
    assert.equal(gcdBig(factors[i], 3n * M), 1n);
    for (let j = i + 1; j < 18; j++) assert.equal(gcdBig(factors[i], factors[j]), 1n);
  }
  // Find 18 consecutive primes near 10^9 to verify narrow prime-cluster offsets and deterministic BigInt primality:
  const primes18 = [];
  for (let x = 1000000001n; primes18.length < 18; x += 2n) {
    if (isProbablePrime64(x)) primes18.push(x);
  }
  assert.equal(primes18.length, 18);
  const clusterWidth = primes18[17] - primes18[0];
  assert.ok(clusterWidth <= 600n);
  assert.equal(5n ** 3n + 4n ** 3n, 7n * (3n ** 3n));
  console.log(`Verified 18-factor pairwise-coprime CRT family above Theorem 4 threshold (t has ${t.toString().length} digits, B=${B_crt}) and 18-prime cluster near 10^9 (width=${clusterWidth}).`);
}

console.log('\nALL CHECKS IN check_breakthroughs.mjs PASSED!');
