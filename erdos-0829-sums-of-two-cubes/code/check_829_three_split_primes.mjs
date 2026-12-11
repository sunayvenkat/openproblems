// Checks for "Three split primes and the cyclic square system".
// Usage: node check_829_three_split_primes.mjs [B]
// B bounds the largest split prime power in the prime-power search (default 200000).
// The note records the run with B = 2000000.
import assert from 'node:assert/strict';

const B = Number(process.argv[2] || 200000);
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a < 0n ? -a : a; };
const isqrt = n => { let x = BigInt(Math.floor(Math.sqrt(Number(n)))); while (x * x > n) x--; while ((x + 1n) * (x + 1n) <= n) x++; return x; };
const isSq = n => n >= 0n && isqrt(n) ** 2n === n;

function factor(n) {
  const f = new Map();
  for (let p = 2n; p * p <= n; p++) while (n % p === 0n) { f.set(p, (f.get(p) || 0) + 1); n /= p; }
  if (n > 1n) f.set(n, (f.get(n) || 0) + 1);
  return f;
}

// All unordered positive coprime pairs at n, by the divisor test s | n, (4n/s - s^2)/3 = t^2.
function primitivePairs(n) {
  let divs = [1n];
  for (const [p, e] of factor(n)) {
    const next = [];
    for (const d of divs) { let m = d; for (let k = 0; k <= e; k++) { next.push(m); m *= p; } }
    divs = next;
  }
  const out = [];
  for (const s of divs) {
    const r = 4n * n / s - s * s;
    if (r < 0n || r % 3n) continue;
    const t = isqrt(r / 3n);
    if (t * t !== r / 3n || t >= s || (s - t) % 2n) continue;
    const a = (s - t) / 2n, b = (s + t) / 2n;
    if (a > 0n && gcd(a, b) === 1n) { assert.equal(a ** 3n + b ** 3n, n); out.push([a, b]); }
  }
  return out;
}

const cyclic = u => [0, 1, 2].every(i => isSq(4n * u[(i + 1) % 3] * u[(i + 2) % 3] - 3n * u[i] * u[i]));

// 1. Composite solutions of the cyclic system with every u_i = 1 mod 3 give N = 9 u1 u2 u3 with three pairs.
for (const [u, split] of [[[13237n, 17581n, 17593n], 6], [[73261n, 93457n, 95119n], 7]]) {
  assert(cyclic(u));
  assert(u.every(v => v % 3n === 1n) && gcd(u[0], u[1]) === 1n && gcd(u[1], u[2]) === 1n && gcd(u[0], u[2]) === 1n);
  const n = 9n * u[0] * u[1] * u[2];
  const pairs = primitivePairs(n);
  assert.equal(pairs.length, 3);
  assert.deepEqual(pairs.map(([a, b]) => (a + b) / 3n).sort((x, y) => (x < y ? -1 : 1)), [...u].sort((x, y) => (x < y ? -1 : 1)));
  assert.equal([...factor(n).keys()].filter(p => p % 3n === 1n).length, split);
}

// 2. 1729 = 7*13*19 attains two pairs with exactly three split primes.
assert.equal(primitivePairs(1729n).length, 2);

// 3. Prime-power search. For pairwise coprime split prime powers u2,u3 the identity
//    4 u2 u3 = t^2 + 3 u1^2 means (t + u1 sqrt(-3))/2 = unit * alpha2 * alpha3^(+-1), N(alpha) = u.
//    So u1 is one of |2Y|, |X-Y|, |X+Y| where X + Y sqrt(-3) = alpha2 * alpha3^(+-1).
const sieve = new Uint8Array(B + 1);
const rep = new Map(), base = new Map();
for (let p = 2; p <= B; p++) {
  if (sieve[p]) continue;
  for (let j = p * p; j <= B; j += p) sieve[j] = 1;
  if (p % 3 !== 1) continue;
  let m = 0, k = 1;
  for (; 3 * k * k < p; k++) { const r = p - 3 * k * k, q = Math.round(Math.sqrt(r)); if (q * q === r) { m = q; break; } }
  assert(m > 0);
  let X = m, Y = k, v = p;
  while (v <= B) { rep.set(v, [X, Y]); base.set(v, p); [X, Y] = [X * m - 3 * Y * k, X * k + Y * m]; v *= p; }
}
const vals = [...rep.keys()].sort((a, b) => a - b);
let tested = 0, found = 0;
for (let i = 0; i < vals.length; i++) {
  const u2 = vals[i], [m2, n2] = rep.get(u2);
  for (let j = i + 1; j < vals.length && 3 * vals[j] < 4 * u2; j++) {
    const u3 = vals[j];
    if (base.get(u2) === base.get(u3)) continue;
    const [m3, n3] = rep.get(u3);
    for (const k3 of [n3, -n3]) {
      const X = BigInt(m2) * BigInt(m3) - 3n * BigInt(n2) * BigInt(k3), Y = BigInt(m2) * BigInt(k3) + BigInt(n2) * BigInt(m3);
      for (let u1 of [2n * Y, X - Y, X + Y]) {
        if (u1 < 0n) u1 = -u1;
        if (u1 === 0n || u1 > BigInt(B) || !rep.has(Number(u1))) continue;
        const p1 = base.get(Number(u1));
        if (p1 === base.get(u2) || p1 === base.get(u3)) continue;
        tested++;
        if (cyclic([u1, BigInt(u2), BigInt(u3)])) { found++; console.log('prime-power solution', u1, u2, u3); }
      }
    }
  }
}
console.log(`B=${B}: ${vals.length} split prime powers, ${tested} candidate triples, ${found} prime-power solutions.`);
console.log('Verified the two composite three-pair inputs and 1729.');
