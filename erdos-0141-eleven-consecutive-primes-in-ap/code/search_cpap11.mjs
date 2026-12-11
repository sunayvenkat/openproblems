// node search_cpap11.mjs [number of translations, default 2^24]
// Search the 11 required primes; a Miller–Rabin failure proves compositeness.
import assert from "node:assert/strict";

const translations = Number(process.argv[2] ?? 2 ** 24);
assert(Number.isInteger(translations) && translations >= 1 && translations <= 2 ** 29);
const step = 2310;
const span = 10 * step;
const targets = Array.from({length: 11}, (_, i) => step * i);
const preliminaryLimit = 193;
const sieveLimit = 10000;

function primesThrough(limit) {
  const composite = new Uint8Array(limit + 1);
  const primes = [];
  for (let p = 2; p <= limit; ++p) {
    if (composite[p]) continue;
    primes.push(p);
    for (let multiple = p * p; multiple <= limit; multiple += p) composite[multiple] = 1;
  }
  return primes;
}

function inverse(value, p) {
  let [r, s, u, v] = [p, value, 0, 1];
  while (s) {
    const quotient = Math.floor(r / s);
    [r, s, u, v] = [s, r - quotient * s, v, u - quotient * v];
  }
  assert.equal(r, 1);
  return (u % p + p) % p;
}

function appendCRT(residue, modulus, p, target) {
  const prime = BigInt(p);
  const correction = (target - Number(residue % prime) + p) % p;
  const multiplier = (correction * inverse(Number(modulus % prime), p)) % p;
  return [residue + modulus * BigInt(multiplier), modulus * prime];
}

function powmod(base, exp, modulus) {
  let value = 1n;
  while (exp > 0n) {
    if (exp & 1n) value = value * base % modulus;
    base = base * base % modulus;
    exp >>= 1n;
  }
  return value;
}

function passesStrongBaseTwo(candidate) {
  assert(candidate > 2n && (candidate & 1n) === 1n);
  let odd = candidate - 1n;
  let twos = 0;
  while ((odd & 1n) === 0n) {
    odd >>= 1n;
    ++twos;
  }
  let value = powmod(2n, odd, candidate);
  if (value === 1n || value === candidate - 1n) return true;
  for (let i = 1; i < twos; ++i) {
    value = value * value % candidate;
    if (value === candidate - 1n) return true;
  }
  return false;
}

const primes = primesThrough(130000);
const factor = new Uint32Array(span + 1);
let base = 0n;
let stride = 1n;
for (const p of primes) {
  if (p > preliminaryLimit) break;
  const scores = new Uint32Array(p);
  const forbidden = new Set(targets.map(offset => offset % p));
  for (let k = 1; k < span; ++k) {
    if (k % step && !factor[k]) ++scores[k % p];
  }
  let best = -1;
  for (let r = 0; r < p; ++r) {
    if (!forbidden.has(r) && (best < 0 || scores[r] > scores[best])) best = r;
  }
  assert(best >= 0);
  for (let k = best; k <= span; k += p) {
    if (!factor[k]) factor[k] = p;
  }
  [base, stride] = appendCRT(base, stride, p, (p - best) % p);
}

const uncovered = [];
for (let k = 0; k <= span; ++k) {
  if (k % step === 0) assert.equal(factor[k], 0);
  else if (factor[k]) assert.equal((base + BigInt(k)) % BigInt(factor[k]), 0n);
  else uncovered.push(k);
}
assert(base > BigInt(sieveLimit));
console.log("greedy base", String(base), "stride", String(stride));
console.log("intermediate offsets", span - 10, "uncovered through 193", uncovered.length);

// A second, fully covered progression. Its destinations have no local obstruction.
let fullBase = base;
let fullStride = stride;
const tailPrimes = primes.filter(p => p > span);
assert(tailPrimes.length >= uncovered.length);
for (let i = 0; i < uncovered.length; ++i) {
  const p = tailPrimes[i], k = uncovered[i];
  factor[k] = p;
  [fullBase, fullStride] = appendCRT(fullBase, fullStride, p, p - k);
}
for (let k = 0; k <= span; ++k) {
  if (k % step) {
    const p = BigInt(factor[k]);
    assert.equal(fullStride % p, 0n);
    assert.equal((fullBase + BigInt(k)) % p, 0n);
  } else {
    let a = fullBase + BigInt(k), b = fullStride;
    while (b) [a, b] = [b, a % b];
    assert.equal(a, 1n);
  }
}
console.log("complete covering stride digits", String(fullStride).length,
  "largest forced factor", Math.max(...factor));

// Exclude a translate if any target has a prime factor at most sieveLimit.
const removed = new Uint8Array(translations);
for (const p of primes) {
  if (p <= preliminaryLimit) continue;
  if (p > sieveLimit) break;
  const prime = BigInt(p);
  const inv = inverse(Number(stride % prime), p);
  const start = Number(base % prime);
  for (const offset of targets) {
    const t0 = ((p - (start + offset) % p) % p) * inv % p;
    for (let t = t0; t < translations; t += p) removed[t] = 1;
  }
}
let survivors = 0, bestPrefix = 0;
const unresolved = [];
for (let t = 0; t < translations; ++t) {
  if (removed[t]) continue;
  ++survivors;
  const start = base + BigInt(t) * stride;
  let prefix = 0;
  while (prefix < targets.length && passesStrongBaseTwo(start + BigInt(targets[prefix]))) ++prefix;
  bestPrefix = Math.max(bestPrefix, prefix);
  if (prefix === targets.length) unresolved.push(String(start));
}
console.log("translations", translations, "sieve survivors", survivors,
  "largest base-2 passing prefix among them", bestPrefix,
  "unresolved 11-tuples", unresolved.length);
for (const start of unresolved) console.log("unresolved start", start);
