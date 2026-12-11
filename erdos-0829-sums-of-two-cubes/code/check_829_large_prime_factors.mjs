import assert from 'node:assert/strict';

const limit = 100_000_000;
const primeLimit = Math.floor(Math.sqrt(limit));
const composite = new Uint8Array(primeLimit + 1);
const primes = [];
for (let p = 2; p <= primeLimit; p++) {
  if (composite[p]) continue;
  primes.push(p);
  for (let multiple = p * p; multiple <= primeLimit; multiple += p) composite[multiple] = 1;
}

function fullPrimePowers(n) {
  const factors = [];
  for (const p of primes) {
    if (p * p > n) break;
    if (n % p) continue;
    let power = 1, exponent = 0;
    do {
      power *= p;
      exponent++;
      n /= p;
    } while (n % p === 0);
    factors.push({ p, power, exponent });
  }
  if (n > 1) factors.push({ p: n, power: n, exponent: 1 });
  return factors;
}

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

const fibers = new Map();
for (let b = 1; b ** 3 < limit; b++) {
  for (let a = 1; a <= b; a++) {
    const n = a ** 3 + b ** 3;
    if (n > limit) break;
    if (!fibers.has(n)) fibers.set(n, []);
    fibers.get(n).push({ a, b, gcd: gcd(a, b) });
  }
}

const counts = {
  represented: fibers.size, primitiveInputs: 0, repeatedPrimitiveInputs: 0,
  withPrimePowerAtLeastSqrt: 0, nonemptyPrimitiveAtSqrt: 0, endpointInputs: 0,
  orientedComparisons: 0, squareFreeRepresented: 0, squareFreePrimeAboveSqrt: 0,
  mixedGcdComparisons: 0, fractionalWeightComparisons: 0, mixedEndpointInputs: 0,
};
let strongestMixedEndpoint;
const critical = 1 - 1 / Math.sqrt(3);
for (const [n, pairs] of fibers) {
  const primitive = pairs.filter(pair => pair.gcd === 1);
  const factors = fullPrimePowers(n);
  if (pairs.length > 1) {
    const reduced = pairs.map(pair => {
      const a = pair.a / pair.gcd, b = pair.b / pair.gcd;
      const input = a ** 3 + b ** 3;
      assert.equal(input * pair.gcd ** 3, n);
      const levels = factors.map(({ p }) => {
        let x = input, level = 0;
        while (x % p === 0) { x /= p; level++; }
        return level;
      });
      const neutral = factors.reduce((product, {p}, j) =>
        (a + b) % p === 0 ? product * p ** levels[j] : product, 1);
      assert.equal(neutral, (a + b) * (input % 3 === 0 ? 3 : 1));
      return { a, b, levels, gcd: pair.gcd };
    });
    for (const [i, x] of reduced.entries()) {
      for (const y of reduced.slice(0, i)) {
        if (x.gcd !== y.gcd) counts.mixedGcdComparisons++;
        if (factors.some(({exponent}, j) => x.levels[j] > 0 && y.levels[j] > 0
               && Math.max(x.levels[j], y.levels[j]) < exponent)) {
          counts.fractionalWeightComparisons++;
        }
        for (const [a, b] of [[y.a, y.b], [y.b, y.a]]) {
          const det = Math.abs(x.a * b - x.b * a);
          assert(det > 0);
          let agreement = 1;
          for (const [j, {p, exponent}] of factors.entries()) {
            const common = Math.min(x.levels[j], y.levels[j]);
            assert(x.levels[j] * y.levels[j] <= common * exponent);
            if (common && det % p === 0) agreement *= p ** (common - Number(p === 3));
          }
          assert.equal(det % agreement, 0);
        }
      }
    }
  }
  counts.primitiveInputs += Number(primitive.length > 0);
  counts.repeatedPrimitiveInputs += Number(primitive.length > 1);
  const atSqrt = factors.some(({ power }) => power >= Math.ceil(n / power));
  if (atSqrt) {
    counts.withPrimePowerAtLeastSqrt++;
    counts.nonemptyPrimitiveAtSqrt += Number(primitive.length > 0);
    assert(primitive.length <= 1);
  }
  if (factors.every(({ p, power }) => p === power)) {
    counts.squareFreeRepresented++;
    counts.squareFreePrimeAboveSqrt += Number(atSqrt);
  }

  const splitCount = factors.filter(({ p }) => p % 3 === 1).length;
  let endpointTested = false;
  let mixedEndpointTested = false;
  for (const { p, power } of factors) {
    const pPrimitive = pairs.filter(pair => pair.gcd % p !== 0);
    if (power >= Math.ceil(n / power)) assert(pPrimitive.length <= 1);
    if (p % 3 !== 1 || power <= Math.cbrt(4 * n) || !pPrimitive.length) continue;

    // Strictly inside the threshold avoids roundoff in the irrational exponent.
    if (Math.log(power) - critical * Math.log(n) > 1e-10 && primitive.length) {
      endpointTested = true;
      assert(primitive.length <= 2 * splitCount - 1);
    }
    const weight = Math.log(power) / Math.log(n);
    if (weight > critical + 1e-10 && new Set(pPrimitive.map(pair => pair.gcd)).size > 1) {
      mixedEndpointTested = true;
      if (!strongestMixedEndpoint || weight > strongestMixedEndpoint.weight) {
        strongestMixedEndpoint = { n, p, power, weight, pairs: pPrimitive };
      }
    }
    const first = pPrimitive[0];
    const oriented = pPrimitive.map(({ a, b }) => {
      if ((a * first.b - b * first.a) % p !== 0) [a, b] = [b, a];
      assert((a * first.b - b * first.a) % power === 0);
      return { a, b, s: a + b };
    });
    for (let i = 0; i < oriented.length; i++) {
      const x = oriented[i];
      for (const y of oriented.slice(0, i)) {
        const det = Math.abs(x.a * y.b - x.b * y.a);
        assert(det > 0 && det % (power * gcd(x.s, y.s)) === 0);
        assert(BigInt(n) * BigInt(det) >= BigInt(power) ** 2n * BigInt(x.s * y.s));
        const gap = BigInt(n) - BigInt(power) ** 2n;
        assert(gap > 0n && 1024n * gap ** 6n >= (3n * BigInt(power)) ** 3n * BigInt(n) ** 4n);
        counts.orientedComparisons++;
      }
    }
  }
  counts.endpointInputs += Number(endpointTested);
  counts.mixedEndpointInputs += Number(mixedEndpointTested);
}

assert.deepEqual(fibers.get(8_872_487).map(({ a, b }) => [a, b]).sort((x, y) => x[0] - y[0]),
  [[14, 207], [140, 183]]);
assert(fibers.get(1729 * 17 ** 3).length >= 2);
assert(counts.mixedGcdComparisons && counts.fractionalWeightComparisons && counts.mixedEndpointInputs);
console.dir({ limit, ...counts, strongestMixedEndpoint }, { depth: null });
