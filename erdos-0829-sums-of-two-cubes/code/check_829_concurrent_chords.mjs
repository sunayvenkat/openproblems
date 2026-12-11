import assert from 'node:assert/strict';

// Bits in a row select the split prime powers dividing one endpoint's a+b.
function checkSupports(slots) {
  const full = (1 << slots) - 1;
  let candidates = 0;
  let survivors = 0;
  const byActive = Array(slots + 1).fill(0);

  function checkMatching(pairs) {
    let active = 0;
    for (let bit = 1; bit <= full; bit *= 2) {
      const counts = pairs.map(([x, y]) => Number(!!(x & bit)) + Number(!!(y & bit)));
      if (counts.includes(1) && counts.includes(2)) return;
      if (counts.includes(1)) active |= bit;
    }
    if (new Set(pairs.map(([x, y]) => (x ^ y) & active)).size !== 3) return;
    candidates++;
    byActive[active.toString(2).split('1').length - 1]++;

    const rows = pairs.flat();
    for (let i = 0; i < 6; i++) {
      for (let j = 0; j < i; j++) {
        for (let k = 0; k < j; k++) {
          const [a, b, c] = [rows[i], rows[j], rows[k]];
          if ((a | b | c) === full && ((a & b) || (a & c) || (b & c))) return;
        }
      }
    }
    survivors++;
  }

  function match(remaining, pairs) {
    if (!remaining.length) return checkMatching(pairs);
    for (let i = 1; i < remaining.length; i++) {
      const rest = remaining.filter((_, j) => j !== 0 && j !== i);
      match(rest, [...pairs, [remaining[0], remaining[i]]]);
    }
  }

  function choose(selected, start) {
    if (selected.length === 6) return match(selected, []);
    for (let n = start; n < full; n++) {
      const forbidden = selected.some(a =>
        (a & n) === a || (a & n) === n || (a | n) === full);
      if (!forbidden) choose([...selected, n], n + 1);
    }
  }

  choose([], 1);
  return { candidates, survivors, byActive };
}

const runs = Array.from({ length: 5 }, (_, i) => checkSupports(i + 1));
assert.deepEqual(runs.map(r => r.candidates), [0, 0, 0, 0, 125]);
assert.deepEqual(runs.map(r => r.survivors), [0, 0, 0, 0, 0]);
assert.deepEqual(runs[4].byActive, [0, 0, 0, 0, 45, 80]);
console.log('With 1 to 5 split primes:', runs.map(r => r.candidates).join(', '),
  'candidate matchings; none survives the triple-product test.');

// Independent integer examples check the full denominator formula, the local
// masks, and the coordinate-sum product formula, including tangent directions.
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}
function isSquare(n) {
  if (n < 0n) return false;
  if (n < 2n) return true;
  let x = n, next = (x + 1n) / 2n;
  while (next < x) { x = next; next = (x + n / x) / 2n; }
  return x * x === n;
}
const examples = [
  { pairs: [[1, 12], [9, 10]], primes: [7, 13, 19] },
  { pairs: [[8, 53], [29, 50]], primes: [31, 61, 79] },
  { pairs: [[1, 2]], primes: [] },
  { pairs: [[23, 163], [121, 137]], primes: [31, 43, 181] },
  { pairs: [[517, 2468], [709, 2456], [1733, 2152]], primes: [7, 31, 37, 199, 211] },
  { pairs: [[37, 360]], primes: [7, 397] },
  { pairs: [[10230894, 11824693], [8518752, 12818077], [3515718, 13891669],
    [13039368, 7975069]], primes: [7, 19, 61, 73, 109, 139, 409, 547, 661, 2053] },
];
let chords = 0, ramifiedDenominators = 0, repeatedCenters = 0, nontrivialModuli = 0;
for (const example of examples) {
  const unsigned = example.pairs.map(pair => pair.map(BigInt));
  const signed = [...unsigned, ...unsigned.map(([x, y]) => [y, x])];
  const N = signed[0][0] ** 3n + signed[0][1] ** 3n;
  const primes = example.primes.map(BigInt);
  const odd = new Set();
  let nonsplit = N;
  for (const p of primes) {
    assert.equal(nonsplit % p, 0n);
    let exponent = 0;
    do { nonsplit /= p; exponent++; } while (nonsplit % p === 0n);
    if (exponent % 2) odd.add(p);
  }
  while (nonsplit % 3n === 0n) nonsplit /= 3n;
  assert.ok([1n, 2n, 5n].includes(nonsplit));
  const centers = new Map();

  for (let i = 0; i < signed.length; i++) for (let j = 0; j <= i; j++) {
    const [a, b] = signed[i], [c, e] = signed[j];
    assert.equal(a ** 3n + b ** 3n, N);
    if (a === e && b === c) continue;
    const tangent = i === j;
    const dl = tangent ? 1n : gcd(c - a, b - e);
    let s = tangent ? b * b : (c - a) / dl;
    let t = tangent ? a * a : (b - e) / dl;
    if (s < 0n) { s = -s; t = -t; }
    assert.ok(s > 0n && t > 0n && gcd(s, t) === 1n);
    const F = s ** 3n - t ** 3n;
    const residual = -3n * (a * s * s + b * t * t) - F * ((c - a) / s);
    let u = a * F + s * residual, v = b * F - t * residual;
    let den = gcd(gcd(u, v), F);
    if (F < 0n) den = -den;
    u /= den; v /= den;
    const D = F / den;
    assert.equal(gcd(u, v), 1n);
    assert.equal(u ** 3n + v ** 3n, N * D ** 3n);
    assert.equal(a * c * u + b * e * v, N * D);
    const extra = D % 3n === 0n && N % 3n !== 0n ? 3n : 1n;
    assert.equal(F < 0n ? -F : F, D * extra * gcd(N, 3n * (a * e - b * c)));
    assert.equal((a + b) * (c + e) * D ** 2n * (s * s + s * t + t * t),
      (u * u - u * v + v * v) * (s - t) ** 2n);
    if (D % 3n === 0n) ramifiedDenominators++;
    let differenceMask = 0, delta = 1n;
    for (const [index, p] of primes.entries()) {
      const active = (u + v) % p !== 0n;
      const count = Number((a + b) % p === 0n) + Number((c + e) % p === 0n);
      const agreement = (a * e - b * c) % p === 0n;
      assert.equal(count, active ? Number(!agreement) : 2 * Number(agreement));
      if (active && !agreement) {
        differenceMask |= 1 << index;
        if (odd.has(p)) delta *= p;
      }
    }
    const C = u * u - u * v + v * v, L = s * s + s * t + t * t;
    const Q = 9n * (u * s * s + v * t * t) ** 2n - 12n * F * (u * u * s - v * v * t);
    assert.ok(isSquare(Q) && isSquare(delta * C * L));
    assert.equal((a + b) * (c + e) % delta, 0n);
    assert.ok(isSquare((a + b) * (c + e) / delta));
    let G = gcd(D, u + v);
    while (G % 3n === 0n) G /= 3n;
    G *= nonsplit;
    assert.equal((s - t) % G, 0n);
    assert.equal((u + v) % G, 0n);
    assert.equal(gcd(t * L * delta, G), 1n);
    if (G > 1n) nontrivialModuli++;
    const key = [u, v, D].join(',');
    if (!centers.has(key)) centers.set(key, new Set());
    assert.ok(!centers.get(key).has(differenceMask));
    centers.get(key).add(differenceMask);
    chords++;
  }
  repeatedCenters += [...centers.values()].filter(set => set.size > 1).length;
}
assert.ok(ramifiedDenominators > 0 && repeatedCenters > 0);
console.log(chords, 'directions checked, including', ramifiedDenominators,
  'with 3 dividing the denominator,', nontrivialModuli, 'with a nontrivial common modulus,',
  'and', repeatedCenters, 'nonzero repeated centers.');
