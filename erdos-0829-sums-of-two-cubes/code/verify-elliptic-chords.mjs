// Run with node verify-elliptic-chords.mjs. No external packages are needed.
import assert from 'node:assert/strict';

function abs(x) { return x < 0n ? -x : x; }
function gcd(x, y) {
  while (y !== 0n) [x, y] = [y, x % y];
  return abs(x);
}
function lcm(x, y) { return x / gcd(x, y) * y; }

// Use the original plane cubic, independently of the Weierstrass slope proof.
// The cubic on the secant sP+tQ has roots s=0, t=0 and sA+tB=0.
function fermatSum([a, b, w], [c, e, v], d) {
  const A = a * a * c + b * b * e - d * w * w * v;
  const B = a * c * c + b * e * e - d * w * v * v;
  const u = B * a - A * c, z = B * b - A * e, t = B * w - A * v;
  assert.notEqual(t, 0n, 'equal or inverse endpoints');
  assert.equal(u ** 3n + z ** 3n, d * t ** 3n);
  const common = (t < 0n ? -1n : 1n) * gcd(gcd(u, z), t);
  // Swapping the coordinates negates the third intersection.
  return [z / common, u / common, t / common];
}

function checkPair(P, Q, d) {
  const [a, b, w] = P, [c, e, v] = Q;
  assert.equal(a ** 3n + b ** 3n, d * w ** 3n);
  assert.equal(c ** 3n + e ** 3n, d * v ** 3n);
  const plus = fermatSum(P, Q, d)[2];
  const minus = fermatSum(P, [e, c, v], d)[2];
  const det = abs(a * b * v * v - c * e * w * w);
  const exceptional = w * v % 3n !== 0n && [2n, 7n].includes(d % 9n);
  assert.equal((exceptional ? 3n : 1n) * plus * minus, det);
  return { plus, minus, det, exceptional };
}

function cubeMultiplier(n) {
  let multiplier = 1;
  for (let k = 2; k ** 3 <= n; k++) {
    if (n % (k ** 3) === 0) multiplier = k;
  }
  return multiplier;
}

const curves = new Map();
for (let a = 1; a <= 260; a++) {
  for (let b = a; b <= 260; b++) {
    if (gcd(BigInt(a), BigInt(b)) !== 1n) continue;
    const n = a ** 3 + b ** 3, w = cubeMultiplier(n), d = BigInt(n / w ** 3);
    if (!curves.has(d)) curves.set(d, []);
    curves.get(d).push([BigInt(a), BigInt(b), BigInt(w)]);
  }
}
// A translate on F_19 supplies additional positive points with large, mixed denominators.
const on19 = curves.get(19n), step = [1n, 8n, 3n];
let current = [3n, 5n, 2n];
for (let j = 1; j <= 18; j++) {
  current = fermatSum(current, step, 19n);
  const [a, b, w] = current;
  if (a <= 0n || b <= 0n) continue;
  const point = a <= b ? current : [b, a, w];
  if (!on19.some(([x,y,v]) => x === point[0] && y === point[1] && v === w)) on19.push(point);
}
let checked = 0, mixed = 0, corrected = 0, shared = 0, opposite = 0, quadruples = 0;
let correctedExample;
for (const [d, points] of curves) {
  for (let i = 0; i < points.length; i++) {
    for (let j = 0; j < i; j++) {
      const P = points[i], Q = points[j], { exceptional } = checkPair(P, Q, d);
      checkPair([P[1], P[0], P[2]], Q, d);
      checked++;
      if (P[2] !== Q[2]) mixed++;
      if (gcd(P[2], Q[2]) > 1n) shared++;
      if (exceptional) {
        corrected++;
        if (!correctedExample) correctedExample = [d, P, Q];
      }
      if ([2n, 7n].includes(d % 9n) && P[2] * Q[2] % 3n === 0n) opposite++;
    }
  }
  // Check the positive Plücker identity with unsigned chord products.
  const ordered = [...points].sort(([a,b,w],[c,e,v]) => a*b*v*v < c*e*w*w ? -1 : 1);
  for (let i = 0; i + 3 < ordered.length; i++) {
    const four = ordered.slice(i, i + 4);
    function product(j, k) {
      const { plus, minus, exceptional } = checkPair(four[j], four[k], d);
      return (exceptional ? 3n : 1n) * plus * minus;
    }
    assert.equal(product(0, 2) * product(1, 3),
      product(0, 1) * product(2, 3) + product(0, 3) * product(1, 2));
    quadruples++;
  }
}
assert.ok(mixed && corrected && shared && opposite && quadruples,
  JSON.stringify({ checked, mixed, corrected, shared, opposite, quadruples }));
console.log(`Checked ${checked} unordered pairs of distinct rational points in both orientations, including ${mixed} with unequal denominators, ${shared} with a shared denominator prime, ${corrected} corrections at 3 and ${opposite} cases on the same residue classes with a denominator divisible by 3.`);
console.log(`Checked ${quadruples} four-point product identities.`);
const [exampleCore, exampleP, exampleQ] = correctedExample;
const example = checkPair(exampleP, exampleQ, exampleCore);
console.log(`Correction example on d=${exampleCore}: [${exampleP}], [${exampleQ}]; W(+)=${example.plus}, W(−)=${example.minus}, determinant=${example.det}.`);

const test = checkPair([193n, 558n, 1n], [400n, 489n, 1n], 180930169n);
assert.deepEqual([test.plus, test.minus, test.det], [26n, 3381n, 87906n]);
const mixedTest = checkPair([1n, 8n, 3n], [3n, 5n, 2n], 19n);
assert.equal(19n * lcm(3n, 2n) ** 3n, 4104n);
assert.equal(mixedTest.det, 103n);
console.log(`At n=4104 the mixed point denominators are 3 and 2, and the chord denominators are ${mixedTest.plus} and ${mixedTest.minus}.`);

// F_9 has generator G=(1,2). The tangent at G gives 2G=(20/7,-17/7).
// Check the full-fiber construction through index J, plus six excluded indices.
const J = 36, multiples = [null, [1n, 2n, 1n], [20n, -17n, 7n]];
for (let j = 3; j <= J + 6; j++) multiples.push(fermatSum(multiples[j-1], multiples[1], 9n));
let denominatorLCM = 1n, multiplierAtJ;
const positive = [];
for (let j = 1; j < multiples.length; j++) {
  const [a,b,w] = multiples[j];
  assert.equal(a ** 3n + b ** 3n, 9n * w ** 3n);
  if (j <= J && a > 0n && b > 0n) positive.push(j);
  let fresh = w, common;
  while ((common = gcd(fresh, denominatorLCM)) > 1n) fresh /= common;
  if (j > 1) assert.ok(fresh > 1n);
  denominatorLCM = lcm(denominatorLCM, w);
  if (j === J) multiplierAtJ = denominatorLCM;
  if (j > J) assert.notEqual(multiplierAtJ % w, 0n);
}
for (const i of positive) {
  const witnesses = new Set();
  for (const j of positive) {
    if (i === j) continue;
    const { minus } = checkPair(multiples[i], multiples[j], 9n);
    assert.equal(minus, multiples[Math.abs(i-j)][2]);
    assert.equal(multiplierAtJ % minus, 0n);
    if (minus > 1n) witnesses.add(minus);
  }
  assert.ok(witnesses.size >= Math.ceil((positive.length - 1) / 2) - 1);
}
console.log(`On F_9, the first ${J} multiples give ${positive.length} positive unordered pairs at one ${(9n * multiplierAtJ ** 3n).toString().length}-digit integer. All oriented differences divide its multiplier.`);

let groups = 0;
for (const p of [7, 13, 19, 31, 37, 43, 61]) {
  for (let d = 1; d < p; d++) {
    // The three points at infinity of the split Fermat cubic all map to O.
    let count = 3;
    const image = new Set(['O']), abscissas = new Set(['O']);
    for (let a = 0; a < p; a++) {
      for (let b = 0; b < p; b++) {
        if ((a ** 3 + b ** 3 - d) % p !== 0) continue;
        const x = (p - a * b % p) % p, y = a ** 3 % p;
        assert.ok((y * y - d * y - x ** 3) % p === 0);
        count++;
        image.add(`${x},${y}`);
        abscissas.add(x);
      }
    }
    assert.equal(count, 3 * image.size);
    assert.ok(2 * abscissas.size <= image.size + 4);
    assert.ok(Math.abs(count - (p + 1)) <= 2 * Math.sqrt(p));
    groups++;
  }
}
console.log(`Checked the isogeny image and abscissa bounds on all ${groups} good twists at seven split primes.`);
