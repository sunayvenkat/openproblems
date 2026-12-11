import assert from 'node:assert/strict';

// The four unordered primitive representations used in the manuscript.
const n = 1801049058342701083n;
const primes = [7n, 31n, 37n, 43n, 163n, 193n, 9151n, 18121n];
const pairs = [
  [92227n, 1216500n], [136635n, 1216102n],
  [341995n, 1207602n], [600259n, 1165884n],
].flatMap(([x, y]) => [[x, y], [y, x]]);

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function isPrime(value) {
  for (let divisor = 2n; divisor * divisor <= value; divisor++) {
    if (value % divisor === 0n) return false;
  }
  return value > 1n;
}

assert.equal(primes.reduce((a, b) => a * b), n);
for (const p of primes) {
  assert.equal(p % 3n, 1n);
  assert(isPrime(p));
}
let minDifferingProduct = n;
let comparisons = 0;
for (const [i, [x, y]] of pairs.entries()) {
  assert.equal(x ** 3n + y ** 3n, n);
  assert.equal(gcd(x, y), 1n);
  assert.equal(gcd(y, n), 1n);
  const zeroSupport = primes.filter(p => (x + y) % p === 0n);
  assert.equal(zeroSupport.reduce((a, b) => a * b, 1n), x + y);
  for (const [u, v] of pairs.slice(0, i)) {
    const determinant = x * v - y * u;
    const absolute = determinant < 0n ? -determinant : determinant;
    assert(absolute > 0n && absolute ** 3n <= n ** 2n);
    const differing = primes.filter(p => determinant % p !== 0n);
    const product = differing.reduce((a, b) => a * b, 1n);
    assert.equal(determinant % (n / product), 0n);
    assert(product ** 3n >= n);
    if (product < minDifferingProduct) minDifferingProduct = product;
    comparisons++;
  }
}
assert.equal(comparisons, 28);
assert.equal(minDifferingProduct, 66632671n);
console.log(`${comparisons} arithmetic word comparisons passed. Minimum differing-prime product ${minDifferingProduct}.`);

// Exact Fourier certificate on (Z/3)^3 for weights 1, 2, 4.
// f(0) = 21 and f(±e_i) = 3, 7, 21. The even transform is real and integral.
const weights = [1, 2, 4];
const axisValues = [3, 7, 21];
const words = Array.from({length: 27}, (_, i) => [i % 3, Math.floor(i / 3) % 3, Math.floor(i / 9)]);
const sigma = 5;
const kernel = words.map(z => {
  const directions = z.map(symbol => symbol === 0 ? 2 : -1);
  const eigenvalue = directions.reduce((sum, value, i) => sum + value * weights[i], 0);
  const transform = directions.reduce((sum, value, i) => sum + value * axisValues[i], 21);
  return (eigenvalue - sigma) * transform ** 2;
});
const coefficients = words.map(x => {
  let numerator = 0;
  for (const [i, z] of words.entries()) {
    const dot = x.reduce((sum, value, j) => sum + value * z[j], 0);
    numerator += kernel[i] * (dot % 3 === 0 ? 2 : -1);
  }
  // 2 cos(2π dot/3) equals 2 or −1. Opposite frequencies cancel the sine.
  assert.equal(numerator % (2 * words.length), 0);
  return numerator / (2 * words.length);
});
assert.equal(kernel[0], 62001);
assert.equal(coefficients[0], 5031);
assert.equal(Math.min(...coefficients), 529);
const code = words.filter(([a, b]) => a === b);
let kernelSum = 0;
for (const x of code) {
  for (const y of code) {
    const difference = x.map((v, i) => (v + 3 - y[i]) % 3);
    const index = difference[0] + 3 * difference[1] + 9 * difference[2];
    if (index !== 0) assert(kernel[index] <= 0);
    kernelSum += kernel[index];
  }
}
assert.equal(code.length, 9);
assert(coefficients[0] * code.length ** 2 <= kernelSum && kernelSum <= code.length * kernel[0]);
console.log(`All ${words.length} Fourier coefficients passed. Mean ${coefficients[0]}, minimum ${Math.min(...coefficients)}, K(0) ${kernel[0]}.`);

// In the 12-prime example in pure-cubic.md, construct local words for divisors
// in the entire allowed window and test their pairwise distances exactly.
const pool = [10001521n, 10013401n, 10031761n, 10119601n, 10156681n, 10196281n,
  10298521n, 10410121n, 10512721n, 10562401n, 10656361n, 10908721n];
assert(pool.every(isPrime));
assert.equal(new Set(pool).size, pool.length);
const products = [1n];
for (const p of pool) products.push(...products.map(value => value * p));
const full = products.length - 1;
const target = products[full];
const hasDistance = products.map(value => value ** 3n >= target);

function modularPower(base, exponent, modulus) {
  let result = 1n;
  while (exponent > 0n) {
    if (exponent % 2n === 1n) result = result * base % modulus;
    base = base ** 2n % modulus;
    exponent /= 2n;
  }
  return result;
}

function integerSquareRoot(value) {
  let root = 1n << BigInt(Math.ceil(value.toString(2).length / 2));
  while (true) {
    const next = (root + value / root) / 2n;
    if (next >= root) return root;
    root = next;
  }
}

// A word has a mask for zeros and a mask for positive signs. All remaining
// coordinates are negative. A differing zero or a differing sign contributes.
function separated(left, right) {
  const sharedNonzeros = full ^ (left.zeros | right.zeros);
  const oppositeSigns = (left.positive ^ right.positive) & sharedNonzeros;
  return hasDistance[(left.zeros ^ right.zeros) | oppositeSigns];
}

let divisorsInWindow = 0;
const localWords = [];
for (const [zeros, s] of products.entries()) {
  if (s ** 3n < target || s ** 3n > 4n * target) continue;
  divisorsInWindow++;
  const numerator = 4n * (target / s) - s * s;
  assert.equal(numerator % 3n, 0n);
  const discriminant = numerator / 3n;
  assert(discriminant > 0n && discriminant <= s * s);
  assert.notEqual(integerSquareRoot(discriminant) ** 2n, discriminant);
  assert.equal(discriminant % 8n, 1n);
  for (const p of [3n, 5n, ...pool]) {
    assert.equal(modularPower(discriminant % p, (p - 1n) / 2n, p), 1n);
  }

  const nonzeros = full ^ zeros;
  // Enumerate the subsets of the nonzero mask in descending order.
  for (let positive = nonzeros; ; positive = (positive - 1) & nonzeros) {
    const word = {zeros, positive};
    const inverse = {zeros, positive: nonzeros ^ positive};
    if (localWords.every(other => separated(word, other) && separated(inverse, other))) {
      assert(separated(word, inverse));
      localWords.push(word, inverse);
      break;
    }
    if (positive === 0) break;
  }
}
assert.equal(divisorsInWindow, 240);
assert.equal(localWords.length, 292);
let distanceChecks = 0;
for (const [i, word] of localWords.entries()) {
  for (const other of localWords.slice(0, i)) {
    assert(separated(word, other));
    distanceChecks++;
  }
}
assert.equal(distanceChecks, 42486);
console.log(`${divisorsInWindow} locally square discriminants, zero integer squares. ${localWords.length} words passed ${distanceChecks} pairwise distance checks.`);
