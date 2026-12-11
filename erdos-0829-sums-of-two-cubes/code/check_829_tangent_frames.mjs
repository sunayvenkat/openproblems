import assert from 'node:assert/strict';

const gcd = (a, b) => b ? gcd(b, a % b) : (a < 0n ? -a : a);
const mod = (a, m) => ((a % m) + m) % m;

function inverse(a, m) {
  let [u, v, x, y] = [a, m, 1n, 0n];
  while (v) {
    const q = u / v;
    [u, v, x, y] = [v, u - q * v, y, x - q * y];
  }
  assert.equal(u, 1n);
  return mod(x, m);
}

function determinant(matrix) {
  if (matrix.length === 1) return matrix[0][0];
  return matrix[0].reduce((sum, value, i) => {
    const minor = matrix.slice(1).map(row => row.filter((_, j) => j !== i));
    return sum + (i % 2 ? -value : value) * determinant(minor);
  }, 0n);
}

function checkFiber(pairs, expectedIndex) {
  const n = pairs[0][0] ** 3n + pairs[0][1] ** 3n;
  const labels = pairs.map(([a, b]) => {
    assert(a <= b && gcd(a, b) === 1n);
    assert.equal(a ** 3n + b ** 3n, n);
    const s = a + b;
    const z = mod(b * b * inverse(a, n), n);
    assert.equal(z, mod(n / s * inverse(a, s) + b - a, n));
    assert.equal(mod(z * z + a * b, n), 0n);
    assert.equal(mod(z ** 3n - a ** 3n, n), 0n);
    return z;
  });
  let latticeIndex = 0n;
  let edgeProduct = 1n;
  for (let i = 0; i < pairs.length; i++) {
    for (let j = 0; j < i; j++) {
      const [a, b] = pairs[i];
      const [c, d] = pairs[j];
      const edge = gcd(n, labels[i] - labels[j]);
      const numerators = [c * a * a + d * d * b, c * b * b - d * d * a,
        d * a * a - c * c * b, d * b * b + c * c * a];
      assert.equal(numerators.reduce(gcd, n), edge);
      assert.equal(2n * n - numerators[0] - numerators[3],
        (a - c) ** 2n * (a + c) + (b - d) ** 2n * (b + d));
      latticeIndex = gcd(latticeIndex, a * d - b * c);
      edgeProduct *= edge;
    }
  }
  if (expectedIndex !== undefined) assert.equal(latticeIndex, expectedIndex);
  const rows = pairs.map(([a, b]) => [1n, -a * b, a ** 3n, (a * b) ** 2n].slice(0, pairs.length));
  const value = determinant(rows);
  assert.notEqual(value, 0n);
  assert.equal(value % edgeProduct, 0n);
  console.log('N', String(n), 'lattice index', String(latticeIndex), 'edge gcd product', String(edgeProduct));
}

function subgroup(points, n) {
  const residue = x => ((x % n) + n) % n;
  const generators = points.map(([a, b]) =>
    [1 - a * b, a * a, -b * b, 1 + a * b].map(residue));
  const matrices = [[1, 0, 0, 1]];
  const seen = new Set([matrices[0].join(',')]);
  for (let i = 0; i < matrices.length; i++) {
    const [a, b, c, d] = matrices[i];
    for (const [x, y, z, w] of generators) {
      const next = [a * x + b * z, a * y + b * w, c * x + d * z, c * y + d * w].map(residue);
      const key = next.join(',');
      if (!seen.has(key)) {
        seen.add(key);
        matrices.push(next);
      }
    }
  }
  return matrices;
}

function valuation(x, p) {
  if (!x) return Infinity;
  let e = 0;
  while (x % p === 0) {
    x /= p;
    e++;
  }
  return e;
}

const localCases = [
  [2, 1, [2], 4], [2, 1, [2, 4], 5], [2, 2, [4, 8], 5],
  [3, 1, [3], 3], [3, 1, [3, 6], 3], [3, 1, [3, 12], 3], [5, 1, [5, 10], 2],
];
for (const [p, e, slopes, k] of localCases) {
  const t = slopes.find(z => valuation(z, p) === e);
  const f = Math.min(3 * e, ...slopes.map(z => valuation(z * (z - t), p)));
  const n = p ** k;
  const image = subgroup([[1, 0], ...slopes.map(z => [1, z])], n);
  const first = p ** Math.min(e, k);
  const second = p ** Math.min(f, k);
  assert.equal(image.length, n ** 3 / (first * second));
  assert(image.every(([a, , c]) => (a - 1) % first === 0 && (c - t * (a - 1)) % second === 0));
}

const taxicab = [[1n, 12n], [9n, 10n]];
const hollerbach = [[10230894n, 11824693n], [8518752n, 12818077n],
  [3515718n, 13891669n], [7975069n, 13039368n]];
const gascoigne = [[92227n, 1216500n], [136635n, 1216102n],
  [341995n, 1207602n], [600259n, 1165884n]];
checkFiber(taxicab, 98n);
checkFiber(hollerbach, 1n);
checkFiber(gascoigne);
const reduce = (pairs, n) => pairs.map(point => point.map(v => Number(v % BigInt(n))));
assert.equal(subgroup(reduce(taxicab, 15), 15).length, 2880);
assert.equal(subgroup(reduce(hollerbach, 6), 6).length, 144);
console.log('Verified seven prime-power images and two full composite images.');
