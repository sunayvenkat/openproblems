import assert from 'node:assert/strict';

// In each row the generator is a+bω and the rational prime is its norm.
const examples = [
  {
    P: 19, g: 2, rows: [[7n, 3, 1]], pairs: [[2n, 5n]],
  },
  {
    P: 109, g: 6, rows: [[331n, 21, 10], [373n, 21, 4]],
    pairs: [[99n, 232n]],
  },
  {
    P: 163, g: 2, rows: [[3847n, 63, 2], [61n, 9, 4], [1303n, 41, 14]],
    pairs: [[167n, 3680n]],
  },
  {
    P: 1297, g: 10, rows: [
      [40036841281n, 201375, 2591],
      [1802378185561n, 1444041, 233720],
      [40047590521n, 210559, 22840],
    ], pairs: [],
  },
  {
    P: 17497, g: 5, rows: [
      [6614074863446761n, 90217664, 22533299],
      [40002332535721n, 6876864, 1309139],
      [40066136565121n, 6977275, 1603336],
      [40010367747601n, 7016509, 1751320],
      [40065326017201n, 6661536, 726295],
      [40023433922761n, 6876765, 1303901],
    ], pairs: [],
  },
];

function power(base, exponent, modulus) {
  let value = 1n;
  for (base %= modulus; exponent; exponent /= 2n) {
    if (exponent % 2n) value = value * base % modulus;
    base = base * base % modulus;
  }
  return value;
}

function integerRoot(n) {
  if (n < 2n) return n;
  let r = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const next = (r + n / r) / 2n;
    if (next >= r) return r;
    r = next;
  }
}

function checkPrime(p) {
  // Fully factor p−1 by trial division, then find an element of order p−1.
  assert(p > 2n);
  const divisors = [];
  let remaining = p - 1n;
  for (let f = 2n; f * f <= remaining; f += f === 2n ? 1n : 2n) {
    if (remaining % f) continue;
    divisors.push(f);
    while (remaining % f === 0n) remaining /= f;
  }
  if (remaining > 1n) divisors.push(remaining);
  for (let a = 2n; a < 1000n; a++) {
    if (power(a, p - 1n, p) === 1n &&
        divisors.every(q => power(a, (p - 1n) / q, p) !== 1n)) return;
  }
  assert.fail('Missing primality certificate');
}

for (const {P, g, rows, pairs} of examples) {
  const modulus = 3 ** rows.length;
  const mod = x => (x % modulus + modulus) % modulus;
  assert.equal((P - 1) % (3 * modulus), 0);
  const bp = BigInt(P);
  const omega = Number(power(BigInt(g), BigInt((P - 1) / 3), bp));
  const logs = Array(P);
  let v = 1;
  for (let i = 0; i < P - 1; i++) {
    assert.equal(logs[v], undefined);
    logs[v] = i;
    v = v * g % P;
  }
  assert.equal(v, 1);
  const primes = [bp, ...rows.map(([p]) => p)];
  assert.equal(new Set(primes).size, primes.length);
  primes.forEach(checkPrime);
  const n = primes.reduce((a, b) => a * b);
  const digits = rows.map(([p, a, b], i) => {
    assert.equal(BigInt(a)**2n - BigInt(a)*BigInt(b) + BigInt(b)**2n, p);
    const x = logs[(a + omega*b) % P];
    const y = logs[(a + (P - 1 - omega)*b) % P];
    assert.equal(x % 3**i, 0);
    assert.equal(y % 3**i, 0);
    assert((x - y) % 3**(i + 1) !== 0);
    return [x, y];
  });

  // If π₀=a+bω vanishes at the chosen embedding, its conjugate reduces to 2a−b.
  let anchor;
  for (let b = 1; b*b <= 4*P/3; b++) {
    const k = Math.floor(Math.sqrt(4*P - 3*b*b));
    if (k*k !== 4*P - 3*b*b || (k+b) % 2) continue;
    const a = (k+b)/2;
    if ((a + omega*b) % P === 0 || (a + (P-1-omega)*b) % P === 0) {
      anchor = logs[k % P];
      break;
    }
  }
  assert.notEqual(anchor, undefined);
  const decodedSums = [];
  for (let branch = 0; branch < 3; branch++) {
    const totals = new Set();
    for (let word = 0; word < modulus; word++) {
      let code = word;
      let total = branch ? -anchor : 0;
      let s = branch ? 1n : bp;
      for (const [j, [x, y]] of digits.entries()) {
        const letter = code % 3;
        code = Math.floor(code / 3);
        if (letter === 0) s *= rows[j][0];
        const options = branch === 0 ? [0,x-y,y-x]
          : branch === 1 ? [x+y,-y,-x] : [x+y,-x,-y];
        total += options[letter];
      }
      totals.add(mod(total));
      if (mod(total) === 0) decodedSums.push(s);
    }
    assert.equal(totals.size, modulus);
  }
  assert.equal(decodedSums.length, 3);
  assert.equal(decodedSums[0], n);
  assert.equal(decodedSums[1], decodedSums[2]);

  const divisors = [1n];
  for (const p of primes) divisors.push(...divisors.map(d => d*p));
  const actual = [];
  let localTests = 0;
  for (const s of divisors) {
    if (s**3n < n || s**3n > 4n*n) continue;
    const numerator = 4n*(n/s) - s*s;
    if (numerator % 3n) continue;
    const disc = numerator / 3n;
    const k = integerRoot(disc);
    if (k*k === disc && (s-k) % 2n === 0n) {
      actual.push([(s-k)/2n,(s+k)/2n]);
      assert.equal(s, decodedSums[1]);
    }
    if (P === 17497 && s % rows[0][0] === 0n) {
      assert(s**3n * 1000n >= 1331n*n && s**3n * 1000n <= 2197n*n);
      assert.equal(disc % 8n, 1n);
      for (const p of [3n, 5n, ...primes]) assert.equal(power(disc,(p-1n)/2n,p), 1n);
      localTests++;
    }
  }
  assert.deepEqual(actual, pairs);
  for (const [x,y] of pairs) assert.equal(x**3n+y**3n,n);
  if (P === 17497) {
    assert.equal(decodedSums[1], 1n);
    assert.equal(localTests, 5);
  }
  if (P === 1297) {
    assert.equal(decodedSums[1], 1n);
    const roots = [BigInt(omega), ...rows.map(([p,a,b]) =>
      (p - BigInt(a)) * power(BigInt(b),p-2n,p) % p)];
    const matrix = primes.map((p,i) => {
      const row = primes.map((q,j) => {
        if (i === j) return 0;
        const value = power(q,(p-1n)/3n,p);
        if (value === 1n) return 0;
        if (value === roots[i]) return 1;
        assert.equal(value, roots[i]**2n % p);
        return 2;
      });
      row[i] = (3 - row.reduce((a,b) => a+b,0)%3)%3;
      return row;
    });
    const c = matrix[0][1];
    assert(c !== 0);
    assert.deepEqual(matrix, [[3-c,c,0,0],[c,3-c,0,0],[0,0,0,0],[0,0,0,0]]);
    const target = n*n;
    const s = primes[2]**2n;
    assert(1000n*s**3n >= 2197n*target && 1000n*s**3n <= 2744n*target);
    const disc = (4n*(target/s)-s*s)/3n;
    assert.equal(disc%8n,1n);
    for (const p of [3n,...primes]) assert.equal(power(disc,(p-1n)/2n,p),1n);
    const squareDivisors = [1n];
    for (const p of primes) {
      const previous = squareDivisors.slice();
      squareDivisors.push(...previous.map(v => v*p), ...previous.map(v => v*p*p));
    }
    assert.equal(squareDivisors.length, 81);
    for (const d of squareDivisors) {
      if (d**3n < target || d**3n > 4n*target) continue;
      const numerator = 4n*(target/d)-d*d;
      if (numerator%3n === 0n) assert.notEqual(integerRoot(numerator/3n)**2n, numerator/3n);
    }
    console.log('Rank-one matrix on four prime factors, all 81 divisors of the squared input checked.');
  }
  console.log('P = %d, %d words per branch, surviving sum %s, unordered pairs %d, locally tested divisors %d',
    P, modulus, decodedSums[1], actual.length, localTests);
}

// Local character criterion for the exact stability theorem at 1729.
const core = [7n,13n,19n], cubeRoots = [2n,3n,7n];
const basis = [[1,1,2,0],[2,0,2,1]]; // Three prime letters and the unit phase.
for (const p of [139n,223n]) {
  assert.notEqual(power(1729n,(p-1n)/3n,p),1n);
  const characters = core.map((q,i) => {
    const value = power(p,(q-1n)/3n,q);
    if (value === 1n) return 0;
    if (value === cubeRoots[i]) return 1;
    assert.equal(value,cubeRoots[i]**2n%q);
    return 2;
  });
  for (const [a,b,c,k] of basis) {
    const local = a*characters[0]+b*characters[1]+c*characters[2]-k*Number((p-1n)/3n);
    assert(local % 3 === 0);
  }
}
for (const added of [[139n],[223n],[139n,223n],[5n,139n,223n]]) {
  const m = added.reduce((v,p) => v*p);
  const target = 1729n*m**3n;
  const divisors = [1n];
  for (const p of [...core,...added]) {
    const previous = divisors.slice();
    const exponent = core.includes(p) ? 1 : 3;
    for (let j=1; j<=exponent; j++) divisors.push(...previous.map(v => v*p**BigInt(j)));
  }
  const actual = [];
  for (const s of divisors) {
    if (s**3n < target || s**3n > 4n*target) continue;
    const numerator = 4n*(target/s)-s*s;
    if (numerator%3n) continue;
    const root = integerRoot(numerator/3n);
    if (root*root === numerator/3n && (s-root)%2n === 0n)
      actual.push([(s-root)/2n,(s+root)/2n]);
  }
  actual.sort(([a],[b]) => a < b ? -1 : a > b ? 1 : 0);
  assert.deepEqual(actual,[[m,12n*m],[9n*m,10n*m]]);
}
console.log('The split-prime stability criterion and four full scaled fibers of 1729 passed.');
