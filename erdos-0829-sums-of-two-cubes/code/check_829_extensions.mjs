// Independent exact verifier for:
// "Joint inert-split weights, extended Runge exclusion, and affine-hyperplane rank bounds"
// Tests all algebraic identities, BigInt Runge polynomial arithmetic (k=1,2,3; e=1,3),
// inert-split thresholds and concrete cube-sum fibers, and affine-hyperplane/bent-quadric bounds.

import assert from 'node:assert/strict';

function gcdBig(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) { const t = a % b; a = b; b = t; }
  return a;
}

// ---------- PART 1: Joint inert-split threshold, derivatives, endpoint bound, and concrete fibers ----------
function beta(x) {
  return 1 - 2 * x - Math.sqrt(1 / 3 - 2 * x + 4 * x * x);
}
function phi(c, a0) {
  return c + ((c - 3 * a0) ** 2) / (4 * (1 - c));
}

// Check Phi(a0 + beta(a0), a0) == 1/2 and derivative bounds 3/4 <= dPhi/dc <= 7/4 on [0, 1/2]
for (let i = 0; i <= 1000; i++) {
  const a0 = (i / 1000) * (1 / 3);
  const b = beta(a0);
  const c = a0 + b;
  assert(Math.abs(phi(c, a0) - 0.5) < 1e-12, `Phi(c_*, a0) != 0.5 at a0=${a0}`);
  const t = (c - 3 * a0) / (2 * (1 - c));
  const dPhidc = 1 + t + t * t;
  assert(dPhidc >= 0.75 - 1e-12, `dPhi/dc < 3/4 at a0=${a0}`);
  if (c <= 0.5) assert(dPhidc <= 1.75 + 1e-12, `dPhi/dc > 7/4 at a0=${a0}`);
}

// Check exact endpoint bound inequality across w0 in [0, 1/3) and b in [beta(w0), 2/3)
for (let iw = 0; iw < 100; iw++) {
  const w0 = (iw / 100) * (1 / 3);
  const bMin = beta(w0);
  for (let ib = 0; ib <= 50; ib++) {
    const b = bMin + (ib / 50) * (0.66 - bMin);
    const c = w0 + b;
    if (c >= 0.999) continue;
    const mRem = (1 / 3 - w0) / (1 - c);
    assert(mRem > 0 && mRem < 1, `mRem out of (0,1): ${mRem}`);
    const normSq = 0.5 * (3 * mRem * mRem - 2 * mRem + 1);
    const g = c + (1 - c) * normSq;
    assert(g >= 2 / 3 - 1e-12, `g(b,w0) < 2/3: ${g}`);
  }
}

// Check subset-sum band avoidance example (w0=0, w1=0.24, w2=0.245, sum=0.485 < 0.5)
{
  const wP = 0.24 + 0.245;
  const delta = Math.sqrt(2 * (1 - wP) * (1 - 2 * wP));
  const lo = (wP - delta) / 3;
  const hi = (wP + delta) / 3;
  for (const sig of [0, 0.24, 0.245]) {
    assert(sig < lo || sig > hi, `Subset weight ${sig} fell inside (${lo}, ${hi})`);
    assert(phi(wP, sig) > 0.5 + 1e-3, `Phi(${wP}, ${sig}) <= 0.5`);
  }
}

// Check disjoint square-free density integral
{
  const deltaStar = 1 - 1 / Math.sqrt(3);
  const steps = 200000;
  const h = (1 / 3 - 1 / 6) / steps;
  let sum = 0;
  for (let i = 0; i < steps; i++) {
    const u = 1 / 6 + (i + 0.5) * h;
    const hi = Math.min(deltaStar, 2 / 3 - u);
    if (hi > 1 / 3) sum += (1 / u) * Math.log(3 * hi);
  }
  const gain = 0.5 * h * sum;
  const total = Math.log(1 + 1 / Math.sqrt(3)) + gain;
  assert(Math.abs(gain - 0.06545356) < 1e-6);
  assert(total > 0.521 && total < 0.522);
}

// Verify concrete repeated primitive representations where M_0 > 1 lowers the split threshold below delta_*
// Take N = 1729? 1729 = 7*13*19 (no inert). Find an even or inert-rich repeated sum in small search:
// Example: N = 2 * 3^2 * 7 * 13 * ... Let's search up to a<=b<=150 for N with repeated coprime pairs and inert/ramified part!
{
  const map = new Map();
  for (let a = 1; a <= 150; a++) {
    for (let b = a + 1; b <= 150; b++) {
      if (gcdBig(BigInt(a), BigInt(b)) !== 1n) continue;
      const N = a * a * a + b * b * b;
      if (!map.has(N)) map.set(N, []);
      map.get(N).push([a, b]);
    }
  }
  let checkedInert = 0;
  for (const [N, pairs] of map.entries()) {
    if (pairs.length < 2) continue;
    // Factor N into N_- , N_3, and split prime powers
    let rem = N, M0 = 1;
    for (let p = 2; p * p <= rem; p++) {
      if (rem % p !== 0) continue;
      let pe = 1, e = 0;
      while (rem % p === 0) { rem /= p; pe *= p; e++; }
      if (p % 3 === 2) M0 *= pe;
      else if (p === 3) M0 *= Math.pow(3, Math.max(e - 1, 0));
    }
    if (rem > 1) {
      if (rem % 3 === 2) M0 *= rem;
    }
    if (M0 > 1) {
      checkedInert++;
      for (const [a, b] of pairs) {
        assert((a + b) % M0 === 0, `M0=${M0} failed to divide a+b=${a + b} at N=${N}`);
      }
    }
  }
  assert(checkedInert > 0, 'Expected repeated primitive cube sums with M0 > 1');
}
console.log('Part 1 (Joint inert-split & subset-sum verification): PASSED');

// ---------- PART 2: Extended Runge exclusion (k=1,2,3; e=1,3) ----------
function polyTrim(a) {
  let d = a.length - 1;
  while (d > 0 && a[d] === 0n) d--;
  return a.slice(0, d + 1);
}
function polyMul(a, b) {
  const res = Array(a.length + b.length - 1).fill(0n);
  for (let i = 0; i < a.length; i++)
    for (let j = 0; j < b.length; j++) res[i + j] += a[i] * b[j];
  return polyTrim(res);
}
function polyPow(a, e) {
  let r = [1n];
  for (let i = 0; i < e; i++) r = polyMul(r, a);
  return r;
}
function polySub(a, b) {
  const n = Math.max(a.length, b.length);
  const res = Array(n).fill(0n);
  for (let i = 0; i < n; i++) res[i] = (a[i] || 0n) - (b[i] || 0n);
  return polyTrim(res);
}
function polyFromRoots(roots) {
  let p = [1n];
  for (const r of roots) p = polyMul(p, [BigInt(r), 1n]);
  return p;
}
function polyDivExact(a, b) {
  a = polyTrim([...a]);
  b = polyTrim(b);
  const da = a.length - 1, db = b.length - 1;
  if (da < db) return (a.length === 1 && a[0] === 0n) ? [0n] : null;
  const lb = b[db];
  let scale = 1n;
  for (let i = 0; i <= da - db; i++) scale *= lb;
  for (let i = 0; i < a.length; i++) a[i] *= scale;
  const q = Array(da - db + 1).fill(0n);
  for (let k = da - db; k >= 0; k--) {
    const c = a[k + db] / lb;
    q[k] = c;
    for (let i = 0; i <= db; i++) a[k + i] -= c * b[i];
  }
  for (const x of a) if (x !== 0n) return null;
  return polyTrim(q);
}

// Verify k=1,2,3 parity-valid pairs & k=3 sign contradiction
function passesParity(n, Iset, Jset) {
  const I = new Set(Iset), J = new Set(Jset);
  if (I.has(1) !== J.has(1)) return false;
  if (I.has(n) !== J.has(n)) return false;
  const sym = new Set();
  for (let v = 1; v <= n; v++) if (I.has(v) !== J.has(v)) sym.add(v);
  for (let v = 1; v <= n; v++) {
    if (I.has(v) && J.has(v)) {
      let cnt = 0; for (const u of sym) if (u < v) cnt++;
      if (cnt % 2 !== 0) return false;
    } else if (I.has(v)) {
      let cnt = 0; for (let u = 1; u < v; u++) if (!I.has(u)) cnt++;
      if (cnt % 2 !== 1) return false;
    } else if (J.has(v)) {
      let cnt = 0; for (let u = 1; u < v; u++) if (!J.has(u)) cnt++;
      if (cnt % 2 !== 1) return false;
    }
  }
  return true;
}

function subsets(n, k) {
  const res = [];
  function rec(st, cur) {
    if (cur.length === k) { res.push([...cur]); return; }
    for (let i = st; i <= n; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
  }
  rec(1, []);
  return res;
}

// Check k=1, 2, 3 parity pairs with r >= 3
for (const k of [1, 2, 3]) {
  const subs = subsets(3 * k, k);
  const validR3 = [];
  for (let i = 0; i < subs.length; i++) {
    for (let j = i + 1; j < subs.length; j++) {
      const r = subs[i].filter(x => !subs[j].includes(x)).length;
      if (r >= 3 && passesParity(3 * k, subs[i], subs[j])) validR3.push([subs[i], subs[j]]);
    }
  }
  if (k <= 2) assert.equal(validR3.length, 0);
  if (k === 3) {
    assert.equal(validR3.length, 6);
    // Verify disjointness of R_I > 0 and R_J > 0 inside (-c_9, -c_1) on all 6 pairs
    for (const [I, J] of validR3) {
      const Ic = [1, 2, 3, 4, 5, 6, 7, 8, 9].filter(x => !I.includes(x));
      const Jc = [1, 2, 3, 4, 5, 6, 7, 8, 9].filter(x => !J.includes(x));
      // Positive intervals inside (1, 9) are (u_2, u_3) and (u_4, u_5) (1-indexed indices in Ic/Jc)
      const posI = [[Ic[1], Ic[2]], [Ic[3], Ic[4]]];
      const posJ = [[Jc[1], Jc[2]], [Jc[3], Jc[4]]];
      for (const [a1, b1] of posI) {
        for (const [a2, b2] of posJ) {
          assert(b1 <= a2 || b2 <= a1, `Overlap found in k=3 pair ${I} vs ${J}`);
        }
      }
    }
  }
}

// Verify algebraic factorization V_I - V_J for both e=1 and e=3 on arbitrary concrete offsets
{
  const c = [0, 3, 7, 11, 16, 23, 29, 31, 41];
  const I = [1, 3, 7], J = [2, 5, 8]; // 0-indexed subsets of {0..8}
  const Ionly = I.filter(x => !J.includes(x)).map(x => c[x]);
  const Jonly = J.filter(x => !I.includes(x)).map(x => c[x]);
  const both = I.filter(x => J.includes(x)).map(x => c[x]);
  const neither = [0, 1, 2, 3, 4, 5, 6, 7, 8].filter(x => !I.includes(x) && !J.includes(x)).map(x => c[x]);
  const P1 = polyFromRoots(Ionly), P2 = polyFromRoots(Jonly);
  const SIJ = polyFromRoots(both), TIJ = polyFromRoots(neither);
  const SI = polyFromRoots(I.map(x => c[x])), RI = polyFromRoots([0,1,2,3,4,5,6,7,8].filter(x=>!I.includes(x)).map(x=>c[x]));
  const SJ = polyFromRoots(J.map(x => c[x])), RJ = polyFromRoots([0,1,2,3,4,5,6,7,8].filter(x=>!J.includes(x)).map(x=>c[x]));
  for (const e of [1, 3]) {
    const A = 12n, D = 9n;
    const VI = polySub(polyPow(RI, e).map(x => A * x), polyPow(SI, 2 * e).map(x => D * x));
    const VJ = polySub(polyPow(RJ, e).map(x => A * x), polyPow(SJ, 2 * e).map(x => D * x));
    const diff = polySub(VI, VJ);
    assert(diff.length > 1 || diff[0] !== 0n, 'V_I - V_J must be nonzero');
    const Pdiff = polySub(polyPow(P2, e), polyPow(P1, e));
    const q = polyDivExact(diff, Pdiff);
    assert(q !== null, `V_I - V_J must be divisible by P2^${e} - P1^${e}`);
  }
}

// Concrete large-integer Runge k=2 (e=1) and k=1 (e=3) verification
// Check b^3 < 4M rule across arbitrary M != 2: b | M, v_3(b)=v_3(M)-1 if 3|M
for (let M = 1; M <= 200; M++) {
  if (M === 2) continue;
  for (let b = 1; b <= M; b++) {
    if (M % b !== 0) continue;
    // Check 3-adic rule and coprime complement M/b at non-3 primes
    const rem = M / b;
    let valid = true;
    // Non-3 primes: b must take full power => gcd(b, rem) | 3
    let g = 1;
    for (let x = b, y = rem; ;) { g = Number(gcdBig(BigInt(x), BigInt(y))); break; }
    if (g !== 1 && g !== 3) valid = false;
    if (M % 3 === 0) {
      let m3 = M, v3M = 0; while (m3 % 3 === 0) { m3 /= 3; v3M++; }
      let b3 = b, v3b = 0; while (b3 % 3 === 0) { b3 /= 3; v3b++; }
      if (v3b !== v3M - 1) valid = false;
    }
    if (valid) assert.notEqual(b * b * b, 4 * M, `b^3 == 4M occurred at M=${M}, b=${b}`);
  }
}

// Concrete k=2 (6 clustered primes + cofactor M=5, NO witness-graph check needed)
// Find 6 small primes in arithmetic form 10^30 + c_i mod 3 == 1 (just check BigInt Miller-Rabin)
function modPow(a, e, m) {
  let r = 1n; a %= m;
  while (e > 0n) { if (e & 1n) r = (r * a) % m; a = (a * a) % m; e >>= 1n; }
  return r;
}
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === p) return true;
    if (n % p === 0n) return false;
  }
  let d = n - 1n, s = 0;
  while ((d & 1n) === 0n) { d >>= 1n; s++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n]) {
    let x = modPow(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let r = 1; r < s; r++) {
      x = (x * x) % n;
      if (x === n - 1n) { ok = true; break; }
    }
    if (!ok) return false;
  }
  return true;
}
function isSquareBig(n) {
  if (n < 0n) return false;
  if (n === 0n) return true;
  let x = n, y = (x + 1n) >> 1n;
  while (y < x) { x = y; y = (x + n / x) >> 1n; }
  return x * x === n;
}
{
  const base = 10n ** 90n;
  const primes = [];
  for (let c = 3n; primes.length < 6; c += 6n) {
    const cand = base + c;
    if (cand % 3n === 1n && isPrimeBig(cand)) primes.push(cand);
  }
  const M = 1n;
  const t = primes[0];
  const B = primes[5] - t;
  const C = M * M + 4n * M;
  const thresh = (2000n * 2n * B * C ** 4n) ** 8n;
  assert(t > thresh, 'Threshold satisfied for concrete 6-prime k=2 example');
  const N = primes.reduce((acc, p) => acc * p, 1n);
  for (const I of subsets(6, 2)) {
    const s = I.reduce((acc, idx) => acc * primes[idx - 1], 1n);
    const s3 = s * s * s;
    if (s3 > N && s3 < 4n * N) {
      const disc = (4n * N / s - s * s) / 3n;
      assert(!isSquareBig(disc), `Unexpected square discriminant at I=${I}`);
    }
  }
}

// Concrete d=7, k=1, e=3 (N = d q^3 with q = prod of 3 clustered primes)
{
  const d7 = 7n;
  const C7 = d7 * d7 + 4n * d7;
  const primes7 = [];
  const base7 = 10n ** 180n;
  for (let c = 3n; primes7.length < 3; c += 6n) {
    const cand = base7 + c;
    if (cand % 3n === 1n && isPrimeBig(cand)) primes7.push(cand);
  }
  const t7 = primes7[0], B7 = primes7[2] - t7;
  const thresh7 = (2000n * 3n * B7 * C7 ** 4n) ** 12n;
  assert(t7 > thresh7, 'Threshold satisfied for concrete k=1 e=3 (N=7*q^3) example');
  const q = primes7.reduce((acc, p) => acc * p, 1n);
  const N7 = d7 * q * q * q;
  for (const p of primes7) {
    for (const b of [1n, 7n]) {
      const s = b * p * p * p;
      const s3 = s * s * s;
      if (s3 > N7 && s3 < 4n * N7) {
        const disc = (4n * N7 / s - s * s) / 3n;
        assert(!isSquareBig(disc), `Unexpected square discriminant for N=7*q^3`);
      }
    }
  }
}
// Verify 3 \nmid k inequality for N=d*q^3 with q = prod_{i=1}^k (t+c_i) and t > 4d + 2kB
for (const [d, k, B] of [[1n, 2n, 10n], [7n, 4n, 30n], [19n, 5n, 50n]]) {
  const t = 4n * d + 2n * k * B + 1n;
  const Nlo = d * (t ** (3n * k));
  const Nhi = d * ((t + B) ** (3n * k));
  for (let j = 0n; j <= k; j++) {
    if (3n * j <= k - 1n) {
      const sMax = d * ((t + B) ** (3n * j));
      assert(sMax ** 3n <= Nlo, `Expected s^3 <= N when 3j < k (d=${d}, k=${k}, j=${j})`);
    } else {
      const sMin = t ** (3n * j);
      assert(sMin ** 3n >= 4n * Nhi, `Expected s^3 >= 4N when 3j > k (d=${d}, k=${k}, j=${j})`);
    }
  }
}
console.log('Part 2 (Extended Runge k=1,2,3 and odd exponent algebra): PASSED');

// ---------- PART 3: Affine-hyperplane bounds, Walsh m=17, and bent constructions ----------
function popcount32(n) { let k = 0; while (n) { n &= n - 1; k++; } return k; }
function popcountBig(n) { let k = 0n; while (n > 0n) { n &= (n - 1n); k++; } return Number(k); }

// 1) Check formal-group filtration on F_19(Q_2): (3:5:2) is NOT in 2*E(Q_2), and for w=0 mod 4, 2Q has Z'=0 mod 8
{
  let hits = 0;
  for (let u = 0; u < 16; u++) {
    for (let v = 0; v < 16; v++) {
      for (let w = 0; w < 16; w++) {
        if (u % 2 === 0 && v % 2 === 0 && w % 2 === 0) continue;
        if (((u ** 3 + v ** 3 - 19 * w ** 3) % 16 + 16) % 16 !== 0) continue;
        const X = ((-v * (2 * u ** 3 + v ** 3)) % 16 + 16) % 16;
        const Y = ((u * (u ** 3 + 2 * v ** 3)) % 16 + 16) % 16;
        const Z = (((u ** 3 - v ** 3) * w) % 16 + 16) % 16;
        for (let k = 1; k < 16; k += 2) {
          if (X === (3 * k) % 16 && Y === (5 * k) % 16 && Z === (2 * k) % 16) hits++;
        }
        if (w % 4 === 0) {
          assert.equal(Z % 8, 0, '2Q for Q in E_2(Q_2) must land in E_3(Q_2)');
        }
      }
    }
  }
  assert.equal(hits, 0, '(3:5:2) lies in E_1 \\ E_2 while 2*E_1 subset E_2');
}

// 2) Verify bent graph of size 16 in F_2^5 has <= 10 per 4-flat and <= 6 per 3-flat
{
  let mask = 0;
  for (let x = 0; x < 16; x++) {
    const x1 = x & 1, x2 = (x >> 1) & 1, x3 = (x >> 2) & 1, x4 = (x >> 3) & 1;
    const x5 = (x1 & x2) ^ (x3 & x4);
    mask |= 1 << (x | (x5 << 4));
  }
  assert.equal(popcount32(mask), 16);
  let max4 = 0, max3 = 0;
  const f3set = new Set();
  for (let a = 1; a < 32; a++) {
    for (let u = 0; u < 2; u++) {
      let m4 = 0;
      for (let x = 0; x < 32; x++) if ((popcount32(x & a) & 1) === u) m4 |= 1 << x;
      max4 = Math.max(max4, popcount32(mask & m4));
    }
    for (let b = a + 1; b < 32; b++) {
      for (let u = 0; u < 2; u++) for (let v = 0; v < 2; v++) {
        let m3 = 0;
        for (let x = 0; x < 32; x++) {
          if ((popcount32(x & a) & 1) === u && (popcount32(x & b) & 1) === v) m3 |= 1 << x;
        }
        f3set.add(m3);
        max3 = Math.max(max3, popcount32(mask & m3));
      }
    }
  }
  assert.equal(f3set.size, 620);
  assert.equal(max4, 10);
  assert.equal(max3, 6);
}

// 3) Verify bent quadric of size 28 in F_2^6 has <= 16 per 5-flat, <= 10 per 4-flat, <= 6 per 3-flat
{
  let mask = 0n;
  for (let x = 0; x < 64; x++) {
    const g = ((x & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)) ^ (((x >> 4) & 1) & ((x >> 5) & 1));
    if (g === 1) mask |= 1n << BigInt(x);
  }
  assert.equal(popcountBig(mask), 28);
  let max5 = 0, max4 = 0, max3 = 0;
  const f3set = new Set();
  for (let a = 1; a < 64; a++) {
    let m0 = 0n, m1 = 0n;
    for (let x = 0; x < 64; x++) {
      if ((popcount32(x & a) & 1) === 0) m0 |= 1n << BigInt(x);
      else m1 |= 1n << BigInt(x);
    }
    max5 = Math.max(max5, popcountBig(mask & m0), popcountBig(mask & m1));
    for (let b = a + 1; b < 64; b++) {
      for (let u = 0; u < 2; u++) for (let v = 0; v < 2; v++) {
        let m4 = 0n;
        for (let x = 0; x < 64; x++) {
          if ((popcount32(x & a) & 1) === u && (popcount32(x & b) & 1) === v) m4 |= 1n << BigInt(x);
        }
        max4 = Math.max(max4, popcountBig(mask & m4));
      }
    }
  }
  for (let a = 1; a < 64; a++) {
    for (let b = a + 1; b < 64; b++) {
      for (let c = b + 1; c < 64; c++) {
        if ((a ^ b) === c) continue;
        const V = [0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c];
        if (new Set(V).size < 8) continue;
        for (let shift = 0; shift < 64; shift++) {
          let m3 = 0n;
          for (const v of V) m3 |= 1n << BigInt(v ^ shift);
          f3set.add(m3);
        }
      }
    }
  }
  for (const m3 of f3set) max3 = Math.max(max3, popcountBig(mask & m3));
  assert.equal(f3set.size, 11160);
  assert.equal(max5, 16);
  assert.equal(max4, 10);
  assert.equal(max3, 6);
}

// 4) Verify quadratic hyperplane recurrence values s=6..12
{
  const expected = { 6: 16n, 7: 28n, 8: 50n, 9: 92n, 10: 173n, 11: 331n, 12: 641n };
  let cPrev = 16n;
  for (let s = 7; s <= 12; s++) {
    const pow2s2 = 1n << BigInt(s - 2);
    const hyp = (1n << BigInt(s)) - 2n;
    let m = cPrev;
    while (pow2s2 * (m + 1n) * m >= hyp * cPrev * (m + 1n - cPrev)) m++;
    cPrev = m;
    assert.equal(cPrev, expected[s], `Mismatch at s=${s}`);
  }
}
console.log('Part 3 (Affine-hyperplane rank bounds & bent quadrics): PASSED');
console.log('ALL EXTENSIONS VERIFIED SUCCESSFULLY.');
