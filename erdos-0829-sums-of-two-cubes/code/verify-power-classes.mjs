import assert from 'node:assert/strict';

const gcd = (a, b) => {
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
};

function checkPairs(pairs, expectedSums) {
  const values = pairs.map(([x, y], i) => {
    assert.ok(x > 0n && y > 0n);
    assert.equal(x + y, expectedSums[i]);
    return x ** 3n + y ** 3n;
  });
  assert.equal(values[0], values[1]);
  assert.ok(expectedSums[0] > expectedSums[1]);
  assert.ok(expectedSums[0] ** 3n <= 4n * values[0]);
  assert.ok(values[0] < expectedSums[1] ** 3n);
  return values[0];
}

function squareRatioPairs(u, v, scale) {
  const U = u ** 3n;
  const V = v ** 3n;
  assert.ok(V < U && U < 2n * V);
  const pairs = [
    [scale * v * (U + V), scale * v * (2n * U - V)],
    [scale * u * (U + V), scale * u * (2n * V - U)],
  ];
  const sums = [3n * scale * u ** 3n * v, 3n * scale * u * v ** 3n];
  const n = checkPairs(pairs, sums);
  assert.equal(n, scale ** 3n * 9n * U * V * (U ** 2n - U * V + V ** 2n));
  return { pairs, sums };
}

function checkOriginalFamilies(m) {
  if (m % 2n === 0n) {
    const b = 3n * m;
    const a = b + 1n;
    const { sums } = squareRatioPairs(a ** (m / 2n), b ** (m / 2n), 1n);
    assert.equal(sums[0] * b ** m, sums[1] * a ** m);
  }
  const b = 6n * m;
  const a = b + 1n;
  const { sums } = squareRatioPairs(a ** m, b ** m, 3n ** (m - 1n));
  assert.deepEqual(sums, [(3n * a ** 3n * b) ** m, (3n * a * b ** 3n) ** m]);
}

function checkPellFamily(m) {
  let x = 2n;
  let y = 1n;
  while (3n * y * y < 8n * m) [x, y] = [2n * x + 3n * y, x + 2n * y];
  const a = x * x;
  const b = 3n * y * y;
  assert.equal(a, b + 1n);
  assert.ok(8n * m <= b && b < 128n * m);
  if (m % 2n === 0n) {
    const { sums } = squareRatioPairs(x ** m, 3n ** (m / 2n) * y ** m, 3n ** (m / 2n - 1n));
    assert.deepEqual(sums, [(3n * x * y * a) ** m, (3n * x * y * b) ** m]);
    return;
  }
  const L = 7n * x ** (3n * m);
  const B = 3n ** ((3n * m - 1n) / 2n) * y ** (3n * m);
  assert.ok(4n * L > 49n * B && L < 15n * B);
  const s = (6n * x * y * a) ** m;
  const t = (6n * x * y * b) ** m;
  const ds = 6n ** m * y ** m * (4n * x ** (3n * m) - 7n * B);
  const dt = 2n ** m * 3n ** ((m - 1n) / 2n) * x ** m * (L - 12n * B);
  assert.equal(3n * L * ds, s * (12n * L - 147n * B));
  assert.equal(3n * B * dt, t * (L - 12n * B));
  assert.ok(0n < ds && ds < s && 0n < dt && dt < t);
  assert.equal((s - ds) % 2n, 0n);
  assert.equal((t - dt) % 2n, 0n);
  checkPairs([[(s + ds) / 2n, (s - ds) / 2n], [(t + dt) / 2n, (t - dt) / 2n]], [s, t]);
  assert.equal(s * b ** m, t * a ** m);
}

function checkCyclotomicFamily(m) {
  assert.equal(m % 8n, 0n);
  let b = 1n;
  let a = 1n;
  while (b * b < 4n * m) [b, a] = [3n * b + 4n * a, 2n * b + 3n * a];
  assert.equal(2n * a * a - b * b, 1n);
  const u = 2n ** (m / 4n) * a ** (m / 2n);
  const v = b ** (m / 2n);
  const { sums } = squareRatioPairs(u, v, 1n);
  assert.equal(sums[0] * b ** m, sums[1] * 2n ** (m / 2n) * a ** m);
}

function checkIndividualCyclotomicPowers() {
  const a = 169n;
  const b = 239n;
  const d = 239n;
  const m = 7648n;
  assert.equal(2n * a * a - b * b, 1n);
  assert.equal(a * b, 13n ** 2n * d);
  assert.equal(m % (8n * d), 0n);
  assert.ok(b * b <= 8n * m && 4n * m <= b * b);
  const u = 2n ** (m / 4n) * a ** (m / 2n);
  const v = b ** (m / 2n);
  const scale = 3n ** (m - 1n) * 2n ** (m / 4n);
  const { sums } = squareRatioPairs(u, v, scale);
  assert.equal(sums[0], (6n * a) ** m * (a * b) ** (m / 2n));
  assert.equal(sums[1], (3n * b) ** m * (2n * a * b) ** (m / 2n));
}

function valuation(n, p) {
  let e = 0;
  while (n % p === 0n) {
    n /= p;
    e++;
  }
  return e;
}

function integerSqrt(value) {
  if (value <= 1n) return value;
  let current = 1n << BigInt(Math.ceil(value.toString(2).length / 2));
  let next = (current + value / current) / 2n;
  while (next < current) {
    current = next;
    next = (current + value / current) / 2n;
  }
  return current;
}

function smoothExponents(value, primes) {
  const exponents = [];
  for (const prime of primes) {
    const exponent = valuation(value, prime);
    exponents.push(exponent);
    value /= prime ** BigInt(exponent);
  }
  return value === 1n ? exponents : null;
}

function checkAmbientRankExample() {
  const primes = [7n, 13n, 19n, 31n, 37n, 43n];
  const d = primes.reduce((product, prime) => product * prime, 1n);
  const n = 1729n * d ** 3n;
  assert.equal(n, 1072199483147645216664832441n);
  let divisors = [1n];
  for (const prime of primes) {
    const exponent = valuation(n, prime);
    const powers = Array.from({ length: exponent + 1 }, (_, i) => prime ** BigInt(i));
    divisors = divisors.flatMap(divisor => powers.map(power => divisor * power));
  }
  assert.equal(divisors.length, 8000);
  const sums = [];
  for (const sum of divisors) {
    if (sum ** 3n <= n || sum ** 3n > 4n * n) continue;
    const squareTimesThree = 4n * n / sum - sum * sum;
    const difference = integerSqrt(squareTimesThree / 3n);
    if (3n * difference ** 2n !== squareTimesThree || (sum - difference) % 2n !== 0n) continue;
    sums.push(sum);
  }
  sums.sort((a, b) => a < b ? -1 : 1);
  assert.deepEqual(sums, [13n * d, 19n * d]);

  // For a nearby cube sum use gamma = 4*(a^2-ab+b^2)/(a+b)^2.
  // Its valuations modulo five identify its rational fifth-power class.
  const support = [2n, ...primes];
  const classes = new Set();
  for (let sum = 3n; sum < 1000n; sum++) {
    const denominator = smoothExponents(sum, support);
    if (!denominator) continue;
    for (let a = sum / 2n + 1n; a < sum && a <= 500n; a++) {
      const b = sum - a;
      const numerator = smoothExponents(4n * (a * a - a * b + b * b), support);
      if (!numerator) continue;
      const key = numerator.map((e, i) => ((e - 2 * denominator[i]) % 5 + 5) % 5);
      classes.add(key.join(','));
    }
  }
  assert.equal(classes.size, 80);
  console.log('Verified 2 actual representations among 8000 divisors and 80 distinct fifth-power classes in the ambient rank example.');
}

function checkLocalRestrictions(bound) {
  const firstSums = new Map();
  const primes = [];
  for (let p = 2; p <= 2 * bound; p++) {
    if (primes.every(q => p % q !== 0)) primes.push(p);
  }
  let count = 0;
  for (let x = 1; x <= bound; x++) {
    for (let y = x; y <= bound; y++) {
      const n = x ** 3 + y ** 3;
      const s = BigInt(x + y);
      const previous = firstSums.get(n) ?? [];
      for (const t of previous) {
        const k = gcd(s, t);
        for (const prime of primes) {
          const p = BigInt(prime);
          const e = Math.abs(valuation(s, p) - valuation(t, p));
          if (e === 0) continue;
          if (prime % 3 === 2) {
            assert.equal(e % 2, 0);
            assert.ok(valuation(k, p) >= e / 2);
          }
          if (prime === 3) assert.ok(valuation(k, p) >= Math.floor(e / 2) + 1);
        }
        count++;
      }
      previous.push(s);
      firstSums.set(n, previous);
    }
  }
  return count;
}

const exponents = [...Array.from({ length: 95 }, (_, i) => BigInt(i + 2)),
  127n, 128n, 129n, 255n, 256n, 257n, 1023n, 1024n];
for (const m of exponents) {
  checkOriginalFamilies(m);
  checkPellFamily(m);
  if (m % 8n === 0n) checkCyclotomicFamily(m);
}
checkIndividualCyclotomicPowers();
checkAmbientRankExample();
const comparisons = checkLocalRestrictions(250);
console.log('Verified the rational constructions at ' + exponents.length + ' exponents, largest 1024.');
console.log('Verified cyclotomic collisions at ' + exponents.filter(m => m % 8n === 0n).length
  + ' multiples of 8 and the two individual cyclotomic powers at exponent 7648.');
console.log('Verified local restrictions on ' + comparisons + ' equal-sum comparisons with cube bases at most 250.');
