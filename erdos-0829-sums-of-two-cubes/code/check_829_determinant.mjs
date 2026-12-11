import assert from 'node:assert/strict';

const mod = (a, m) => ((a % m) + m) % m;

function valuation(a, p) {
  if (a === 0n) return Infinity;
  let exponent = 0;
  while (a % p === 0n) { a /= p; exponent++; }
  return exponent;
}

// Lift a simple cube root one base-p digit at a time.
function liftCube(target, seed, p, precision) {
  let root = mod(seed, p), modulus = p;
  assert.equal(mod(root ** 3n - target, p), 0n);
  const derivative = mod(3n * root ** 2n, p);
  let inverse = 1n;
  while (inverse < p && mod(inverse * derivative, p) !== 1n) inverse++;
  assert(inverse < p);
  for (let i = 1; i < precision; i++) {
    const correction = target - root ** 3n;
    assert.equal(correction % modulus, 0n);
    root += modulus * mod((correction / modulus) * inverse, p);
    modulus *= p;
  }
  assert.equal(mod(root ** 3n - target, modulus), 0n);
  return root;
}

// Fraction-free Bareiss elimination on the standard x^i y^j basis.
function determinant(points, degree) {
  const matrix = points.map(([x, y]) => {
    const row = [];
    for (let total = 0; total <= degree; total++) {
      for (let i = 0; i <= Math.min(2, total); i++) {
        row.push(x ** BigInt(i) * y ** BigInt(total - i));
      }
    }
    return row;
  });
  const size = matrix.length;
  assert.equal(size, 3 * degree);
  assert(matrix.every(row => row.length === size));
  let previous = 1n, sign = 1n;
  for (let k = 0; k < size - 1; k++) {
    const pivotRow = matrix.findIndex((row, i) => i >= k && row[k] !== 0n);
    if (pivotRow < 0) return 0n;
    if (pivotRow !== k) {
      [matrix[k], matrix[pivotRow]] = [matrix[pivotRow], matrix[k]];
      sign = -sign;
    }
    const pivot = matrix[k][k];
    for (let i = k + 1; i < size; i++) {
      for (let j = k + 1; j < size; j++) {
        const numerator = pivot * matrix[i][j] - matrix[i][k] * matrix[k][j];
        assert.equal(numerator % previous, 0n);
        matrix[i][j] = numerator / previous;
      }
      matrix[i][k] = 0n;
    }
    previous = pivot;
  }
  return sign * matrix[size - 1][size - 1];
}

function checkLocal(p, e, d, branch, mixed) {
  const r = 3 * d, lastGcdExponent = Math.floor(e / 3);
  const n = (p + 1n) * p ** BigInt(e);
  const precision = e * d * d + r * r + 8;
  const modulus = p ** BigInt(precision);
  const effectiveExponent = e - 2 * lastGcdExponent;
  const zeta = liftCube(-1n, branch, p, precision);
  assert.equal(valuation(n, p), e);
  const points = [];
  const actualGcdExponents = new Set();
  for (let i = 0; i < r; i++) {
    const a = mixed ? i % (lastGcdExponent + 1) : 0;
    const scale = p ** BigInt(a);
    const E = e - 3 * a;
    // For E>0, use successive positive units as y-coordinates before scaling.
    // For E=0, the reduced RHS is 1 mod p and the seed (1,0) works.
    const v = E ? BigInt(i + 1 + Math.floor(i / (Number(p) - 1))) : p * BigInt(i + 1);
    const seed = E ? branch * v : 1n;
    const u = liftCube(n / scale ** 3n - v ** 3n, seed, p, precision - 3 * a);
    const x = scale * u, y = scale * v;
    const gcdExponent = Math.min(valuation(x, p), valuation(y, p));
    assert.equal(gcdExponent, a);
    actualGcdExponents.add(gcdExponent);
    assert.equal(mod(x ** 3n + y ** 3n - n, modulus), 0n);
    assert(valuation(x - zeta * y, p) >= (E ? e - 2 * a : a));
    points.push([x, y]);
  }
  assert.equal(actualGcdExponents.size, mixed ? lastGcdExponent + 1 : 1);
  assert.equal(new Set(points.map(pair => pair.join('/'))).size, r);
  const observed = valuation(determinant(points, d), p);
  const required = (mixed ? effectiveExponent : e) * d * d;
  assert(observed >= required && observed < precision);
  return observed;
}

let localMatrices = 0, sharpPrimitive = 0;
for (const [p, e, d] of [[2n, 3, 2], [5n, 2, 2], [7n, 4, 2], [13n, 6, 3], [17n, 5, 3], [31n, 3, 4]]) {
  const branches = [];
  for (let z = 0n; z < p; z++) if (mod(z ** 3n + 1n, p) === 0n) branches.push(z);
  assert.equal(branches.length, p % 3n === 1n ? 3 : 1);
  for (const mixed of (e >= 3 ? [false, true] : [false])) {
    const lower = (mixed ? e - 2 * Math.floor(e / 3) : e) * d * d;
    const values = branches.map(z => checkLocal(p, e, d, z, mixed));
    localMatrices += values.length;
    if (!mixed && p > BigInt(3 * d)) sharpPrimitive += values.filter(v => v === lower).length;
    console.log(`local p=${p} e=${e} d=${d} ${mixed ? 'mixed' : 'primitive'}; ` +
      `branches=${branches.join(',')} required=${lower} observed=${values.join(',')}`);
  }
}
assert(sharpPrimitive > 0);

// Lift unit points at the ramified prime, where the derivative has valuation one.
function liftAtThree(n, y, precision) {
  let x = -y, step = 3n;
  assert.equal(mod(x ** 3n + y ** 3n - n, 9n), 0n);
  for (let level = 2; level < precision; level++) {
    const next = step * 9n;
    x = [x, x + step, x + 2n * step].find(candidate =>
      mod(candidate ** 3n + y ** 3n - n, next) === 0n);
    assert.notEqual(x, undefined);
    step *= 3n;
  }
  return x;
}

function checkBranchOccupancies(p, exponent, degree, counts) {
  const roots = [];
  for (let z = 0n; z < p; z++) if (mod(z ** 3n + 1n, p) === 0n) roots.push(z);
  assert.equal(counts.length, roots.length);
  assert.equal(counts.reduce((a, b) => a + b, 0), 3 * degree);
  const rhs = (p + 1n) * p ** BigInt(exponent);
  const precision = (exponent + 9) * degree ** 2 + 8;
  const modulus = p ** BigInt(precision);
  const points = [];
  let y = 0n;
  for (const [branch, count] of counts.entries()) {
    for (let i = 0; i < count; i++) {
      do { y++; } while (y % p === 0n);
      const x = p === 3n ? liftAtThree(rhs, y, precision) :
        liftCube(rhs - y ** 3n, roots[branch] * y, p, precision);
      assert.equal(mod(x ** 3n + y ** 3n - rhs, modulus), 0n);
      assert.equal(mod(x - roots[branch] * y, p), 0n);
      assert.equal(valuation(x, p), 0);
      points.push([x, y]);
    }
  }
  const required = p === 3n ?
    (exponent - 1) * degree ** 2 - (degree - 1) * (degree - 2) / 2 :
    Math.max(...counts.map(k => exponent * Math.floor(Math.max(0, k - degree) ** 2 / 4)));
  const observed = valuation(determinant(points, degree), p);
  assert(observed >= required && observed < precision);
  console.log('branch occupancies p=' + p + ' e=' + exponent + ' d=' + degree +
    ' counts=' + counts.join('/') + ' required=' + required + ' observed=' + observed);
  return { required, observed };
}

const branchChecks = [
  [13n, 2, 3, [3, 3, 3]], [13n, 2, 3, [5, 3, 1]], [31n, 3, 4, [8, 3, 1]],
  [31n, 3, 4, [1, 1, 10]], [43n, 2, 4, [0, 7, 5]], [43n, 3, 4, [9, 2, 1]],
  [43n, 3, 4, [11, 0, 1]], [3n, 2, 2, [6]], [3n, 3, 3, [9]], [3n, 5, 4, [12]]
].map(args => checkBranchOccupancies(...args));
assert(branchChecks.some(({ required, observed }) => required > 0 && required === observed));

// Silverman's four unordered positive representations (Taxicabs and Sums of Two Cubes, p. 336).
const n = 26059452841000n;
const four = [[29620n, 4170n], [28810n, 12900n], [28423n, 14577n], [24940n, 21930n]];
const exactPoints = [...four, [4170n, 29620n], [12900n, 28810n]];
for (const [x, y] of exactPoints) assert.equal(x ** 3n + y ** 3n, n);
const exactDet = determinant(exactPoints, 2);
for (const p of [2n, 5n]) {
  assert.equal(valuation(n, p), 3);
  assert(exactPoints.every(([x, y]) => (x + y) % p === 0n));
  assert.deepEqual(new Set(exactPoints.map(([x, y]) => Math.min(valuation(x, p), valuation(y, p)))), new Set([0, 1]));
  assert(valuation(exactDet, p) >= 4);
}
assert.notEqual(exactDet, 0n);
assert.equal(exactDet % (10n ** 4n), 0n);
console.log(`integer n=${n} d=2; determinant=${exactDet}, v2=${valuation(exactDet, 2n)}, v5=${valuation(exactDet, 5n)}`);
console.log(`${localMatrices} local matrices passed; ${sharpPrimitive} primitive large-prime cases attained e*d^2.`);
