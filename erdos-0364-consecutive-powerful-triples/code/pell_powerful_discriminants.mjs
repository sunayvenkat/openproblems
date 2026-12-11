// node pell_powerful_discriminants.mjs [prime witness cutoff] [discriminant limit]
import assert from "node:assert/strict";
const limit = Number(process.argv[2] ?? 2000000);
const dLimit = Number(process.argv[3] ?? 1000000);
assert(Number.isInteger(limit) && limit >= 3 && limit <= 40000000);
assert(Number.isInteger(dLimit) && dLimit >= 10000 && dLimit <= 2000000);
const composite = new Uint8Array(limit + 1), primes = [];
for (let p = 2; p <= limit; ++p) {
  if (composite[p]) continue;
  primes.push(p);
  for (let q = p * p; q <= limit; q += p) composite[q] = 1;
}
const nonsquarefree = new Uint8Array(dLimit);
for (let j = 2; j * j < dLimit; ++j) {
  for (let k = j * j; k < dLimit; k += j * j) nonsquarefree[k] = 1;
}

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

function fundamental(D, lowerBoundDigits = Infinity) {
  const root = Math.floor(Math.sqrt(D)), d = BigInt(D);
  let h = 0, k = 1, a = root;
  let [x0, x1, y0, y1] = [0n, 1n, 1n, 0n];
  for (let index = 1;; ++index) {
    const x = BigInt(a) * x1 + x0, y = BigInt(a) * y1 + y0;
    [x0, x1, y0, y1] = [x1, x, y1, y];
    h = k * a - h;
    k = (D - h * h) / k;
    if (k === 1 && x * x - d * y * y === 1n) return [x, y];
    if (index % 10000 === 0 && lowerBoundDigits !== Infinity &&
        String(x).length > lowerBoundDigits) return [x, null, index];
    a = Math.floor((root + h) / k);
  }
}

function powMod(a, b, n) {
  let v = 1n;
  while (b) {
    if (b & 1n) v = v * a % n;
    a = a * a % n;
    b >>= 1n;
  }
  return v;
}

function certifyPrime(p, base, factors) {
  assert.equal(factors.reduce((a, b) => a * BigInt(b), 1n), p - 1n);
  assert.equal(powMod(base, p - 1n, p), 1n);
  for (const f of new Set(factors)) {
    assert(f >= 2);
    for (let j = 2; j * j <= f; ++j) assert(f % j);
    assert.equal(gcd(powMod(base, (p - 1n) / BigInt(f), p) + p - 1n, p), 1n);
  }
  return p;
}

const largeWitnesses = new Map([
  [2935, certifyPrime(22615452292530804633781n, 2n,
    [2, 2, 3, 5, 7, 229, 383, 1277, 1637, 7433, 39511])],
  [19815, certifyPrime(12207031n, 6n, [2, 3, 5, 11, 71, 521])]
]);

function traceModPrime(m, u, p) {
  let a = 1, b = u;
  for (let j = Math.floor(Math.log2(m)); j >= 0; --j) {
    const middle = (2 * a * b + p - u) % p;
    if ((m >>> j) & 1) [a, b] = [middle, (2 * b * b + p - 1) % p];
    else [a, b] = [(2 * a * a + p - 1) % p, middle];
  }
  return a;
}

function traceModSquare(m, u, p) {
  const modulus = p * p;
  u %= modulus;
  let a = 1n, b = u;
  for (let j = Math.floor(Math.log2(m)); j >= 0; --j) {
    const middle = (2n * a * b + modulus - u) % modulus;
    if ((m >>> j) & 1) [a, b] = [middle, (2n * b * b + modulus - 1n) % modulus];
    else [a, b] = [(2n * a * a + modulus - 1n) % modulus, middle];
  }
  return a;
}

function verifyWitness(m, x, y, d, modulus) {
  let a = 1n, b = 0n;
  x %= modulus;
  y %= modulus;
  while (m) {
    if (m % 2) {
      [a, b] = [(a * x + d * b * y) % modulus, (a * y + b * x) % modulus];
    }
    [x, y] = [(x * x + d * y * y) % modulus, 2n * x * y % modulus];
    m = Math.floor(m / 2);
  }
  return a;
}

const tally = {squarefree: 0, evenUnit: 0, coprime: 0, bySize: 0, bySieve: 0,
  largeCertificates: 0, witnesses: 0, largestSievingPrime: 0};
const residual = [];
for (let D = 7; D < dLimit; D += 8) {
  if (nonsquarefree[D]) continue;
  ++tally.squarefree;
  const [u, v] = fundamental(D);
  if (u % 2n) continue;
  ++tally.evenUnit;
  const d = BigInt(D);
  const common = gcd(d, v);
  if (common === 1n) ++tally.coprime;
  assert.equal(u % 4n, 0n);
  const l = String(u ** 10n).length - 1;
  let m = Number(d / common);
  if (l * m >= 200000) {
    ++tally.bySize;
    continue;
  }
  if (largeWitnesses.has(D)) {
    const p = largeWitnesses.get(D);
    assert.equal(u % p, 0n);
    assert.notEqual(u % (p * p), 0n);
    assert(BigInt(l) * p >= 200000n);
    ++tally.largeCertificates;
    continue;
  }
  for (;;) {
    let forced = 0;
    for (const p of primes) {
      if (p === 2 || m % p === 0) continue;
      const prime = BigInt(p);
      if (traceModPrime(m, Number(u % prime), p) !== 0) continue;
      const residue = traceModSquare(m, u, prime);
      assert.equal(residue % prime, 0n);
      if (residue) {
        assert.equal(verifyWitness(m, u, v, d, prime * prime), residue);
        forced = p;
        ++tally.witnesses;
        tally.largestSievingPrime = Math.max(tally.largestSievingPrime, forced);
        break;
      }
    }
    if (!forced) {
      residual.push({D, u: String(u), index: m, maxIndex: Math.floor(199999 / l)});
      break;
    }
    m *= forced;
    if (l * m >= 200000) {
      ++tally.bySieve;
      break;
    }
  }
}
console.log("prime cutoff", limit, "D <", dLimit, "counts", tally, "residual branches", residual.length);
console.log(JSON.stringify(residual));
const [u, v] = fundamental(4099215);
assert.equal(u * u - 4099215n * v * v, 1n);
assert.equal(u % (701n ** 2n), 169642n);
assert.equal(169642 % 701, 0);
for (let j = 2; j * j <= 701; ++j) assert(701 % j);
assert(String(u).length >= 30);
const [convergent, exactY, step] = fundamental(39028039587479, 20000);
assert(exactY === null && String(convergent).length > 20000);
console.log("exceptional D=4099215, fundamental real-part digits", String(u).length,
  "D=39028039587479, convergent digits", String(convergent).length, "step", step);
