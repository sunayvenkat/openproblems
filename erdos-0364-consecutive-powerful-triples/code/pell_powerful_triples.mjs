// node pell_powerful_triples.mjs [largest prime to test, default 1000000]
import assert from "node:assert/strict";

const limit = Number(process.argv[2] ?? 1000000);
assert(Number.isInteger(limit) && limit >= 29 && limit <= 2000000);
const composite = new Uint8Array(limit + 1);
const primes = [];
for (let p = 2; p <= limit; ++p) {
  if (composite[p]) continue;
  primes.push(p);
  for (let q = p * p; q <= limit; q += p) composite[q] = 1;
}

// Trace recurrence for T_n(8). For n even/odd near 2k, the required entries
// are 2 T_k^2-1, 2 T_k T_(k+1)-8, and 2 T_(k+1)^2-1.
function traceModPrime(exponent, p) {
  let a = 1, b = 8 % p;
  for (let j = Math.floor(Math.log2(exponent)); j >= 0; --j) {
    const middle = (2 * a * b + 3 * p - 8) % p;
    if ((exponent >>> j) & 1) {
      [a, b] = [middle, (2 * b * b + p - 1) % p];
    } else {
      [a, b] = [(2 * a * a + p - 1) % p, middle];
    }
  }
  return a;
}

function traceModPrimeSquare(exponent, modulus) {
  let a = 1n, b = 8n;
  for (const bit of exponent.toString(2)) {
    const middle = (2n * a * b + modulus - 8n) % modulus;
    if (bit === "1") {
      [a, b] = [middle, (2n * b * b + modulus - 1n) % modulus];
    } else {
      [a, b] = [(2n * a * a + modulus - 1n) % modulus, middle];
    }
  }
  return a;
}

// Independent verification by multiplication of a+b*sqrt(7), with the
// original index and without either of the finite-ring period reductions.
function directTrace(index, modulus) {
  let a = 1n, b = 0n;
  let u = 8n, v = 3n;
  while (index > 0n) {
    if (index & 1n) {
      [a, b] = [(a * u + 7n * b * v) % modulus, (a * v + b * u) % modulus];
    }
    [u, v] = [(u * u + 7n * v * v) % modulus, 2n * u * v % modulus];
    index >>= 1n;
  }
  return a;
}

function saturate(cutoff) {
  const eligible = primes.filter(p => p <= cutoff && p > 2 && [1, 2, 4].includes(p % 7));
  const factors = new Set([7]);
  let index = 7n;
  const stages = [];
  for (;;) {
    const forced = [];
    for (const p of eligible) {
      if (factors.has(p)) continue;
      const prime = BigInt(p);
      // In the eligible classes (7/p)=(-1/p); the norm-one unit has order
      // dividing period mod p and p*period mod p^2.
      const period = BigInt(p % 4 === 1 ? p - 1 : p + 1);
      if (traceModPrime(Number(index % period), p) !== 0) continue;
      const residue = traceModPrimeSquare(index % (prime * period), prime * prime);
      assert.equal(residue % prime, 0n);
      if (residue !== 0n) forced.push(p);
    }
    if (!forced.length) break;
    stages.push(forced);
    for (const p of forced) {
      assert(!factors.has(p));
      factors.add(p);
      index *= BigInt(p);
    }
  }
  const decimal = String(index);
  for (const p of primes) {
    if (p > Math.min(cutoff, 10000)) break;
    const prime = BigInt(p);
    const residue = directTrace(index, prime * prime);
    assert(residue % prime !== 0n || residue === 0n);
  }
  console.log("cutoff", cutoff, "factor count including 7", factors.size,
    "forced per round", stages.map(s => s.length).join(","),
    "digits of least index", decimal.length, "index", decimal.length <= 150 ? decimal :
      decimal.slice(0, 22) + "..." + decimal.slice(-22));
  if (cutoff <= 3000 || cutoff === limit) console.log("successive forced sets", JSON.stringify(stages));
  return index;
}

assert.equal(traceModPrimeSquare(7n, 10n ** 12n), 130576328n);
assert.equal(8n * 29n * 197n * 2857n, 130576328n);
const cutoffs = [...new Set([200, 3000, 10000, 100000, limit])].filter(x => x <= limit);
let previous = 1n;
for (const cutoff of cutoffs) {
  const index = saturate(cutoff);
  assert.equal(index % previous, 0n);
  previous = index;
}
