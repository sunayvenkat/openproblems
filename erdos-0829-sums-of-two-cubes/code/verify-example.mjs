// Run with Node.js. All arithmetic used in the certificate is exact.
import assert from 'node:assert/strict';

const tester = 521n;
const residual = 983324887n;
const n = tester * 7n ** 4n * 13n ** 4n * residual;

function isPrime(value) {
  if (value < 2n) return false;
  for (let divisor = 2n; divisor * divisor <= value; divisor++) {
    if (value % divisor === 0n) return false;
  }
  return true;
}

// Coordinates in F_521[w] / (w^2 + w + 1).
function multiply([a, b], [c, d]) {
  return [a*c - b*d, a*d + b*c - b*d].map(x => (x % tester + tester) % tester);
}

function power(element, exponent) {
  let result = [1n, 0n];
  while (exponent > 0n) {
    if (exponent % 2n === 1n) result = multiply(result, element);
    element = multiply(element, element);
    exponent /= 2n;
  }
  return result;
}

function integerSqrt(value) {
  if (value < 2n) return value;
  let current = value;
  let next = (current + 1n) / 2n;
  while (next < current) {
    current = next;
    next = (current + value / current) / 2n;
  }
  return current;
}

assert([7n, 13n, tester, residual].every(isPrime));
assert.equal(tester % 3n, 2n);
assert.equal(n, 35131793669480646047n);

// Frobenius conjugates w, so v^(6*(tester-1)) = (conjugate(v)/v)^6.
// Sixth powers identify exactly the classes modulo the six units.
const [seven, thirteen] = [[3n, 1n], [4n, 1n]].map(v => power(v, 6n * (tester - 1n)));
const residues = new Set();
for (let a = 0n; a <= 8n; a++) {
  for (let b = 0n; b <= 8n; b++) {
    residues.add(multiply(power(seven, a), power(thirteen, b)).join(','));
  }
}
assert.equal(residues.size, 81); // Translating [0,8]^2 gives [-4,4]^2.

let divisors = [1n];
for (const [prime, exponent] of [[7n, 4], [13n, 4], [tester, 1], [residual, 1]]) {
  divisors = divisors.flatMap(d => Array.from({length: exponent + 1}, (_, i) => d * prime ** BigInt(i)));
}
assert.equal(divisors.length, 100);
const pairs = [];
function unorderedPair(value, sum) {
  if (sum ** 3n < value || sum ** 3n > 4n * value) return;
  const threeDelta = 4n * (value / sum) - sum * sum;
  if (threeDelta % 3n !== 0n) return;
  const delta = threeDelta / 3n;
  const difference = integerSqrt(delta);
  if (difference * difference !== delta || (sum + difference) % 2n !== 0n) return;
  return [(sum - difference) / 2n, (sum + difference) / 2n];
}
for (const sum of divisors) {
  const pair = unorderedPair(n, sum);
  if (pair) pairs.push(pair);
}
assert.deepEqual(pairs, [[1078714n, 3235687n]]);
assert.equal(pairs[0][0] ** 3n + pairs[0][1] ** 3n, n);
console.log(`Verified ${residues.size} distinct residue classes and all ${divisors.length} divisors.`);
console.log(`The only unordered pair for ${n} is (${pairs[0].join(', ')}).`);

// Compute the cofactor theorem's exceptional set independently of the
// sum-of-cubes test. Use 1,w coordinates in the Eisenstein integers.
const norm = (a, b) => a*a - a*b + b*b;
function primePowerBase(value) {
  if (value < 2n) return;
  let p = 2n;
  while (p*p <= value && value % p !== 0n) p++;
  if (p*p > value) p = value;
  while (value % p === 0n) value /= p;
  if (value === 1n) return p;
}

function cofactorExceptions(cofactor) {
  const lines = [];
  const exceptions = new Set();
  function record(value) {
    const p = primePowerBase(value);
    if (p !== undefined && p > 3n && cofactor % p !== 0n) exceptions.add(p);
  }
  // N(a+bw) >= 3a^2/4 and >= 3b^2/4.
  const bound = 2n * (1n + integerSqrt(cofactor));
  for (let a = -bound; a <= bound; a++) {
    for (let b = -bound; b <= bound; b++) {
      const q = norm(a, b);
      if (q === 0n || cofactor % q !== 0n) continue;
      const c = cofactor / q;
      lines.push([a+b, a-2n*b, c]); // (a+b)u + (a-2b)v = M/q.
      if (a >= 0n && b >= 0n && (a+b) % c === 0n) record((a+b)/c);
    }
  }
  for (const [i, [a,b,c]] of lines.entries()) {
    for (const [d,e,f] of lines.slice(0,i)) {
      const determinant = a*e - b*d;
      if (determinant === 0n) continue;
      const x = c*e - b*f, y = a*f - c*d;
      if (x % determinant === 0n && y % determinant === 0n) {
        record(norm(x/determinant, y/determinant));
      }
    }
  }
  return { lineCount: lines.length, exceptions };
}
const { lineCount, exceptions } = cofactorExceptions(91n);
assert.equal(lineCount, 54);
assert.deepEqual(exceptions, new Set([11n,17n,19n,37n,109n,307n,1423n,6991n]));
assert.equal(91n * 19n, 1n**3n + 12n**3n);
assert.equal(91n * 19n, 9n**3n + 10n**3n);

// A nonempty positive layer has p^j <= 91^2, hence both coordinates <= 91.
const layers = new Map();
for (let x = 0n; x <= 91n; x++) {
  for (let y = x; y <= 91n; y++) {
    const value = x**3n + y**3n;
    if (value % 91n !== 0n || value > 91n**3n) continue;
    const p = primePowerBase(value / 91n);
    if (p === undefined || 546n % p === 0n || (x % p === 0n && y % p === 0n)) continue;
    layers.set(value, 1 + (layers.get(value) ?? 0));
  }
}
assert.deepEqual([...layers].filter(([, count]) => count > 1), [[1729n, 2]]);
console.log(`Verified all ${lineCount} cofactor lines for 91. Its only prime with a multiple positive layer is 19.`);

let checked = 0;
let outside = 0;
for (let m = 1n; m <= 100n; m++) {
  const { exceptions: badPrimes } = cofactorExceptions(m);
  const divisorsOfM = [];
  for (let s = 1n; s <= m; s++) {
    if (m % s === 0n) divisorsOfM.push(s);
  }
  const baseCount = divisorsOfM.filter(s => unorderedPair(m, s)).length;
  for (let p = 5n; p <= 100n; p++) {
    if (!isPrime(p) || m % p === 0n) continue;
    let divisorsOfN = [...divisorsOfM];
    for (let k = 1; k <= 6; k++) {
      const pk = p ** BigInt(k);
      const value = m * pk;
      divisorsOfN.push(...divisorsOfM.map(s => s * pk));
      const count = divisorsOfN.filter(s => unorderedPair(value, s)).length;
      const base = k % 3 === 0 ? baseCount : 0;
      assert(count <= 2 * divisorsOfM.length);
      if (!badPrimes.has(p)) {
        assert(count <= Math.ceil(k / 3) + base);
        outside++;
      }
      checked++;
    }
  }
}
console.log(`Verified ${checked} triples (M,p,k), including ${outside} with p outside the computed exceptional set.`);

// The split version uses all four generators, each modulo the same ideal.
const splitTester = 101281n;
const root = 50219n;
const conjugate = root * root % splitTester;
assert.equal((root + conjugate + 1n) % splitTester, 0n);
let classes = new Set([1n]);
for (const factor of [3n+root, 3n+conjugate, 4n+root, 4n+conjugate]) {
  const step = factor**6n % splitTester;
  const next = new Set();
  for (const start of classes) {
    let term = start;
    for (let j = 0; j <= 8; j++) {
      next.add(term);
      term = term * step % splitTester;
    }
  }
  classes = next;
}
assert.equal(classes.size, 9**4);
const splitResidual = 37163499405577n;
for (const p of [7n, 13n, splitTester, splitResidual]) {
  assert(isPrime(p));
  assert.equal(p % 3n, 1n);
}
const splitN = 7n**4n * 13n**4n * splitTester * splitResidual;
assert.equal(splitN, 258113162190240993141253657n);
const splitDivisors = [];
for (let i = 0n; i <= 4n; i++) {
  for (let j = 0n; j <= 4n; j++) {
    const d = 7n**i * 13n**j;
    splitDivisors.push(d, d*splitTester, d*splitResidual, d*splitTester*splitResidual);
  }
}
assert.equal(splitDivisors.length, 100);
const splitPairs = splitDivisors.map(s => unorderedPair(splitN, s)).filter(Boolean);
assert.deepEqual(splitPairs, [[209677104n, 629030857n]]);
assert.equal(splitPairs[0][0]**3n + splitPairs[0][1]**3n, splitN);
console.log(`Verified ${classes.size} distinct classes for the split prime ${splitTester} and the unique unordered pair for ${splitN}.`);
