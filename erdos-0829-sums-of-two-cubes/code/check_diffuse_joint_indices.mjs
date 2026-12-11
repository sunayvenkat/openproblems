import assert from 'node:assert/strict';

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

function positivePairs(n) {
  const pairs = [];
  let b = 1;
  while ((b + 1) ** 3 < n) b++;
  for (let a = 1; a <= b; a++) {
    while (a ** 3 + b ** 3 > n) b--;
    if (a <= b && a ** 3 + b ** 3 === n) pairs.push([a, b]);
  }
  return pairs;
}

assert.deepEqual(positivePairs(1729), [[1, 12], [9, 10]]);
assert.deepEqual(positivePairs(43489), []);
assert.deepEqual(positivePairs(43489 * 7 ** 3), [[31, 246], [103, 240]]);
for (const [a, b] of [...positivePairs(1729), ...positivePairs(43489 * 7 ** 3)]) {
  assert.equal(gcd(BigInt(a), BigInt(b)), 1n);
}

function sections(a, b = 1n) {
  const s = a ** 6n - 4n * b ** 6n;
  const term = 6n * a ** 3n * b ** 3n;
  return [b * (s + term), a * s, b * (s - term), a * (s + 12n * b ** 6n)];
}

function value(a, b = 1n) {
  const [A, B, C, D] = sections(a, b);
  const n = A ** 3n + B ** 3n;
  assert.equal(n, C ** 3n + D ** 3n);
  return n;
}

// Equality at 22 distinct integers certifies this polynomial identity of degree at most 21.
for (let x = 0n; x <= 21n; x++) value(x);
assert.deepEqual(sections(2n), [108n, 120n, 12n, 144n]);
assert.equal(value(1n), 0n);
const [A1, B1] = sections(1n);
assert.equal(3n * (A1 ** 2n * (6n + 18n) + B1 ** 2n * (7n - 4n)), 729n);
assert.equal(gcd(24300n, 271n), 1n);

function prime(n) {
  for (let p = 2n; p * p <= n; p++) if (n % p === 0n) return false;
  return n >= 2n;
}

const pools = [[7n], [7n, 13n], [7n, 13n, 19n]];
for (const pool of pools) {
  const M = pool.reduce((a, b) => a * b, 1n);
  let u = M * M + 1n;
  while (!prime(u)) u++;
  assert(u < 2n * M * M);
  const a = M * ((2n * u) / M);
  const b = a - u;
  const [A, B, C, D] = sections(a, b);
  const N = value(a, b);
  assert(N > 0n);
  assert.equal(gcd(a, b), 1n);
  assert.equal(N % u, 0n);
  assert.notEqual(N % (u * u), 0n);
  for (const p of pool) {
    assert.equal(gcd(6n * N, p), 1n);
    for (const [first, second] of [[A, B], [C, D]]) {
      assert.equal((first + 4n * b ** 7n) % p, 0n);
      assert.equal(second % p, 0n);
      assert.equal((first ** 3n - N) % p, 0n);
    }
  }
}

// Nested divisibility tests on Z/4 x Z/4 x Z/3, including mixed-order quotients.
const elements = [];
for (let x = 0; x < 4; x++) for (let y = 0; y < 4; y++) {
  for (let z = 0; z < 3; z++) elements.push([x, y, z]);
}
const tests = [
  ([x]) => x % 2 === 0, ([x]) => x === 0,
  ([, y]) => y % 2 === 0, ([, y]) => y === 0,
  ([x, y]) => (x + y) % 4 === 0, ([,, z]) => z === 0,
  ([x, y, z]) => (x + y) % 2 === 0 && z === 0,
  ([x, y, z]) => (x + 2 * y) % 4 === 0 && z === 0,
];
function kernel(indices) {
  return elements.filter(v => indices.every(i => tests[i](v)));
}
const certificates = new Map();
for (const v of elements) {
  const hits = tests.map((_, i) => i).filter(i => tests[i](v));
  const size = kernel(hits).length;
  let keep = [...hits];
  for (const i of hits) {
    const trial = keep.filter(j => j !== i);
    if (kernel(trial).length === size) keep = trial;
  }
  let primaryRank = 0;
  for (const p of [2, 3]) {
    const killed = elements.filter(([x, y, z]) =>
      hits.every(i => tests[i]([p * x % 4, p * y % 4, p * z % 3])));
    let torsion = killed.length / size;
    while (torsion > 1) {
      assert.equal(torsion % p, 0);
      torsion /= p;
      primaryRank++;
    }
  }
  assert(keep.length <= primaryRank);
  if (certificates.has(keep.join())) assert.equal(certificates.get(keep.join()), hits.join());
  certificates.set(keep.join(), hits.join());
}

// The row construction on F_5^4 with s(w)=w_0 and L_j(w)=w_j (j=1,2,3).
// For each binary mark, count kernels of the first one, two and three selected rows.
for (let mask = 0; mask < 8; mask++) {
  const v = [1, mask & 1, (mask >> 1) & 1, (mask >> 2) & 1];
  const counts = [0, 0, 0, 0];
  for (let n = 0; n < 5 ** 4; n++) {
    const w = v.map((_, i) => Math.floor(n / 5 ** i) % 5);
    counts[0]++;
    for (let j = 1; j < 4 && w[j] === (v[j] * w[0]) % 5; j++) counts[j]++;
  }
  assert.deepEqual(counts, [625, 125, 25, 5]);
}

console.log('Passed: two representation counts, the section identity, three prime pools, ' +
  certificates.size + ' denominator patterns, and eight finite-field marks.');
