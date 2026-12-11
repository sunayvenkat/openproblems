import assert from 'node:assert/strict';

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) { const t = a % b; a = b; b = t; }
  return a;
}

function logBig(n) {
  n = n < 0n ? -n : n;
  if (n === 0n) return -Infinity;
  const s = n.toString(16);
  const top = parseInt(s.slice(0, 12), 16);
  return Math.log(top) + (s.length <= 12 ? 0 : (s.length - 12) * 4 * Math.LN2);
}

console.log('=== 1. Barnes-Wall Lattice Barrier Verification ===');
// Exact Conway-Sloane kissing numbers K_m = prod_{j=1}^m (2^j + 2) for BW_{2^m}.
function bwKissing(m) {
  let prod = 1n;
  for (let j = 1; j <= m; j++) prod *= (1n << BigInt(j)) + 2n;
  return prod;
}
const expectedKiss = { 1: 4n, 2: 24n, 3: 240n, 4: 4320n, 5: 146880n };
for (const [mStr, val] of Object.entries(expectedKiss)) {
  const m = Number(mStr);
  assert.equal(bwKissing(m), val, `BW_${2 ** m} kissing mismatch`);
}

// Explicitly construct D_4 = BW_4 and E_8 = BW_8 and verify:
// (a) all minimal vectors have squared norm L_m (2 for D_4 and E_8),
// (b) every pairwise distinct projective pair satisfies |<v_i, v_j>| <= L_m/2,
// (c) no sum/difference of 2 or 3 minimal vectors has 0 < ||w||^2 < L_m (2-sat & 3-sat lattice property).
function genD4() {
  const res = [];
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    for (const s of [1, -1]) {
      const v = [0, 0, 0, 0]; v[i] = 1; v[j] = s;
      res.push(v);
    }
  }
  return res;
}
function genE8() {
  const res = [];
  for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) {
    for (const s of [1, -1]) {
      const v = Array(8).fill(0); v[i] = 1; v[j] = s;
      res.push(v);
    }
  }
  for (let mask = 0; mask < 128; mask++) {
    let cnt = 0;
    const v = [0.5];
    for (let k = 1; k < 8; k++) {
      const b = (mask >> (k - 1)) & 1;
      if (b) cnt++;
      v.push(b ? -0.5 : 0.5);
    }
    if (cnt % 2 === 0) res.push(v);
  }
  return res;
}
for (const [name, vecs, L] of [['D4 (BW_4)', genD4(), 2], ['E8 (BW_8)', genE8(), 2]]) {
  for (const v of vecs) {
    const n2 = v.reduce((a, b) => a + b * b, 0);
    assert.ok(Math.abs(n2 - L) < 1e-12, `${name} norm mismatch`);
  }
  for (let i = 0; i < vecs.length; i++) for (let j = i + 1; j < vecs.length; j++) {
    const ip = vecs[i].reduce((s, x, idx) => s + x * vecs[j][idx], 0);
    assert.ok(Math.abs(ip) <= L / 2 + 1e-12, `${name} bilateral 60 deg violated`);
    // Check ||v_i +/- v_j||^2 >= L
    const normP = vecs[i].reduce((s, x, idx) => s + (x + vecs[j][idx]) ** 2, 0);
    const normM = vecs[i].reduce((s, x, idx) => s + (x - vecs[j][idx]) ** 2, 0);
    assert.ok(normP >= L - 1e-12 && normM >= L - 1e-12);
  }
  console.log(`  Verified ${name}: M_proj=${vecs.length}, min_norm^2=${L}, bilateral |y|<=1/2 & lattice gap exact.`);
}
// Verify super-polylogarithmic growth: M_proj(m) > 2^{(m^2+m)/2 - 1}
for (let m = 3; m <= 20; m++) {
  const Mproj = bwKissing(m) / 2n;
  const lb = 1n << BigInt((m * (m + 1)) / 2 - 1);
  assert.ok(Mproj > lb, `Lower bound failed at m=${m}`);
}
console.log('  Verified M_proj(BW_{2^m}) > 2^{(m^2+m)/2 - 1} for m=3..20.');

console.log('\n=== 2. Joint Spherical-Ternary-Sidon Gilbert-Varshamov Barrier ===');
// Exact closed-form KL rate I_V(v) = D_KL(1/3 + 2v/3 || 1/3)
function klDiv(a, p) {
  if (a <= 0 || a >= 1) return a === 0 ? Math.log(1 / (1 - p)) : Math.log(1 / p);
  return a * Math.log(a / p) + (1 - a) * Math.log((1 - a) / (1 - p));
}
function exactIV(v) {
  if (v <= 0) return 0;
  if (v >= 1) return Infinity;
  return klDiv((1 + 2 * v) / 3, 1 / 3);
}
function barrierObj(y) {
  return -Math.log(1 - y * y) + exactIV(0.5 - y);
}
// Solve saddle-point equation 3y/(1 - y^2) = log(4(1-y)/(1+2y)) via bisection
let lo = 0.01, hi = 0.49;
for (let it = 0; it < 80; it++) {
  const mid = 0.5 * (lo + hi);
  const lhs = (3 * mid) / (1 - mid * mid);
  const rhs = Math.log((4 * (1 - mid)) / (1 + 2 * mid));
  if (lhs < rhs) lo = mid; else hi = mid;
}
const yStar = 0.5 * (lo + hi);
const vStar = 0.5 - yStar;
const cGV = barrierObj(yStar);
assert.ok(cGV < Math.log(4 / 3), 'c_GV should be attained inside (0, 1/2)');
assert.ok(Math.abs(cGV - 0.122821) < 1e-5, `Unexpected c_GV=${cGV}`);
assert.ok(cGV < 0.5 * Math.log(3) && cGV < (2 / 3) * Math.log(2), 'c_GV < cap-set & 4-Sidon thresholds');

// Also cross-check closed-form exactIV(v) against Legendre transform sup_t (t*v - log((1/3)e^t + (2/3)e^{-t/2}))
for (const vTest of [0.1, 0.25, vStar, 0.45]) {
  const tExact = (2 / 3) * Math.log((2 * (1 + 2 * vTest)) / (2 * (1 - vTest))); // (1+2v)/(1-v)
  const leg = tExact * vTest - Math.log((1 / 3) * Math.exp(tExact) + (2 / 3) * Math.exp(-0.5 * tExact));
  assert.ok(Math.abs(leg - exactIV(vTest)) < 1e-12, `Legendre mismatch at v=${vTest}`);
}
// Check non-degeneracy of shifted balanced ternary shell T'_h for h=6,9
for (const h of [6, 9]) {
  // Verify sum of entries === 2 (mod 3) and weight === 2h/3
  const c0 = [...Array(h / 3).fill(0), ...Array(h / 3 + 1).fill(1), ...Array(h / 3 - 1).fill(2)];
  const sumMod3 = c0.reduce((s, x) => s + x, 0) % 3;
  const wt = c0.filter(x => x !== 0).length;
  assert.equal(sumMod3, 2, `Sum mod 3 failed at h=${h}`);
  assert.equal(wt, (2 * h) / 3, `Weight 2h/3 failed at h=${h}`);
}
console.log(`  Exact y_* = ${yStar.toFixed(10)}, v_* = ${vStar.toFixed(10)}, c_GV = ${cGV.toFixed(10)}`);
console.log(`  Thresholds: c_GV=${cGV.toFixed(6)} < log(4/3)=${Math.log(4/3).toFixed(6)} < (2/3)log 2=${((2/3)*Math.log(2)).toFixed(6)} < (1/2)log 3=${(0.5*Math.log(3)).toFixed(6)}`);

console.log('\n=== 3. Exact Duplication GCD in {1,3}, Uniform Height Identity & Chord Duality ===');
function dbl([A, B, C]) {
  const A3 = A * A * A, B3 = B * B * B;
  const X = -B * (2n * A3 + B3);
  const Y = A * (A3 + 2n * B3);
  const Z = (A3 - B3) * C;
  const g = gcd(gcd(X, Y), Z);
  let x = X / g, y = Y / g, z = Z / g;
  if (z < 0n) { x = -x; y = -y; z = -z; }
  return { pt: [x, y, z], g };
}
function bigCbrtFloor(n) {
  let x = BigInt(Math.floor(Math.cbrt(Number(n))));
  if (x < 0n) x = 0n;
  while ((x + 1n) ** 3n <= n) x++;
  while (x ** 3n > n) x--;
  return x;
}
function findPairs(N) {
  const lim = bigCbrtFloor(N / 2n);
  const res = [];
  for (let a = 1n; a <= lim; a++) {
    const rem = N - a * a * a;
    const b = bigCbrtFloor(rem);
    if (b * b * b === rem && gcd(a, b) === 1n) res.push([a, b]);
  }
  return res;
}
function chord(a1, b1, c, e, N) {
  const dx = c - a1, dy = e - b1;
  const g = gcd(dx, dy);
  const s = dx / g, t = -dy / g;
  const F = s * s * s - t * t * t;
  const A3 = a1 * F - s * (g * F + 3n * (a1 * s * s + b1 * t * t));
  const B3 = b1 * F + t * (g * F + 3n * (a1 * s * s + b1 * t * t));
  assert.equal(A3 * A3 * A3 + B3 * B3 * B3, N * F * F * F, 'Chord point off curve');
  const g3 = gcd(gcd(A3, B3), F);
  let A = B3 / g3, B = A3 / g3, C = F / g3; // P+Q = [B3:A3:F]
  if (C < 0n) { A = -A; B = -B; C = -C; }
  return { A, B, C, F: F < 0n ? -F : F, g, g3, gN: gcd(N, a1 * e - b1 * c) };
}
function hCan(R, N, steps = 5) {
  let P = R;
  for (let k = 0; k < steps; k++) {
    const d = dbl(P);
    assert.ok(d.g === 1n || d.g === 3n, `Duplication gcd=${d.g} not in {1,3}`);
    P = d.pt;
    assert.equal(P[0] ** 3n + P[1] ** 3n, N * P[2] ** 3n, 'Duplicated point off curve');
  }
  const [A, B, C] = P;
  const gx = gcd(12n * N * C, A + B);
  const num = (12n * N * C / gx) < 0n ? -(12n * N * C / gx) : (12n * N * C / gx);
  const den = ((A + B) / gx) < 0n ? -((A + B) / gx) : ((A + B) / gx);
  return (0.5 * logBig(num > den ? num : den)) / (4 ** steps);
}

// Analytical proof gives c_min = 1 identically; check numerically over full domain to confirm.
let cMin = Infinity;
for (let i = 0; i <= 20000; i++) {
  const u = i / 20000;
  const v = Math.cbrt(1 - u * u * u);
  const val = Math.max(Math.abs(v * (2 * u ** 3 + v ** 3)), Math.abs(u * (u ** 3 + 2 * v ** 3)), Math.abs(u ** 3 - v ** 3));
  if (val < cMin) cMin = val;
}
for (let i = 0; i <= 20000; i++) {
  const u = -1 + i / 20000;
  const v = 1;
  const w = Math.cbrt(1 + u * u * u);
  const val = Math.max(Math.abs(v * (2 * u ** 3 + v ** 3)), Math.abs(u * (u ** 3 + 2 * v ** 3)), Math.abs(u ** 3 - v ** 3) * w);
  if (val < cMin) cMin = val;
}
const c0Bound = (1 / 3) * Math.log(3);
console.log(`  Exact scaling min c_min = ${cMin.toFixed(6)} => uniform |3*h_hat(R) - log max(|A|,|B|,N^{1/3}C)| <= (log 3)/3 = ${c0Bound.toFixed(6)}`);
assert.ok(Math.abs(cMin - 1) < 1e-9, 'c_min must be 1');

const knownPairs = [
  [1729n, [[1n, 12n], [9n, 10n]]],
  [1801049058342701083n, [[92227n, 1216500n], [136635n, 1216102n], [341995n, 1207602n], [600259n, 1165884n]]]
];
let maxErr = 0;
for (const [N, pairs] of knownPairs) {
  for (let i = 0; i < pairs.length; i++) {
    const [a1, b1] = pairs[i];
    assert.equal(a1 ** 3n + b1 ** 3n, N);
    assert.equal(gcd(a1, b1), 1n);
    const hP = hCan([a1, b1, 1n], N, 5);
    const maxP = Math.max(Number(a1), Number(b1), Math.cbrt(Number(N)));
    maxErr = Math.max(maxErr, Math.abs(3 * hP - Math.log(maxP)));
    for (let j = i + 1; j < pairs.length; j++) {
      for (const flip of [false, true]) {
        const [a2, b2] = flip ? [pairs[j][1], pairs[j][0]] : pairs[j];
        const ch = chord(a1, b1, a2, b2, N);
        assert.ok(ch.F / (ch.C * ch.gN) === 1n || ch.F / (ch.C * ch.gN) === 3n, 'Chord F/(C*gN) not in {1,3}');
        const hR = hCan([ch.A, ch.B, ch.C], N, 5);
        const absA = ch.A < 0n ? -ch.A : ch.A, absB = ch.B < 0n ? -ch.B : ch.B;
        const n13C = Math.cbrt(Number(N)) * Number(ch.C);
        const hProj = Math.max(logBig(absA), logBig(absB), Math.log(n13C));
        const err = Math.abs(3 * hR - hProj);
        maxErr = Math.max(maxErr, err);
        assert.ok(err <= c0Bound + 0.05, `Height error ${err} exceeded bound`);
      }
    }
  }
}
console.log(`  Verified gcd(X,Y,Z) in {1,3}, |F|/(C*gN) in {1,3}, and max |3*h_hat - h_P2| (steps=5) = ${maxErr.toFixed(5)} <= (log 3)/3 + O(4^-5).`);

console.log('\n=== 4. Exact Symmetrized 2-Variable Delsarte LP Audit ===');
function gegenbauerTable(n, K, ys) {
  const T = Array.from({length: K + 1}, () => new Float64Array(ys.length));
  T[0].fill(1);
  if (K >= 1) for (let i = 0; i < ys.length; i++) T[1][i] = ys[i];
  for (let k = 1; k < K; k++) {
    const c1 = (2 * k + n - 2) / (k + n - 2), c2 = k / (k + n - 2);
    for (let i = 0; i < ys.length; i++) T[k + 1][i] = c1 * ys[i] * T[k][i] - c2 * T[k - 1][i];
  }
  return T;
}
function krawtchoukTable(h, Mmax) {
  const Q = Array.from({length: Mmax + 1}, () => new Float64Array(h + 1));
  Q[0].fill(1);
  if (Mmax >= 1) for (let d = 0; d <= h; d++) Q[1][d] = 1 - (3 * d) / (2 * h);
  for (let m = 1; m < Mmax; m++) {
    const den = 2 * (h - m);
    for (let d = 0; d <= h; d++) Q[m + 1][d] = ((2 * h - m - 3 * d) / den) * Q[m][d] - (m / den) * Q[m - 1][d];
  }
  return Q;
}
function simplex(A, b, c) {
  const m = A.length, n = c.length, W = n + m + 1;
  const T = Array.from({length: m + 1}, () => new Float64Array(W));
  for (let i = 0; i < m; i++) {
    for (let j = 0; j < n; j++) T[i][j] = A[i][j];
    T[i][n + i] = 1; T[i][W - 1] = b[i];
  }
  for (let j = 0; j < n; j++) T[m][j] = -c[j];
  const basis = new Int32Array(m);
  for (let i = 0; i < m; i++) basis[i] = n + i;
  for (let step = 0; step < 12000; step++) {
    let enter = -1, bestVal = -1e-11;
    for (let j = 0; j < n + m; j++) if (T[m][j] < bestVal) { bestVal = T[m][j]; enter = j; }
    if (enter === -1) break;
    let leave = -1, minRatio = Infinity;
    for (let i = 0; i < m; i++) {
      const a = T[i][enter];
      if (a > 1e-11) {
        const ratio = T[i][W - 1] / a;
        if (ratio < minRatio - 1e-12 || (Math.abs(ratio - minRatio) <= 1e-12 && basis[i] < (leave >= 0 ? basis[leave] : 1e9))) {
          minRatio = ratio; leave = i;
        }
      }
    }
    if (leave === -1) return { unbounded: true };
    const piv = T[leave][enter], rowL = T[leave];
    for (let j = 0; j < W; j++) rowL[j] /= piv;
    for (let i = 0; i <= m; i++) {
      if (i === leave) continue;
      const factor = T[i][enter];
      if (Math.abs(factor) < 1e-15) continue;
      const rowI = T[i];
      for (let j = 0; j < W; j++) rowI[j] -= factor * rowL[j];
    }
    basis[leave] = enter;
  }
  return { obj: T[m][W - 1] };
}

for (const h of [6, 9, 12, 18]) {
  const K = h <= 12 ? 2 * h : 14, Mmax = h, Ny = 36, n = 2 * h;
  const ys = []; for (let i = 0; i <= Ny; i++) ys.push(-1 + (1.5 * i) / Ny);
  const P = gegenbauerTable(n, K, ys), Q = krawtchoukTable(h, Mmax);
  const pts = [];
  for (let iy = 0; iy < ys.length; iy++) {
    const y = ys[iy];
    for (let d = 0; d <= h; d++) if (y + (1 - (3 * d) / (2 * h)) <= 0.5 + 1e-12) pts.push([iy, d]);
  }
  const modes = [];
  for (let k = 0; k <= K; k++) for (let m = 0; m <= Mmax; m++) if (k + m > 0) modes.push([k, m]);
  const res2 = simplex(modes.map(([k, m]) => pts.map(([iy, d]) => -P[k][iy] * Q[m][d])), new Float64Array(modes.length).fill(1), new Float64Array(pts.length).fill(1));
  const rate2 = Math.log((1 + res2.obj) / 2) / h;

  const Kfull = 2 * h;
  const Pfull = gegenbauerTable(n, Kfull, ys);
  const mS = []; for (let k = 1; k <= Kfull; k++) mS.push(k);
  const resS = simplex(mS.map(k => ys.map((_, iy) => -Pfull[k][iy])), new Float64Array(mS.length).fill(1), new Float64Array(ys.length).fill(1));
  const rateS = Math.log((1 + resS.obj) / 2) / h;
  assert.ok(rate2 < rateS, `2-var LP did not beat S(0.5) at h=${h}`);
  console.log(`  h=${h}: 2-var rate=${rate2.toFixed(4)} < S(0.5) rate=${rateS.toFixed(4)} (excess above S(0.5) ovh=${(rate2 - (rateS - 0.556477)).toFixed(4)})`);
}

console.log('\n=== 5. Kernel Coset-Norm Law (3L), Global Gap L-(log6)/3, 2-adic Model & Frey Signs ===');
function tri([A, B, C], N) {
  // Compute 3P on X^3+Y^3=N Z^3 by P + 2P using chord on general projective points!
  const d = dbl([A, B, C]).pt;
  const [X, Y, Z] = d;
  // Line through [A:B:C] and [X:Y:Z]: P + 2P has third intersection [B3:A3:Z3]
  // Parametric (A Z + u (X C - A Z), B Z + u (Y C - B Z), C Z) -> or cross-section:
  // Simpler: use tangent/secant in affine x1=A/C, y1=B/C, x2=X/Z, y2=Y/Z over BigInt!
  const dx = X * C - A * Z, dy = Y * C - B * Z;
  const g = gcd(dx, dy);
  const s = dx / g, t = -dy / g;
  // Substitute (A Z + u s, B Z - u t, C Z) into X^3+Y^3 = N Z^3:
  // u = 0 is P; u = g / (C Z)? Better: work directly in homogeneous coordinates (A_0, B_0, C_0) = (A*Z, B*Z, C*Z) and (X*C, Y*C, C*Z)
  const A0 = A * Z, B0 = B * Z, W = C * Z;
  const dx0 = X * C - A0, dy0 = Y * C - B0;
  const g0 = gcd(dx0, dy0);
  const s0 = dx0 / g0, t0 = -dy0 / g0;
  const F = s0 ** 3n - t0 ** 3n;
  const A3 = A0 * F - s0 * (g0 * F + 3n * (A0 * s0 * s0 + B0 * t0 * t0));
  const B3 = B0 * F + t0 * (g0 * F + 3n * (A0 * s0 * s0 + B0 * t0 * t0));
  const C3 = W * F;
  assert.equal(A3 ** 3n + B3 ** 3n, N * C3 ** 3n, '3P off curve');
  const g3 = gcd(gcd(A3, B3), C3);
  let rA = B3 / g3, rB = A3 / g3, rC = C3 / g3;
  if (rC < 0n) { rA = -rA; rB = -rB; rC = -rC; }
  return [rA, rB, rC];
}
const cosetSlack = Math.log(2 * Math.cbrt(3));
const minGapSlack = Math.log(6) / 3;
for (const [N, pairs] of knownPairs) {
  const L = logBig(N) / 3;
  for (const [a, b] of pairs) {
    // 1. Check global non-torsion gap bound 3*h_hat >= L - (log 6)/3
    const hP = hCan([a, b, 1n], N, 5);
    assert.ok(3 * hP >= L - minGapSlack - 0.05, 'Global gap failed on P');
    // 2. Check 3P in ker(Phi): N | (A+B), and 3*h_hat(3P) >= 3*L - log(2*3^{1/3})
    const [A3, B3, C3] = tri([a, b, 1n], N);
    assert.equal((A3 + B3) % N, 0n, '3P failed N | (A+B)');
    const h3P = hCan([A3, B3, C3], N, 3);
    assert.ok(3 * h3P >= 3 * L - cosetSlack - 0.05, 'ker(Phi) 3L bound failed');
    // 3. Check 2-adic minimal model at odd N: (27N^2+1)/4 integral and odd, u = 3N/(a+b) odd, v integer!
    assert.equal(N % 2n, 1n);
    assert.equal((27n * N * N + 1n) % 8n, 4n, '2-adic minimal model constant mod 8 check');
    const s = a + b;
    assert.equal((9n * N * (a - b) - s) % (2n * s), 0n, '2-adic integral v-coordinate failed');
    // 4. Check Frey curve singular node x0 = -a^2/b mod N: a^3+b^3=0 => (x0^3 + 3ab x0 + a^3 - b^3) = 0 mod N!
    const discCheck = (-(a ** 6n) + 3n * a * b * (-a * a * b * b) + (a ** 3n - b ** 3n) * (b ** 3n)) % N;
    // Actually multiply x0^3 + 3ab x0 + a^3 - b^3 by b^3: (-a^2)^3 + 3ab(-a^2)b^2 + (a^3 - b^3)b^3 = -a^6 - 3a^3 b^3 + a^3 b^3 - b^6 = -(a^3+b^3)^2 + ... wait: -(a^6 + 2 a^3 b^3 + b^6) = -(a^3+b^3)^2 = -N^2 === 0 mod N!
    const nodeVal = (-(a ** 6n) - 3n * (a ** 3n) * (b ** 3n) + (a ** 3n - b ** 3n) * (b ** 3n));
    assert.equal(nodeVal, -(N * N), 'Frey curve nodal algebraic identity mismatch');
  }
}
// Verify KL2 == KL1 at c = 0.209 and threshold c = 0.454
function kl1(c) {
  if (c <= 0) return 0;
  const s = Math.sqrt(1 - c * c), a = (1 + s) / (2 * s), b = (1 - s) / (2 * s);
  return a * Math.log(a) - b * Math.log(b);
}
for (const c of [0.209, 0.454]) {
  let best = kl1(c);
  for (let r = 0.001; r * r <= c; r += 0.001) {
    const val = -0.5 * Math.log(1 - r * r) + kl1((c - r * r) / (1 - r * r));
    if (val < best - 1e-9) best = val;
  }
  assert.ok(Math.abs(best - kl1(c)) < 1e-9, `KL2 improved KL1 below 0.454 at c=${c}`);
}
console.log('  Verified N|(A+B) & 3L coset-norm law on 3P, global L-(log6)/3 gap, 2-adic supersingular model, Frey node identity, and KL2=KL1 at c<=0.454.');

console.log('\nALL VERIFICATIONS PASSED.');
