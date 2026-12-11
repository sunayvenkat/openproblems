// Run with Node.js. All point arithmetic on y² = x³ − 432d² is exact.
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

function fermatPair(core, [x, y]) {
  assert.deepEqual(multiply(y, y),
    subtract(multiply(x, multiply(x, x)), fraction(432n * core ** 2n)));
  const sixX = multiply(fraction(6n), x);
  const coordinates = [add(fraction(36n * core), y), subtract(fraction(36n * core), y)]
    .map(value => divide(value, sixX));
  assert.equal(coordinates[0][1], coordinates[1][1]);
  const [[a, den], [b]] = coordinates;
  assert.equal(a ** 3n + b ** 3n, core * den ** 3n);
  return coordinates;
}

function commonCubeSum(core, pairs) {
  let multiplier = 1n;
  for (const [[, den]] of pairs) multiplier = multiplier / gcd(multiplier, den) * den;
  const n = core * multiplier ** 3n;
  const integralPairs = pairs.map(pair => {
    const [a, b] = pair.map(([numerator, den]) => numerator * (multiplier / den));
    assert.ok(a > 0n && b > 0n);
    assert.equal(a ** 3n + b ** 3n, n);
    return a < b ? [a, b] : [b, a];
  });
  return { multiplier, n, integralPairs };
}

function pointCount(core, q) {
  let count = 1;
  for (let x = 0n; x < q; x++) {
    for (let y = 0n; y < q; y++) {
      if ((y ** 2n - x ** 3n + 432n * core ** 2n) % q === 0n) count++;
    }
  }
  return count;
}

const d = 1729n;
const P = [fraction(1596n), fraction(52668n)];
const Q = [fraction(1092n), fraction(3276n)];
const combination = (i, j) => addPoints(times(i, P), times(j, Q));
for (const [q, order, ratio] of [[41n, 42, 2], [67n, 84, 1]]) {
  assert.equal(pointCount(d, q), order);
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
  pairs.push(fermatPair(d, [x, y]));
}
assert.equal(valuationsAt7[0] - valuationsAt7[1], 1);
const [denA, denB] = pairs.map(pair => pair[0][1]);
assert.deepEqual([denA.toString().length, denB.toString().length], [103, 137]);
assert.equal(gcd(denA, denB), 861n);
const witness = commonCubeSum(d, pairs);
assert.equal(witness.multiplier, denA * denB / 861n);
assert.equal(witness.multiplier.toString().length, 236);
assert.equal(witness.n.toString().length, 710);
console.log('Verified two independent directions, a common 710-digit cube sum, and the nonzero row (28,13) at 41.');

// On F_19 the rational basis generates two distinct points of order 2
// after reduction modulo 7 on the isogenous curve Y² = X³ + (19/2)².
const core19 = 19n;
const basis1 = [fraction(156n), fraction(1908n)];
const basis2 = [fraction(228n), fraction(3420n)];
for (const [basisPoint, expectedX] of [[basis1, 3n], [basis2, 6n]]) {
  const [u, v] = fermatPair(core19, basisPoint);
  const image = [
    subtract(fraction(0n), multiply(u, v)),
    subtract(multiply(u, multiply(u, u)), fraction(core19, 2n))
  ];
  assert.deepEqual(reduce(image, 7n), [expectedX, 0n]);
}

function sharedDepth(vectors, depth, root) {
  const [first, second] = vectors;
  assert.notEqual(first[0] * second[1] - first[1] * second[0], 0);
  const pairs = vectors.map(([i, j]) => {
    assert.equal(gcd(BigInt(i), BigInt(j)), 1n);
    const point = addPoints(times(i, basis1), times(j, basis2));
    const pair = fermatPair(core19, times(2, point));
    const [[u, den], [v]] = pair;
    assert.equal(valuation(den, 7n), depth);
    const [smaller, larger] = u < v ? [u, v] : [v, u];
    assert.equal((smaller - root * larger) % (7n ** BigInt(3 * depth)), 0n);
    return pair;
  });
  return { pairs, ...commonCubeSum(core19, pairs) };
}

const shallow = sharedDepth([[1, 0], [0, 1]], 1, 19n);
assert.equal(shallow.multiplier, 3351985n);
assert.equal(shallow.n, 715582647297069335875n);
assert.deepEqual(shallow.integralPairs, [[6629400n, 7513915n], [3160443n, 8810932n]]);
const deep = sharedDepth([[2, 9], [3, 10]], 2, 82682n);
const [deepDen1, deepDen2] = deep.pairs.map(([[, den]]) => den);
assert.equal(gcd(deepDen1, deepDen2), 49n);
assert.deepEqual([deepDen1, deepDen2, deep.multiplier, deep.n].map(v => v.toString().length),
  [90, 96, 184, 552]);
console.log('Verified the 21-digit and 552-digit cube sums with matching residues modulo 7³ and 7⁶.');

// Two independent reductions certify that the classes of the F_19 basis
// remain independent mod 7. The finite groups have order divisible by 7 once.
for (const [q, order, ratio] of [[13n, 21, 0], [41n, 42, 5]]) {
  assert.equal(pointCount(core19, q), order);
  assert.notEqual(reduce(times(order / 7, basis2), q), null);
  const difference = addPoints(basis1, times(-ratio, basis2));
  assert.equal(reduce(times(order / 7, difference), q), null);
}

// Check the entire positive fiber by exhausting the cubes through n.
const smallN = 175959000n;
const cubeRoots = new Map();
for (let a = 0n; a ** 3n <= smallN; a++) cubeRoots.set(a ** 3n, a);
const fullFiber = [];
for (const [cube, a] of cubeRoots) {
  const b = cubeRoots.get(smallN - cube);
  if (b !== undefined && a <= b) fullFiber.push([a, b]);
}
assert.equal(smallN, core19 * 210n ** 3n);
assert.deepEqual(fullFiber, [[70n, 560n], [198n, 552n], [315n, 525n]]);
const threeMarks = [
  times(2, basis2), addPoints(basis1, basis2), addPoints(basis1, times(2, basis2))
];
const threePairs = threeMarks.map(point => fermatPair(core19, point));
const fullCertificate = commonCubeSum(core19, threePairs);
assert.equal(fullCertificate.multiplier, 210n);
for (const pair of fullCertificate.integralPairs) {
  assert.ok(fullFiber.some(([a, b]) => a === pair[0] && b === pair[1]));
}
assert.deepEqual(fullFiber.map(([a, b]) => fraction(a + b, 210n)),
  [fraction(3n), fraction(25n, 7n), fraction(4n)]);
console.log('Verified all three pairs at 175959000 and the private valuation pivots giving indices 49 and 1.');

// A larger seven-point certificate uses no factorization. Repeated gcds
// leave only prime factors private to one numerator. A non-seventh-power
// residue then certifies a private exponent nonzero mod 7.
const indices = [-15, -10, -5, 0, 5, 10, 20];
const sevenMarks = indices.map(j => times(2, addPoints(basis1, times(j, basis2))));
const sevenPairs = sevenMarks.map(point => fermatPair(core19, point));
for (const [[, den]] of sevenPairs) assert.equal(valuation(den, 7n), 1);
const sevenCertificate = commonCubeSum(core19, sevenPairs);
assert.equal(sevenCertificate.multiplier.toString().length, 1737);
assert.equal(sevenCertificate.n.toString().length, 5211);
const labels = sevenMarks.map(([x]) => divide(fraction(12n * core19), x));
for (let i = 0; i < labels.length; i++) {
  let forbidden = 6n * core19;
  for (let j = 0; j < labels.length; j++) {
    if (i !== j) forbidden *= labels[j][0] * labels[j][1];
  }
  let privatePart = labels[i][0];
  let common = gcd(privatePart, forbidden);
  while (common > 1n) {
    privatePart /= common;
    common = gcd(privatePart, forbidden);
  }
  const residue = privatePart % 29n;
  assert.notEqual(residue, 0n);
  assert.notEqual(residue ** 4n % 29n, 1n);
}
console.log('Verified seven mixed directions on one 5211-digit input, with indices 7^10 and 1 for the selected list.');

// The integer obtained after dividing twice the triangle area by the three
// edge gcds is independent of the elliptic-curve checks above.
const vertices = [[3515718n, 13891669n], [8518752n, 12818077n], [10230894n, 11824693n]];
for (const [a, b] of vertices) {
  assert.equal(gcd(a, b), 1n);
  assert.equal(a ** 3n + b ** 3n, 2724248230569896697541n);
}
function edge(i, j) {
  const dx = vertices[j][0] - vertices[i][0];
  const dy = vertices[j][1] - vertices[i][1];
  return { dx, dy, g: gcd(dx, dy) };
}
const e12 = edge(0, 1), e13 = edge(0, 2), e23 = edge(1, 2);
const area2 = e12.dy * e13.dx - e12.dx * e13.dy;
assert.equal(area2, 16551412n * e12.g * e13.g * e23.g);
console.log('Verified the integer 16,551,412 for three primitive representations of one input.');
