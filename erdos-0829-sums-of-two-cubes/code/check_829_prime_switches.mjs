import assert from 'node:assert/strict';

// Every Eisenstein integer is represented by its coefficients in 1, omega.
const one = [1n, 0n];
const omega = [0n, 1n];
const sqrtMinusThree = [1n, 2n];
const units = [one, omega, [-1n, -1n], [-1n, 0n], [0n, -1n], [1n, 1n]];

function gcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b) [a, b] = [b, a % b];
  return a;
}

function multiply([a, b], [c, d]) {
  return [a * c - b * d, a * d + b * c - b * d];
}

const conjugate = ([a, b]) => [a - b, -b];
const norm = ([a, b]) => a * a - a * b + b * b;
const scale = ([a, b], n) => [a * n, b * n];
const subtract = ([a, b], [c, d]) => [a - c, b - d];
const content = ([a, b]) => gcd(a, b);
const coordinateSum = ([a, b]) => a + b;
const cubeSum = ([a, b]) => a ** 3n + b ** 3n;
const sortedPositive = ([a, b]) => a > 0n && a <= b;

function integerQuotient(z, n) {
  assert(z.every(c => c % n === 0n));
  return z.map(c => c / n);
}

function exactQuotient(a, b) {
  return integerQuotient(multiply(a, conjugate(b)), norm(b));
}

function nearest(x, n) {
  return x >= 0n ? (x + n / 2n) / n : -nearest(-x, n);
}

function eisensteinGcd(a, b) {
  while (norm(b)) {
    const n = norm(b);
    const q = multiply(a, conjugate(b)).map(c => nearest(c, n));
    const remainder = subtract(a, multiply(q, b));
    assert(norm(remainder) < n);
    [a, b] = [b, remainder];
  }
  return a;
}

function complete(alpha, beta, u, v) {
  const E = subtract(scale(beta, v), scale(alpha, u));
  const raw = multiply(multiply([1n, 1n], sqrtMinusThree), conjugate(E));
  const G = content(raw);
  const t = integerQuotient(raw, G);
  let P = multiply(t, beta);
  let Q = multiply(t, alpha);
  if (coordinateSum(P) < 0n) {
    P = scale(P, -1n);
    Q = scale(Q, -1n);
  }
  return {P, Q, G};
}

function verify(P, Q) {
  assert(sortedPositive(P) && sortedPositive(Q));
  if (coordinateSum(P) < coordinateSum(Q)) [P, Q] = [Q, P];
  const N = cubeSum(P);
  assert.equal(cubeSum(Q), N);
  const g = gcd(coordinateSum(P), coordinateSum(Q));
  const u = coordinateSum(P) / g;
  const v = coordinateSum(Q) / g;
  assert(u > v && u ** 3n < 4n * v ** 3n);
  const common = eisensteinGcd(Q, P);
  const alpha = exactQuotient(Q, common);
  const beta = exactQuotient(P, common);
  const T = norm(alpha) / u;
  assert.equal(norm(alpha), u * T);
  assert.equal(norm(beta), v * T);
  assert.equal(gcd(u * v, T), 1n);
  const completed = complete(alpha, beta, u, v);
  assert.deepEqual(completed.P, P);
  assert.deepEqual(completed.Q, Q);
  const {G} = completed;
  const D = u * v * T;
  let determinant = P[0] * Q[1] - P[1] * Q[0];
  if (determinant < 0n) determinant = -determinant;
  assert.equal(3n * D * determinant, N * G);
  assert.equal(3n * (u ** 3n - v ** 3n) % G, 0n);
  const signedJ = beta[0] * alpha[1] - beta[1] * alpha[0];
  const J = signedJ < 0n ? -signedJ : signedJ;
  const C = norm(subtract(scale(beta, v), scale(alpha, u)));
  assert.equal(G ** 3n * N, 9n * D * J * C);
  if (G === 3n && N % 3n) {
    assert.equal(gcd(D, J * C), 1n);
    assert.equal(gcd(J, C / 3n), 1n);
  }
  const branchGcd = gcd(N, determinant);
  assert(N === D * branchGcd || N === 3n * D * branchGcd);
  return {N, u, v, T, D, G, determinant};
}

function positivePairs(limit) {
  const pairs = [];
  for (let b = 1n; b <= limit; b++) {
    for (let a = 1n; a <= b; a++) {
      if (gcd(a, b) === 1n) pairs.push([a, b]);
    }
  }
  return pairs;
}

function auditBox(limit) {
  const byN = new Map();
  for (const P of positivePairs(limit)) {
    const N = cubeSum(P);
    if (!byN.has(N)) byN.set(N, []);
    byN.get(N).push(P);
  }
  let witnesses = 0;
  let primeToThree = 0;
  let dividesN = 0;
  for (const pts of byN.values()) {
    for (let i = 0; i < pts.length; i++) {
      for (let j = 0; j < i; j++) {
        const data = verify(pts[i], pts[j]);
        witnesses++;
        if (data.N % 3n) primeToThree++;
        if (data.N % data.determinant === 0n) dividesN++;
      }
    }
  }
  return {witnesses, primeToThree, dividesN};
}

// Quotients of the fractional ideals (B_P) across unrelated cube sums.
function idealName(a) {
  return units.map(unit => multiply(unit, a).join(',')).sort()[0];
}

function auditSidon(limit) {
  const pts = positivePairs(limit);
  const ratios = new Set();
  for (const P of pts) {
    for (const Q of pts) {
      if (P === Q) continue;
      const a = scale(Q, coordinateSum(P));
      const b = scale(P, coordinateSum(Q));
      const common = eisensteinGcd(a, b);
      const key = idealName(exactQuotient(a, common)) + '/' +
        idealName(exactQuotient(b, common));
      assert(!ratios.has(key));
      ratios.add(key);
    }
  }
  return {points: pts.length, distinctDirectedRatios: ratios.size};
}

function auditPrescribedPrimes(generators) {
  const prescribedD = generators.reduce((d, pi) => d * norm(pi), 1n);
  const witnesses = new Set();
  const inputs = new Set();
  function visit(i, x, y, z) {
    if (i < generators.length) {
      for (const pi of [generators[i], conjugate(generators[i])]) {
        visit(i + 1, multiply(x, pi), y, z);
        visit(i + 1, x, multiply(y, pi), z);
        visit(i + 1, x, y, multiply(z, pi));
      }
      return;
    }
    const u = norm(x);
    const v = norm(y);
    if (u <= v || u ** 3n >= 4n * v ** 3n) return;
    let eligibleUnits = 0;
    for (const unit of units) {
      const alpha = multiply(unit, multiply(x, z));
      const beta = multiply(y, conjugate(z));
      const {P, Q} = complete(alpha, beta, u, v);
      if (!sortedPositive(P) || !sortedPositive(Q)) continue;
      const {N, D} = verify(P, Q);
      assert.equal(D, prescribedD);
      const key = P.join(',') + '/' + Q.join(',');
      assert(!witnesses.has(key));
      witnesses.add(key);
      inputs.add(N);
      eligibleUnits++;
    }
    assert(eligibleUnits <= 1);
  }
  visit(0, one, one, one);
  return {D: String(prescribedD), witnesses: witnesses.size, distinctInputs: inputs.size};
}

assert.deepEqual(verify([9n, 10n], [1n, 12n]), {
  N: 1729n, u: 19n, v: 13n, T: 1n, D: 247n, G: 42n, determinant: 98n
});
assert.deepEqual(verify([50n, 291n], [123n, 284n]), {
  N: 11n * 13n * 31n * 37n * 151n, u: 37n, v: 31n, T: 1n,
  D: 31n * 37n, G: 3n, determinant: 11n * 13n * 151n
});
console.log('All repeated primitive pairs in the box of side 600', auditBox(600n));
console.log('All off-diagonal ideal ratios in the box of side 21', auditSidon(21n));
const prime13 = [4n, 1n], prime19 = [5n, 2n], prime31 = [6n, 1n];
for (const list of [[prime13, prime19], [prime13, prime19, prime31],
                    [prime13, prime19, prime31, [7n, 3n], [7n, 1n]]]) {
  console.log('All complete changed-prime assignments', auditPrescribedPrimes(list));
}
