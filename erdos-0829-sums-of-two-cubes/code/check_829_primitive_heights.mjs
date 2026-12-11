import assert from 'node:assert/strict';

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

// Below this threshold the four half-sums argument is replaced by enumeration.
const limit = 12 ** 4 * 3 ** 3;
const counts = new Uint8Array(limit + 1);
for (let a = 1; 2 * a ** 3 <= limit; a++) {
  for (let b = a; a ** 3 + b ** 3 <= limit; b++) {
    if (gcd(BigInt(a), BigInt(b)) === 1n) counts[a ** 3 + b ** 3]++;
  }
}
const histogram = [0, 0, 0];
for (let n = 1; n <= limit; n++) {
  assert.ok(counts[n] <= 2);
  histogram[counts[n]]++;
}
assert.deepEqual(histogram, [558057, 1808, 7]);

const seedValue = 2724248230569896697541n;
const given = [
  [10230894n, 11824693n], [8518752n, 12818077n],
  [3515718n, 13891669n], [13039368n, 7975069n],
];
for (const [a, b] of given) {
  assert.equal(a ** 3n + b ** 3n, seedValue);
  assert.equal(gcd(a, b), 1n);
}

// Intersect the secant with the plane cubic and transpose the third point.
function sumSlope([a, b], [c, d]) {
  const u = c - a, v = d - b;
  const cubic = u ** 3n + v ** 3n;
  assert.notEqual(cubic, 0n);
  const numerator = -cubic - 3n * (a * u ** 2n + b * v ** 2n);
  const x = b * cubic + v * numerator, y = a * cubic + u * numerator;
  const g = gcd(x, y);
  return [x / g, y / g];
}

// One slope determines its point on F_N. Normalize joint signs so that two
// independently computed projective pairs have the same key.
function signedSumKey([a, b], [c, d]) {
  if (a === d && b === c) return 'O';
  let x, y;
  if (a === c && b === d) {
    x = -b * (2n * a ** 3n + b ** 3n);
    y = a * (a ** 3n + 2n * b ** 3n);
  } else {
    [x, y] = sumSlope([a, b], [c, d]);
  }
  const factor = (x < 0n || (x === 0n && y < 0n)) ? -gcd(x, y) : gcd(x, y);
  return [x / factor, y / factor].join(',');
}

function checkUniqueSignedSums(pairs, binaryLabels = pairs.map((_, i) => 2 ** i)) {
  const n = pairs[0][0] ** 3n + pairs[0][1] ** 3n;
  for (const [x, y] of pairs) {
    assert.equal(x ** 3n + y ** 3n, n);
    assert.equal(gcd(x, y), 1n);
  }
  const signed = pairs.concat(pairs.map(([x, y]) => [y, x]));
  const multiplicities = new Map();
  const orderedCounts = new Map();
  for (let i = 0; i < signed.length; i++) {
    for (let j = 0; j <= i; j++) {
      const key = signedSumKey(signed[i], signed[j]);
      multiplicities.set(key, (multiplicities.get(key) || 0) + 1);
      orderedCounts.set(key, (orderedCounts.get(key) || 0) + (i === j ? 1 : 2));
    }
  }
  const step = [2n, 7n].includes(n % 9n) ? 6n : 2n;
  function hasLargeNumerator(key) {
    const [x, y] = key.split(',').map(BigInt);
    const absY = y < 0n ? -y : y;
    return (step * (x > absY ? x : absY)) ** 3n >= n ** 2n;
  }
  for (const [key, count] of multiplicities) {
    if (key !== 'O' && hasLargeNumerator(key)) assert.equal(count, 1);
  }
  const m = pairs.length;
  for (let i = 0; i < m; i++) {
    assert.equal(multiplicities.get(signedSumKey(pairs[i], pairs[i])), 1);
    for (let j = 0; j < i; j++) {
      const plus = signedSumKey(pairs[i], pairs[j]);
      const minus = signedSumKey(pairs[i], signed[m + j]);
      assert.ok(hasLargeNumerator(plus) || hasLargeNumerator(minus));
    }
  }
  assert.ok(m ** 2 + m + 1 <= multiplicities.size && multiplicities.size <= 2 * m ** 2 + 1);
  const binaryCounts = new Map();
  for (const x of binaryLabels) {
    for (const y of binaryLabels) {
      const key = x ^ y;
      binaryCounts.set(key, (binaryCounts.get(key) || 0) + 1);
    }
  }
  const energy = counts => [...counts.values()].reduce((total, count) => total + count ** 2, 0);
  assert.equal(multiplicities.size, m ** 2 + m - 1 + 2 * binaryCounts.size);
  assert.equal(energy(orderedCounts), 6 * m ** 2 - 2 * m + 2 * energy(binaryCounts));
  if (n % 2n === 1n) {
    const oriented = pairs.map(([x, y]) => x % 2n === 1n ? [x, y] : [y, x]);
    const orientedCounts = new Map();
    for (const p of oriented) {
      for (const q of oriented) {
        const key = signedSumKey(p, q);
        orientedCounts.set(key, (orientedCounts.get(key) || 0) + 1);
      }
    }
    assert.equal(3 * energy(orientedCounts), 3 * m ** 2 - m + energy(binaryCounts));
  }
  return multiplicities.size;
}

const signedSamples = [
  [[1n,12n],[9n,10n]], [[8n,53n],[29n,50n]],
  [[17n,375n],[251n,333n]], [[8n,343n],[191n,322n]],
  [[517n,2468n],[709n,2456n],[1733n,2152n]],
  [[92227n,1216500n],[136635n,1216102n],[341995n,1207602n],[600259n,1165884n]],
  given,
];
// In the rank-three example the four signatures sum to zero. The other
// listed points are independent modulo doubling in their generated groups.
const signedCounts = signedSamples.map(pairs =>
  checkUniqueSignedSums(pairs, pairs === given ? [1, 2, 4, 7] : undefined));
assert.deepEqual(signedCounts, [9, 9, 9, 9, 19, 33, 27]);
console.log('Seven signed sumsets, checked using exact integer arithmetic:', signedCounts.join(', '));

const signedLimit = 100_000_000;
const byInteger = new Map();
for (let x = 1; 2 * x ** 3 <= signedLimit; x++) {
  for (let y = x; x ** 3 + y ** 3 <= signedLimit; y++) {
    const pair = [BigInt(x), BigInt(y)];
    if (gcd(...pair) !== 1n) continue;
    const n = x ** 3 + y ** 3;
    if (!byInteger.has(n)) byInteger.set(n, []);
    byInteger.get(n).push(pair);
  }
}
let repeated = 0;
for (const pairs of byInteger.values()) {
  if (pairs.length < 2) continue;
  checkUniqueSignedSums(pairs);
  repeated++;
}
assert.equal(repeated, 79);
console.log('Signed-sum uniqueness, parity counts and energies checked at all', repeated, 'repeated primitive inputs through', signedLimit);

const steps = 4;
const heightScale = 9000000n * 4n ** BigInt(steps);
function heightInterval([a, b]) {
  assert.equal(gcd(a, b), 1n);
  for (let j = 0; j < steps; j++) {
    const u = a ** 3n, v = b ** 3n;
    [a, b] = [-b * (2n * u + v), a * (u + 2n * v)];
    if (a % 3n === 0n && b % 3n === 0n) {
      a /= 3n;
      b /= 3n;
    }
  }
  const abs = n => n < 0n ? -n : n;
  const max = abs(a) > abs(b) ? abs(a) : abs(b);
  const bits = BigInt(max.toString(2).length - 1);
  // log(2) is between .693147 and .693148, log(6) < 1.8, log(3) < 1.1.
  return [3n * bits * 693147n - 1800000n,
          3n * (bits + 1n) * 693148n + 1100000n];
}

function add(x, y) { return [x[0] + y[0], x[1] + y[1]]; }
function sub(x, y) { return [x[0] - y[1], x[1] - y[0]]; }
function mul(x, y) {
  const products = [x[0]*y[0], x[0]*y[1], x[1]*y[0], x[1]*y[1]];
  const lo = products.reduce((a, b) => a < b ? a : b);
  const hi = products.reduce((a, b) => a > b ? a : b);
  return [lo, hi];
}

const heights = given.map(heightInterval);
const pairing = (i, j) =>
  sub(sub(heightInterval(sumSlope(given[i], given[j])), heights[i]), heights[j]);
// Entries below use a common denominator 2 * heightScale.
const a = add(heights[0], heights[0]), d = add(heights[1], heights[1]);
const f = add(heights[2], heights[2]);
const b = pairing(0, 1), c = pairing(0, 2), e = pairing(1, 2);
const bce = mul(b, mul(c, e));
let det = add(mul(a, mul(d, f)), add(bce, bce));
for (const term of [mul(a, mul(e, e)), mul(d, mul(c, c)), mul(f, mul(b, b))]) {
  det = sub(det, term);
}
const scale = (2n * heightScale) ** 3n;
assert.ok(94n * scale < det[0] && det[1] < 96n * scale);
const guaranteed = [det[0] / scale, (det[1] + scale - 1n) / scale];
console.log('Primitive counts through', limit, 'with 0, 1, or 2 pairs:', histogram);
console.log('Regulator of the first three seed points between',
            guaranteed[0].toString(), 'and', guaranteed[1].toString());

// Hyperplane intersection sums from the first three factorial moments.
function hyperplaneSum(rank, size, polynomial) {
  let differences = [0, 1, 2, 3].map(polynomial);
  let choose = 1;
  let sum = 0;
  for (let j = 0; j <= 3; j++) {
    sum += differences[0] * choose * (2 ** (rank - j) - 1);
    differences = differences.slice(1).map((v, i) => v - differences[i]);
    choose = choose * (size - j) / (j + 1);
  }
  return sum;
}
assert.equal(hyperplaneSum(5, 11, i => (i - 3) * (i - 5) * (i - 6)), -40);
assert.equal(hyperplaneSum(6, 19, i => (i - 6) ** 2 * (i - 10)), 63);
assert.equal(hyperplaneSum(7, 35, i => (i - 12) * (i - 13) * (i - 18)), 454);

// The abstract rank-five example has ten signatures and no seven-point
// subset in an affine three-space. It need not come from an integer fiber.
const vertices = [0, 1, 2, 4, 8];
const signatures = new Set();
for (let i = 0; i < vertices.length; i++) {
  for (let j = 0; j < i; j++) signatures.add(16 | (vertices[i] ^ vertices[j]));
}
assert.equal(signatures.size, 10);
let binaryEnergy = 0;
let binaryCubes = 0;
for (let h = 0; h < 32; h++) {
  for (let k = 0; k < 32; k++) {
    for (let x = 0; x < 32; x++) {
      const face = [x, x ^ h, x ^ k, x ^ h ^ k];
      const firstCount = face.filter(y => signatures.has(y)).length;
      if (firstCount === 4) binaryEnergy++;
      for (let l = 0; l < 32; l++) {
        const total = firstCount + face.filter(y => signatures.has(y ^ l)).length;
        if (total === 8) binaryCubes++;
        if (h && k && h !== k && ![0, h, k, h ^ k].includes(l)) assert.ok(total <= 6);
      }
    }
  }
}
const m = signatures.size;
assert.equal(binaryCubes, 7 * binaryEnergy - 14 * m ** 2 + 8 * m);
console.log('Rank-five binary example:', m, 'signatures, energy', binaryEnergy,
            'and', binaryCubes, 'ordered three-cubes.');
