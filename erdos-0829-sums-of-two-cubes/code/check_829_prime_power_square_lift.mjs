import assert from 'node:assert/strict';

// Each row specifies p = 1 + 12*a*T and a primality witness.
const T = 2n ** 512n;
const certificates = [
  [100884n, 11n],
  [104919n, 7n],
  [110238n, 5n],
  [115188n, 5n],
  [119349n, 11n],
  [124248n, 5n],
  [128925n, 11n],
  [133731n, 5n],
  [138924n, 7n],
  [143490n, 13n],
  [148680n, 11n],
  [152898n, 5n],
  [158256n, 5n],
  [163425n, 7n],
  [168126n, 5n],
  [172830n, 13n],
  [176934n, 7n],
  [181668n, 5n],
];

function powMod(base, exponent, modulus) {
  let result = 1n;
  for (; exponent > 0n; exponent >>= 1n) {
    if (exponent & 1n) result = result * base % modulus;
    base = base * base % modulus;
  }
  return result;
}

function squareRootFloor(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  while (true) {
    const y = (x + n / x) / 2n;
    if (y >= x) return x;
    x = y;
  }
}

function inWindow(n, s) {
  const cube = s ** 3n;
  return cube > n && cube <= 4n * n;
}

function discriminant(n, s) {
  return (4n * (n / s) - s * s) / 3n;
}

for (const [s, difference] of [[13n, 11n], [19n, 1n]]) {
  assert(inWindow(1729n, s));
  assert.equal(discriminant(1729n, s), difference ** 2n);
  assert.equal(squareRootFloor(difference ** 2n), difference);
}

const primes = certificates.map(([a, witness]) => {
  const p = 1n + 12n * a * T;
  // Every prime divisor of p is 1 modulo 2^v_2(p-1), hence larger than sqrt(p).
  assert.equal(powMod(witness, (p - 1n) / 2n, p), p - 1n);
  assert(T * T > p);
  assert.equal(p % 9n, 1n);
  return p;
});
assert.equal(new Set(primes).size, primes.length);
assert(primes.every(p => p >= primes[0] && p < 2n * primes[0]));
const h = BigInt(primes.length);
const k = h / 3n;
const A = certificates.reduce((largest, [a]) => a > largest ? a : largest, 0n);
assert.equal(h, 3n * k);
assert(T > (4n * k + 8n) * (256n * h * A) ** (2n * k));
const N = primes.reduce((a, b) => a * b, 1n);

// For p_i | s, Delta has character (3/p_i) times the product of
// (p_j/p_i) for p_j outside s. Here all p_i are 1 modulo 12.
const nonresidues = primes.map(p => primes.map(q => q !== p && powMod(q, (p - 1n) / 2n, p) === p - 1n));
const selected = Array(primes.length).fill(false);
let windowCount = 0;
let localCount = 0;
let squareCount = 0;
function visit(i, s) {
  if (i < primes.length) {
    selected[i] = false;
    visit(i + 1, s);
    selected[i] = true;
    visit(i + 1, s * primes[i]);
    return;
  }
  if (!inWindow(N, s)) return;
  windowCount++;
  const delta = discriminant(N, s);
  assert(delta % 8n === 1n && delta % 3n === 1n);
  const local = selected.every((included, j) => !included ||
    nonresidues[j].filter((symbol, index) => symbol && !selected[index]).length % 2 === 0);
  if (local) localCount++;
  const isSquare = squareRootFloor(delta) ** 2n === delta;
  if (isSquare) {
    assert(local);
    squareCount++;
  }
}
visit(0, 1n);
console.log({ digits: N.toString().length, windowCount, localCount, squareCount });
assert.deepEqual([windowCount, localCount, squareCount], [7289, 131, 0]);

// A nonempty reconstruction example. For M = 13*19 and Q <= 15 the
// enclosing box has coordinates below 16, and 15^2 < M.
const core = 13 * 19;
const directions = [];
for (let a = 1; a <= 15; a++) {
  for (let b = 1; b <= 15; b++) {
    const n = a ** 3 + b ** 3;
    if (n % core === 0 && n / core <= 15) directions.push([a, b]);
  }
}
assert.deepEqual(directions, [[1, 12], [9, 10], [10, 9], [12, 1]]);
for (const [a, b] of directions) {
  for (const [c, d] of directions) {
    if (a !== c || b !== d) assert.notEqual((a * d - b * c) % core, 0);
  }
}
