// Run with Node.js. All curve computations use exact rational arithmetic.
import assert from 'node:assert/strict';

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function fraction(numerator, denominator = 1n) {
  assert.notEqual(denominator, 0n);
  const common = gcd(numerator, denominator) * (denominator < 0n ? -1n : 1n);
  return [numerator / common, denominator / common];
}

function add([a, b], [c, d]) { return fraction(a * d + c * b, b * d); }
function subtract([a, b], [c, d]) { return fraction(a * d - c * b, b * d); }
function multiply([a, b], [c, d]) { return fraction(a * c, b * d); }
function divide([a, b], [c, d]) { return fraction(a * d, b * c); }
function cube([a, b]) { return [a ** 3n, b ** 3n]; }

const d = 35n;
const curveConstant = -432n * d ** 2n;
const generator = [fraction(84n), fraction(252n)];

function addPoints(left, right) {
  if (left === null) return right;
  if (right === null) return left;
  const [x, y] = left;
  const [u, v] = right;
  let slope;
  if (subtract(x, u)[0] === 0n) {
    if (add(y, v)[0] === 0n) return null;
    slope = divide(multiply(fraction(3n), multiply(x, x)), multiply(fraction(2n), y));
  } else {
    slope = divide(subtract(v, y), subtract(u, x));
  }
  const newX = subtract(subtract(multiply(slope, slope), x), u);
  const newY = subtract(multiply(slope, subtract(x, newX)), y);
  return [newX, newY];
}

function multiple(index) {
  let result = null;
  let summand = generator;
  while (index > 0) {
    if (index % 2 === 1) result = addPoints(result, summand);
    index = Math.floor(index / 2);
    if (index > 0) summand = addPoints(summand, summand);
  }
  return result;
}

function fermatPair([x, y]) {
  assert.deepEqual(multiply(y, y), add(cube(x), fraction(curveConstant)));
  const sixX = multiply(fraction(6n), x);
  const u = divide(add(fraction(36n * d), y), sixX);
  const v = divide(subtract(fraction(36n * d), y), sixX);
  assert.ok(u[0] > 0n && v[0] > 0n);
  assert.deepEqual(add(cube(u), cube(v)), fraction(d));
  return [u, v];
}

function valuation(value, prime) {
  assert.notEqual(value, 0n);
  let exponent = 0;
  while (value % prime === 0n) {
    exponent++;
    value /= prime;
  }
  return exponent;
}

function isPrime(value) {
  if (value < 2n) return false;
  for (let trial = 2n; trial * trial <= value; trial++) {
    if (value % trial === 0n) return false;
  }
  return true;
}

function lcm(a, b) { return a / gcd(a, b) * b; }

// A group of order 6p in which 6P is nonzero rules out P being a
// rational p-fold multiple. Test both p=5 and the split prime p=7.
const sixTimes = multiple(6);
for (const [q, p, coordinates] of [[29n, 5, [27n, 19n]], [41n, 7, [7n, 24n]]]) {
  assert.ok(isPrime(q));
  assert.notEqual(6n * curveConstant % q, 0n);
  let groupOrder = 1;
  for (let x = 0n; x < q; x++) {
    for (let y = 0n; y < q; y++) {
      if ((y ** 2n - x ** 3n - curveConstant) % q === 0n) groupOrder++;
    }
  }
  assert.equal(groupOrder, 6 * p);
  for (const [i, expected] of coordinates.entries()) {
    const [numerator, denominator] = sixTimes[i];
    assert.notEqual(denominator % q, 0n);
    assert.equal((numerator - expected * denominator) % q, 0n);
  }
}

const indices = [1, 3, 19, 23, 43];
const witnesses = [1009n, 67n, 81973n, 109n];
assert.ok(witnesses.every(isPrime));
assert.ok(indices.every(k => k % 5 !== 0 && k % 7 !== 0));
const points = indices.map(multiple);
const pairs = points.map(fermatPair);
const gamma = points.map(([x]) => divide(cube(x), fraction(432n * d ** 2n)));
for (let i = 0; i < pairs.length; i++) {
  const [u, v] = pairs[i];
  assert.deepEqual(gamma[i], divide(fraction(4n * d), cube(add(u, v))));
}

// The valuation matrix for gamma(kP)/gamma(P) is exactly 3 times the
// identity. Its rank modulo both five and seven proves affine independence.
for (const [row, prime] of witnesses.entries()) {
  for (let column = 1; column < gamma.length; column++) {
    const [a, b] = divide(gamma[column], gamma[0]);
    assert.equal(valuation(a, prime) - valuation(b, prime), row === column - 1 ? 3 : 0);
  }
}

function clearPairs(rationalPairs) {
  let scale = 1n;
  for (const pair of rationalPairs) {
    for (const [, denominator] of pair) scale = lcm(scale, denominator);
  }
  const n = d * scale ** 3n;
  const distinct = new Set();
  for (const pair of rationalPairs) {
    const [a, b] = pair.map(([u, v]) => u * (scale / v));
    assert.equal(a ** 3n + b ** 3n, n);
    distinct.add(a < b ? a.toString() : b.toString());
  }
  assert.equal(distinct.size, rationalPairs.length);
  return { n, scale };
}

const smallExample = clearPairs(pairs.slice(0, 2));
assert.deepEqual(smallExample, { n: 209680989963480n, scale: 18162n });

// Enumerate the entire smaller example. The cube complementary to a^3
// decreases as a increases, so the candidate b only moves downwards.
let b = 1n;
while (b ** 3n < smallExample.n) b *= 2n;
const allPairs = [];
for (let a = 0n; a <= b; a++) {
  const complement = smallExample.n - a ** 3n;
  while (b ** 3n > complement) b--;
  if (a <= b && b ** 3n === complement) allPairs.push([a, b]);
}
assert.deepEqual(allPairs, [[8693n, 59347n], [36324n, 54486n]]);
const { n } = clearPairs(pairs);
assert.equal(n.toString().length, 4370);
console.log('Verified the group orders 30 and 42, and the nonzero reductions of 6P at 29 and 41.');
console.log('Exhaustively verified exactly two unordered representations of 35 * 18162^3.');
console.log(`Verified five distinct marked pairs at one ${n.toString().length}-digit integer and four independent valuation witnesses modulo five and seven.`);
