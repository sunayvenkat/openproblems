// Run with Node.js. All point arithmetic on y² = x³ − 432·1729² is exact.
import assert from 'node:assert/strict';

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

function fraction(a, b = 1n) {
  assert.notEqual(b, 0n);
  const k = gcd(a, b) * (b < 0n ? -1n : 1n);
  return [a / k, b / k];
}
function add([a, b], [c, d]) { return fraction(a * d + b * c, b * d); }
function subtract([a, b], [c, d]) { return fraction(a * d - b * c, b * d); }
function multiply([a, b], [c, d]) { return fraction(a * c, b * d); }
function divide([a, b], [c, d]) { return fraction(a * d, b * c); }

function addPoints(left, right) {
  if (left === null) return right;
  if (right === null) return left;
  const [x, y] = left, [u, v] = right;
  let slope;
  if (subtract(x, u)[0] === 0n) {
    if (add(y, v)[0] === 0n) return null;
    slope = divide(multiply(fraction(3n), multiply(x, x)), multiply(fraction(2n), y));
  } else {
    slope = divide(subtract(v, y), subtract(u, x));
  }
  const newX = subtract(subtract(multiply(slope, slope), x), u);
  return [newX, subtract(multiply(slope, subtract(x, newX)), y)];
}

function times(k, point) {
  if (k < 0) return times(-k, [point[0], subtract(fraction(0n), point[1])]);
  let sum = null;
  while (k > 0) {
    if (k % 2 === 1) sum = addPoints(sum, point);
    k = Math.floor(k / 2);
    if (k > 0) point = addPoints(point, point);
  }
  return sum;
}

function reduce(point, q) {
  if (point === null || point[0][1] % q === 0n) return null;
  return point.map(([a, b]) => ((a % q + q) * (b % q) ** (q - 2n)) % q);
}
function valuation(a, q) {
  assert.notEqual(a, 0n);
  let v = 0;
  while (a % q === 0n) { a /= q; v++; }
  return v;
}

const d = 1729n;
const P = [fraction(1596n), fraction(52668n)];
const Q = [fraction(1092n), fraction(3276n)];
const combination = (i, j) => addPoints(times(i, P), times(j, Q));
for (const [q, order, ratio] of [[41n, 42, 2], [67n, 84, 1]]) {
  let pointCount = 1;
  for (let x = 0n; x < q; x++) for (let y = 0n; y < q; y++) {
    if ((y ** 2n - x ** 3n + 432n * d ** 2n) % q === 0n) pointCount++;
  }
  assert.equal(pointCount, order);
  assert.notEqual(reduce(times(order / 7, Q), q), null);
  assert.equal(reduce(times(order / 7, combination(1, -ratio)), q), null);
}

const R = combination(1, 1), A = combination(4, -8), B = combination(11, -1);
assert.deepEqual(addPoints(A, times(7, R)), B);
assert.deepEqual(reduce(R, 41n), [28n, 13n]);
assert.equal(reduce(times(7, R), 41n), null);
assert.deepEqual(reduce(times(-6, R), 41n), [28n, 13n]);

const valuationsAt7 = [], pairs = [];
for (const [x, y] of [A, B]) {
  const t = divide(fraction(12n * d), x);
  assert.equal(valuation(t[0], 41n) - valuation(t[1], 41n), 2);
  valuationsAt7.push(valuation(t[0], 7n) - valuation(t[1], 7n));
  const pair = [add(fraction(36n * d), y), subtract(fraction(36n * d), y)]
    .map(value => divide(value, multiply(fraction(6n), x)));
  assert.ok(pair.every(([a]) => a > 0n));
  assert.equal(pair[0][1], pair[1][1]);
  pairs.push(pair);
}
assert.equal(valuationsAt7[0] - valuationsAt7[1], 1);
const [denA, denB] = pairs.map(pair => pair[0][1]);
assert.deepEqual([denA.toString().length, denB.toString().length], [103, 137]);
assert.equal(gcd(denA, denB), 861n);
let m = 1n;
for (const pair of pairs) for (const [, b] of pair) m = m * b / gcd(m, b);
assert.equal(m, denA * denB / 861n);
assert.equal(m.toString().length, 236);
const n = d * m ** 3n;
for (const pair of pairs) {
  const [a, b] = pair.map(([u, v]) => u * (m / v));
  assert.equal(a ** 3n + b ** 3n, n);
}
assert.equal(n.toString().length, 710);
console.log('Verified two independent directions, a common 710-digit cube sum, and the nonzero row (28,13) at 41.');
