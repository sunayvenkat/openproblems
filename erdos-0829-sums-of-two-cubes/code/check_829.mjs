import assert from 'node:assert/strict';

const origin = [-1n, 1n, 0n];
const key = p => p.join('/');
const same = (p, q) => p.every((v, i) => v === q[i]);
const negate = ([u, v, w]) => w === 0n ? origin : [v, u, w];

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

function normalize(u, v, w) {
  const g = gcd(gcd(u, v), w);
  assert(g > 0n);
  if (w === 0n) {
    assert.equal(u, -v);
    return origin;
  }
  const factor = w > 0n ? g : -g;
  return [u / factor, v / factor, w / factor];
}

// Ordinary projective coordinates for Y²Z − dYZ² = X³.
function image([u, v, w]) {
  return w === 0n ? [0n, 1n, 0n] : [-u * v * w, u ** 3n, w ** 3n];
}

function integerCubeRoot(n) {
  assert(n >= 0n);
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 3));
  for (;;) {
    const next = (2n * x + n / (x * x)) / 3n;
    if (next >= x) return x;
    x = next;
  }
}

function cubeRoot(n) {
  const root = n < 0n ? -integerCubeRoot(-n) : integerCubeRoot(n);
  assert.equal(root ** 3n, n);
  return root;
}

function checkPoint(d, p) {
  const [u, v, w] = p;
  assert.equal(u ** 3n + v ** 3n, d * w ** 3n);
  const [x, y, z] = image(p);
  assert.equal(y * (y - d * z) * z, x ** 3n);
  if (w === 0n) return;
  assert.equal(z / gcd(x, z), w * w);
  assert.deepEqual([cubeRoot(y), cubeRoot(d * z - y), cubeRoot(z)], p);
  assert.deepEqual(image(negate(p)), [x, d * z - y, z]);
}

function add(d, p, q) {
  const [u, v, w] = p;
  const [a, b, c] = q;
  if (w === 0n) return q;
  if (c === 0n) return p;
  let sum;
  if (same(p, q)) {
    const u3 = u ** 3n, v3 = v ** 3n;
    sum = normalize(-v * (2n * u3 + v3), u * (u3 + 2n * v3), w * (u3 - v3));
  } else {
    const s = u * u * a + v * v * b - d * w * w * c;
    const t = u * a * a + v * b * b - d * w * c * c;
    sum = normalize(t * v - s * b, t * u - s * a, t * w - s * c);
  }

  // Independently check the chord or tangent on the Weierstrass curve.
  const [x, y, z] = image(p), [h, k, l] = image(q);
  const line = same(p, q)
    ? [-3n * x * x, 2n * y * z - d * z * z, y * y - 2n * d * y * z]
    : [y * l - z * k, z * h - x * l, x * k - y * h];
  const third = image(negate(sum));
  assert(line.some(coefficient => coefficient !== 0n));
  assert.equal(line.reduce((n, coefficient, i) => n + coefficient * third[i], 0n), 0n);
  return sum;
}

function multiples(d, p, radius) {
  const table = new Map([[0, origin]]);
  for (let j = 1; j <= radius; ++j) {
    const next = add(d, table.get(j - 1), p);
    table.set(j, next);
    table.set(-j, negate(next));
  }
  return table;
}

function checkDivisorProducts(d, m, points) {
  const positive = points.filter(([u, v]) => u >= 0n && v >= 0n);
  const sums = positive.map(([u, v, w]) => (u + v) * (m / w));
  const differences = positive.map(([u, v, w]) => (v - u) * (m / w));
  const graphProducts = new Set(), eisensteinProducts = new Set(), graphQuotients = new Set();
  const decompositions = new Map();
  for (let i = 0; i < positive.length; ++i) {
    for (let j = i; j < positive.length; ++j) {
      const sum = key(add(d, positive[i], positive[j]));
      const product = sums[i] * sums[j];
      const signature = sum + ' ' + product;
      assert(!graphProducts.has(signature), 'elliptic sum and divisor product collided');
      graphProducts.add(signature);
      decompositions.set(sum, (decompositions.get(sum) ?? 0) + 1);

      // In the basis (1, i√3), these are the two coordinates of 4 z_i z_j.
      const real = product - 3n * differences[i] * differences[j];
      const imaginary = sums[i] * differences[j] + sums[j] * differences[i];
      const common = gcd(product, gcd(real, imaginary));
      const eisenstein = key([real / common, imaginary / common, product / common]);
      assert(!eisensteinProducts.has(eisenstein), 'Eisenstein product collided');
      eisensteinProducts.add(eisenstein);

      if (sum === key(origin)) continue;
      const g = gcd(sums[i], sums[j]);
      const orders = i === j ? [[i, j]] : [[i, j], [j, i]];
      for (const [first, second] of orders) {
        const quotient = sum + ' ' + key([sums[first] / g, sums[second] / g]);
        assert(!graphQuotients.has(quotient), 'elliptic sum and divisor quotient collided');
        graphQuotients.add(quotient);
      }
    }
  }
  decompositions.delete(key(origin));
  const repeated = [...decompositions.values()].filter(count => count > 1).length;
  return {pairs: graphProducts.size, repeated};
}

function checkSet(d, supplied, label) {
  // S consists of distinct affine points, and zero is excluded from S−S.
  const distinct = new Map(supplied.map(p => [key(p), p]));
  distinct.delete(key(origin));
  const points = [...distinct.values()];
  const differences = new Map();
  let denominatorProduct = 1n, common = 1n;
  for (const p of points) {
    checkPoint(d, p);
    const w = p[2];
    denominatorProduct *= w;
    common = common / gcd(common, w) * w;
    for (const q of points) {
      const difference = add(d, p, negate(q));
      if (difference[2] !== 0n) differences.set(key(difference), difference);
    }
  }
  let right = common;
  for (const p of differences.values()) {
    checkPoint(d, p);
    right *= p[2];
  }
  assert.equal(right % denominatorProduct, 0n);
  const positive = new Set();
  for (const [u, v, w] of points) {
    if (u <= 0n || v <= 0n) continue;
    const x = u * (common / w), y = v * (common / w);
    assert.equal(x ** 3n + y ** 3n, d * common ** 3n);
    assert(!positive.has(key([x, y])));
    positive.add(key([x, y]));
  }
  const products = checkDivisorProducts(d, common, points);
  console.log(label + ': ' + points.length + ' points, ' + differences.size +
    ' nonzero differences, ' + positive.size + ' positive ordered pairs, ' +
    common.toString().length + ' decimal digits in denominator lcm; divisibility passed. ' +
    products.pairs + ' divisor-product signatures, including ' + products.repeated + ' repeated nonzero elliptic sums.');
}

const line = multiples(9n, [1n, 2n, 1n], 24);
for (let i = 1; i <= 24; ++i) {
  for (let j = 1; j <= 24; ++j) {
    const k = Number(gcd(BigInt(i), BigInt(j)));
    assert.equal(gcd(line.get(i)[2], line.get(j)[2]), line.get(k)[2]);
  }
}
console.log('d=9: all 576 indexed strong-divisibility identities passed.');
let usedPrimes = 6n * 9n;
let newSplitNumerators = 0;
for (let j = 1; j <= 24; ++j) {
  const [u, v, w] = line.get(j);
  const common = gcd(12n * 9n * w, u + v);
  const numerator = 12n * 9n * w / common, denominator = (u + v) / common;
  if (j > 12) {
    let remaining = numerator, shared = gcd(remaining, usedPrimes);
    while (shared > 1n) {
      remaining /= shared;
      shared = gcd(remaining, usedPrimes);
    }
    assert(remaining > 1n, 'Mordell numerator lacked a new good prime');
    assert.equal(remaining % 3n, 1n);
    ++newSplitNumerators;
  }
  usedPrimes *= numerator * denominator;
}
console.log('d=9: all ' + newSplitNumerators + ' indices from 13 through 24 have a new good numerator prime.');
checkSet(9n, [...line.values(), line.get(1)], 'd=9, indices -24 through 24');

const row = multiples(1729n, [1n, 12n, 1n], 3);
const column = multiples(1729n, [9n, 10n, 1n], 3);
const grid = [];
for (const p of row.values()) {
  for (const q of column.values()) grid.push(add(1729n, p, q));
}
checkSet(1729n, [...grid, grid[0], grid[1]], 'd=1729, grid [-3,3]^2');
checkSet(1729n, grid.filter(([u, v]) => u > 0n && v > 0n), 'd=1729, positive part of grid');

function integerSquareRoot(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const next = (x + n / x) / 2n;
    if (next >= x) return x;
    x = next;
  }
}

function certifyPrime(p) {
  // Sorenson–Webster, Theorem 1.1, https://arxiv.org/abs/1509.00864 .
  const bases = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
  assert(p >= 2n && p < 318665857834031151167461n);
  if (bases.includes(p)) return;
  assert(p % 2n !== 0n);
  let odd = p - 1n, twos = 0;
  while (odd % 2n === 0n) { odd /= 2n; twos++; }
  for (const base of bases) {
    let value = 1n, power = base;
    for (let exp = odd; exp > 0n; exp >>= 1n) {
      if (exp & 1n) value = value * power % p;
      power = power * power % p;
    }
    if (value === 1n) continue;
    for (let j = 1; j < twos && value !== p - 1n; j++) value = value * value % p;
    assert.equal(value, p - 1n);
  }
}

function divisorHalves(n, factorization) {
  const halves = [[1n], [1n]];
  let product = 1n;
  for (const [index, [prime, exponent]] of factorization.entries()) {
    certifyPrime(prime);
    assert(exponent >= 1 && gcd(product, prime) === 1n);
    const half = halves[index % 2];
    const previous = [...half];
    let power = 1n;
    for (let j = 0; j < exponent; j++) {
      power *= prime;
      for (const divisor of previous) half.push(divisor * power);
    }
    product *= power;
  }
  assert.equal(product, n);
  halves[1].sort((a, b) => a < b ? -1 : a > b ? 1 : 0);
  return halves;
}

function* divisorsInWindow([left, right], low, high) {
  for (const u of left) {
    const threshold = (low + u - 1n) / u;
    let start = 0, end = right.length;
    while (start < end) {
      const middle = Math.floor((start + end) / 2);
      if (right[middle] < threshold) start = middle + 1;
      else end = middle;
    }
    for (let j = start; j < right.length && u * right[j] <= high; j++) yield u * right[j];
  }
}

function checkFullFiber(d, m, factorization, expected, sums, energy, expectedCandidates) {
  const n = d * m ** 3n;
  const halves = divisorHalves(n, factorization);
  let candidates = 0;
  const found = new Set();
  // Every pair gives a divisor s=x+y of n and satisfies s(s²+3t²)=4n with t=x−y.
  for (const s of divisorsInWindow(halves, integerCubeRoot(n - 1n) + 1n, integerCubeRoot(4n * n))) {
    candidates++;
    const difference = 4n * n / s - s * s;
    if (difference % 3n !== 0n) continue;
    const t = integerSquareRoot(difference / 3n);
    if (3n * t * t !== difference || (s - t) % 2n !== 0n) continue;
    const x = (s + t) / 2n, y = (s - t) / 2n;
    assert(x >= y && y >= 0n && x ** 3n + y ** 3n === n);
    found.add(key([x, y]));
    found.add(key([y, x]));
  }
  const counts = new Map();
  const expectedPairs = new Set();
  for (const p of expected) {
    checkPoint(d, p);
    const [u, v, w] = p;
    assert.equal(m % w, 0n);
    expectedPairs.add(key([u * (m / w), v * (m / w)]));
    for (const q of expected) {
      const sum = key(add(d, p, q));
      counts.set(sum, (counts.get(sum) ?? 0) + 1);
    }
  }
  assert.deepEqual(found, expectedPairs);
  assert.equal(counts.size, sums);
  assert.equal([...counts.values()].reduce((total, k) => total + k * k, 0), energy);
  assert.equal(checkDivisorProducts(d, m, expected).pairs, found.size * (found.size + 1) / 2);
  if (expectedCandidates !== undefined) assert.equal(candidates, expectedCandidates);
  const divisorCount = halves[0].length * halves[1].length;
  console.log(`${divisorCount} total divisors, ${candidates} in the size window: entire ${found.size}-point fiber, ${sums} sums, energy ${energy}.`);
}

const seven = multiples(7n, [2n, -1n, 1n], 11);
const multiplier = seven.get(7)[2] * seven.get(11)[2];
assert.equal(multiplier, 479627587180316746380980957151329n);
const largeFactors = [13n, 127n, 397n, 421n, 463n, 1371217n, 4823149n, 81090239n];
checkFullFiber(7n, multiplier, [[7n, 4], ...largeFactors.map(p => [p, 3])],
  [-11, -7, 7, 11].map(j => seven.get(j)), 9, 36);

const primitive = [[517n, 2468n, 1n], [709n, 2456n, 1n], [1733n, 2152n, 1n]];
checkFullFiber(15170835645n, 1n, [[3n, 2], ...[5n, 7n, 31n, 37n, 199n, 211n].map(p => [p, 1])],
  [...primitive, ...primitive.map(negate)], 19, 90);

const positiveCore = 2724248230569896697541n;
const positiveChords = [
  [10230894n, 11824693n, 1n], [8518752n, 12818077n, 1n],
  [3515718n, 13891669n, 1n], [13039368n, 7975069n, 1n],
];
const thirdPoint = [-41039550n, 41571781n, 1n];
for (const [u, v] of [...positiveChords, thirdPoint]) {
  assert.equal(gcd(u, v), 1n);
  assert.equal(u ** 3n + v ** 3n, positiveCore);
}
for (const [i, j] of [[0, 1], [2, 3]]) {
  const [a, b] = positiveChords[i], [x, y] = positiveChords[j];
  assert.equal((thirdPoint[0] - a) * (y - b), (thirdPoint[1] - b) * (x - a));
  assert.deepEqual(add(positiveCore, positiveChords[i], positiveChords[j]), negate(thirdPoint));
}
checkFullFiber(positiveCore, 1n, [7n, 19n, 61n, 73n, 109n, 139n, 409n, 547n, 661n, 2053n].map(p => [p, 1]),
  [...positiveChords, ...positiveChords.map(negate)], 27, 216);

function chordDiscriminant(s, t) {
  const f = s ** 3n - t ** 3n;
  return [9n * s ** 4n - 12n * f * s, 18n * s * s * t * t, 9n * t ** 4n + 12n * f * t];
}

function evaluateForm([a, b, c], x, y) {
  return a * x * x + b * x * y + c * y * y;
}

const directions = [[1303n, 756n], [367n, 228n]];
const forms = directions.map(([s, t]) => chordDiscriminant(s, t));
// Check the Jacobian of a chord pencil and independence by rational 2-descent characters.
function certifyParameterRank(forms, scale, a2, a4, a6, points, evaluations) {
  const quartic = Array(5).fill(0n);
  for (const [i, a] of forms[0].entries()) {
    for (const [j, b] of forms[1].entries()) quartic[i + j] += a * b;
  }
  const [a, b, c, d, e] = quartic;
  const I = 12n * a * e - 3n * b * d + c * c;
  const J = 72n * a * c * e + 9n * b * c * d - 27n * a * d * d
    - 27n * b * b * e - 2n * c ** 3n;
  // Depress x³+a₂x²+a₄x+a₆ by x=X−a₂/3. Clear the fixed denominators.
  assert.equal((3n * a4 - a2 * a2) * scale ** 4n, -81n * I);
  assert.equal((27n * a6 - 9n * a2 * a4 + 2n * a2 ** 3n) * scale ** 6n, -729n * J);

  // Each record contains the numerator and denominator of x, then those of y.
  for (const [x, u, y, v] of points) {
    const cubic = x ** 3n + a2 * x * x * u + a4 * x * u * u + a6 * u ** 3n;
    assert.equal(y * y * u ** 3n, cubic * v * v);
    assert.equal(gcd(x, u), 1n);
    assert.equal(gcd(y, v), 1n);
  }
  const rows = [];
  for (const [p, root, expected] of evaluations) {
    const mod = n => (n % p + p) % p;
    const cubic = x => mod(x ** 3n + a2 * x * x + a4 * x + a6);
    const derivative = x => mod(3n * x * x + 2n * a2 * x + a4);
    const roots = [];
    for (let x = 0n; x < p; x++) {
      if (cubic(x) === 0n) {
        assert.notEqual(derivative(x), 0n);
        roots.push(x);
      }
    }
    assert(roots.includes(root));
    if (p === 5n) assert.deepEqual(roots, [root]);
    const bits = points.map(([x, denom]) => {
      if (mod(denom) === 0n) return 0;
      const diff = mod(x - root * denom);
      const value = diff === 0n ? derivative(root) : mod(diff * denom);
      const symbol = mod(value ** ((p - 1n) / 2n));
      assert(symbol === 1n || symbol === p - 1n);
      return Number(symbol !== 1n);
    });
    assert.equal(bits.join(''), expected);
    rows.push(bits);
  }
  for (let mask = 1; mask < 2 ** points.length; mask++) {
    assert(rows.some(row => row.reduce((s, bit, i) => s ^ (bit & (mask >> i)), 0) === 1));
  }
  console.log(`The parameter Jacobian has at least ${points.length - 1} independent rational points.`);
}

certifyParameterRank(forms, 29448n, 0n, -274700407527963014949113842546050n,
  1752414923011424703437527184708376332725862745667n, [
    [9573267796394027n, 1n, 0n, 1n],
    [9699921302747963n, 1n, 22212034222019701840308n, 1n],
    [502856976651622741133126001623n, 52726608393481n,
      2056029208719020171104182479395162589932542n, 382864196067059126629n],
    [1947572173962782913674208143740697n, 203851417434850084n,
      227247640505803372906948038387664467350470990221n, 92038727020827937994222552n],
  ], [[5n, 2n, '1000'], [17n, 16n, '0011'], [37n, 20n, '0101'], [41n, 30n, '0100']]);

const alternateDirections = [[1153n, 2617n], [313n, 769n]];
const alternateForms = alternateDirections.map(([s, t]) => chordDiscriminant(s, t));
certifyParameterRank(alternateForms, 1215648n, 1n, -8999568266894284413764796725408n,
  10391551655769513409547269375961283036103808820n, [
    [1733030011041490n, 1n, 0n, 1n],
    [431937030989647n, 1n, 81147342389823858310074n, 1n],
    [1743438706556491n, 1n, 821490407736767850312n, 1n],
    [2685754795991842n, 1n, 74793156224386179171456n, 1n],
    [14399225711875989505171n, 8404201n, 32685191786903164496662674447252n, 24363778699n],
    [141861756923977699295659n, 83631025n, 1962078494196231208022238307878948n, 764805723625n],
    [555017469439445559473122n, 320087881n, 683174373586105401197880332662656n, 5726692278971n],
  ], [[5n, 0n, '1101001'], [11n, 4n, '0011011'], [13n, 5n, '0001001'],
    [17n, 0n, '1100110'], [23n, 2n, '1000110'], [41n, 24n, '0100010'], [43n, 15n, '1001000']]);
const alternateSeed = [42662376973n, -40478042125n, 1608n];
assert.equal(gcd(alternateSeed[0], alternateSeed[1]), 1n);
assert.equal(alternateSeed[0] ** 3n + alternateSeed[1] ** 3n, positiveCore * alternateSeed[2] ** 3n);
for (const [i, [p, q]] of [
  [positiveChords[0], negate(positiveChords[2])],
  [positiveChords[3], negate(positiveChords[1])],
].entries()) {
  const [s, t] = alternateDirections[i];
  const [x, y, denom] = alternateSeed;
  assert.equal(t * p[0] + s * p[1], t * q[0] + s * q[1]);
  assert.equal((t * p[0] + s * p[1]) * denom, t * x + s * y);
  const disc = evaluateForm(alternateForms[i], x, y);
  assert.equal(integerSquareRoot(disc) ** 2n, disc);
}
assert.deepEqual(alternateForms.map(form => form.map(a => (a % 5n + 5n) % 5n)),
  [[0n, 3n, 0n], [1n, 2n, 3n]]);

// Seven inputs determine a binary sextic in this chart. The eighth tests positivity and gcds.
for (const t of [-3n, -2n, -1n, 0n, 1n, 2n, 3n, 10n]) {
  const t2 = t * t;
  const pairs = [
    [7n * t2 + 48n * t - 27n, 14n * t2 - 12n * t + 54n],
    [7n * t2 - 48n * t - 27n, 14n * t2 + 12n * t + 54n],
    [45n - 17n * t2, 20n * t2 + 36n],
  ];
  const value = 3087n * t2 ** 3n + 82215n * t2 ** 2n - 25515n * t2 + 137781n;
  for (const [a, b] of pairs) {
    assert.equal(a ** 3n + b ** 3n, value);
    if (t === 10n) assert.equal(gcd(a, b), 1n);
  }
  if (t === 10n) assert.equal(pairs.filter(([a, b]) => a > 0n && b > 0n).length, 2);
}
const rootsAtSeed = [2339135379054n, 975162360450n];
function residualEndpoints([x, y], i) {
  const [s, t] = directions[i];
  const f = s ** 3n - t ** 3n;
  const linear = 3n * (x * s * s + y * t * t);
  const discriminant = evaluateForm(forms[i], x, y);
  const root = integerSquareRoot(discriminant);
  assert.equal(root * root, discriminant);
  return [-root, root].map(signedRoot => {
    assert.equal((signedRoot - linear) % (2n * f), 0n);
    const z = (signedRoot - linear) / (2n * f);
    return [x + s * z, y - t * z, 1n];
  });
}
for (const i of directions.keys()) {
  assert.equal(evaluateForm(forms[i], thirdPoint[0], thirdPoint[1]), rootsAtSeed[i] ** 2n);
  const endpoints = residualEndpoints(thirdPoint, i).map(key);
  assert.deepEqual(new Set(endpoints), new Set(positiveChords.slice(2 * i, 2 * i + 2).map(key)));
}

const secondThirdPoint = [
  -9524666759060982104751204927373678696953828168744415327001550n,
  9661198775685992533055619482447300449945852278565569909028921n,
  1n,
];
const [secondX, secondY] = secondThirdPoint;
const secondValue = secondX ** 3n + secondY ** 3n;
assert.equal(gcd(secondX, secondY), 1n);
assert.equal(secondValue.toString().length, 182);
assert.equal(secondValue % (7n ** 3n), 0n);
assert.notEqual(secondValue % (7n ** 4n), 0n);
const secondPairs = new Set();
const secondChords = [];
for (const i of directions.keys()) {
  const [p, q] = residualEndpoints(secondThirdPoint, i);
  secondChords.push(q, p);
  for (const [u, v] of [p, q]) {
    assert(u > 0n && v > 0n);
    assert.equal(gcd(u, v), 1n);
    assert.equal(u ** 3n + v ** 3n, secondValue);
    secondPairs.add(key(u < v ? [u, v] : [v, u]));
  }
  assert.deepEqual(add(secondValue, p, q), negate(secondThirdPoint));
}
assert.equal(secondPairs.size, 4);
console.log('A second, 182-digit integer has four positive coprime pairs on the two specified chords.');
const otherFactors = [
  67n, 73n, 97n, 109n, 139n, 223n, 277n, 409n, 547n, 661n, 937n, 223921n,
  27119107n, 41669689n, 42609139n, 409078141n, 629329297n, 3277506577n,
  4305112621n, 30276695461n, 83469391261n, 645720988039n, 27120622807672189n,
  2901287212014722353n, 355179765869692351669n,
];
const secondOnCore = secondChords.map(([u, v]) => [u, v, 7n]);
checkFullFiber(secondValue / 343n, 7n, [[7n, 3], ...otherFactors.map(p => [p, 1])],
  [...secondOnCore, ...secondOnCore.map(negate)], 27, 216, 202700);

function checkParameterReduction(pencilForms, p, expected) {
  const reduce = n => (n % p + p) % p;
  const [[a, b, c], [d, e, f]] = pencilForms;
  for (const [u, v, w] of pencilForms) assert.notEqual(reduce(v * v - 4n * u * w), 0n);
  const resultant = (a * f - c * d) ** 2n - (a * e - b * d) * (b * f - c * e);
  assert.notEqual(reduce(resultant), 0n);
  const rootCounts = new Map();
  for (let z = 0n; z < p; z++) {
    const square = reduce(z * z);
    rootCounts.set(square, (rootCounts.get(square) ?? 0) + 1);
  }
  function pointsAbove(x, y) {
    return pencilForms.map(q => rootCounts.get(reduce(evaluateForm(q, x, y))) ?? 0)
      .reduce((u, v) => u * v, 1);
  }
  let count = pointsAbove(1n, 0n);
  for (let x = 0n; x < p; x++) count += pointsAbove(x, 1n);
  assert.equal(count, expected);
  console.log(`Two-chord cover: smooth at ${p}, with ${count} points over the residue field.`);
}
for (const [p, expected] of [[5n, 6], [23n, 16], [31n, 32], [61n, 70]]) {
  checkParameterReduction(forms, p, expected);
}
for (const [p, expected] of [[31n, 36], [37n, 42], [43n, 52]]) {
  checkParameterReduction(alternateForms, p, expected);
}

function certifyRankThree(n, chords, primes, expectedMatrix) {
  const matrix = primes.map(([p, generator]) => {
    assert.equal(n % p, 0n);
    assert.notEqual(n % (p * p), 0n);
    assert.equal((generator ** 3n) % p, 1n);
    assert.notEqual(generator % p, 1n);
    return chords.slice(0, 3).map(([u, v]) =>
      [1n, generator, generator * generator].findIndex(letter => (u + letter * v) % p === 0n));
  });
  assert.deepEqual(matrix, expectedMatrix);
  const [[a, b, c], [d, e, f], [g, h, i]] = matrix;
  const determinant = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g);
  assert.notEqual(determinant % 3, 0);
}
certifyRankThree(positiveCore, positiveChords, [[7n, 2n], [19n, 7n], [61n, 13n]],
  [[1, 2, 2], [2, 0, 2], [0, 1, 0]]);
certifyRankThree(secondValue, secondChords, [[67n, 29n], [73n, 8n], [97n, 35n]],
  [[0, 1, 0], [1, 1, 0], [1, 2, 1]]);

// Each row realizes a different combination of 3|N and 3|D.
for (const [n, a, b, c, e, expectedD] of [
  [1729n, 9n, 10n, 1n, 12n, 3n], [1729n, 9n, 10n, 12n, 1n, 26n],
  [443889n, 38n, 73n, 17n, 76n, 38n], [443889n, 38n, 73n, 76n, 17n, 39n],
]) {
  const g = gcd(c - a, b - e), s = (c - a) / g, t = (b - e) / g;
  const [, , d] = add(n, [a, b, 1n], [c, e, 1n]);
  assert.equal(d, expectedD);
  const f = s ** 3n - t ** 3n;
  const ramified = d % 3n === 0n && n % 3n !== 0n ? 3n : 1n;
  assert.equal(f < 0n ? -f : f, d * ramified * gcd(n, 3n * (a * e - b * c)));
}

// Frobenius certificate for the rank over the parameter function field, as in secants.md.
const mod31 = a => (a % 31 + 31) % 31;
function polynomialProduct(f, g) {
  const h = Array(f.length + g.length - 1).fill(0);
  for (const [i, a] of f.entries()) {
    for (const [j, b] of g.entries()) h[i + j] = mod31(h[i + j] + a * b);
  }
  return h;
}
function matrixDeterminant(matrix) {
  if (matrix.length === 0) return 1;
  let result = 0;
  for (const [column, entry] of matrix[0].entries()) {
    const minor = matrix.slice(1).map(row => row.filter((_, j) => j !== column));
    result += (-1) ** column * entry * matrixDeterminant(minor);
  }
  return mod31(result);
}
const affineForms = forms.map(form => [...form].reverse().map(a => mod31(Number(a % 31n))));
const rankForms = [...affineForms, polynomialProduct(...affineForms)];
const expectedPolynomials = [
  [[12, 1], [22, 25, 1]], [[26, 1], [11, 30, 1]], [[21, 22, 1], [23, 23, 9, 1]],
];
let extraMultiplicity = 0;
for (const [i, form] of rankForms.entries()) {
  for (const k of [1, 2]) {
    let polynomial = [1];
    for (let j = 0; j < 15; j++) polynomial = polynomialProduct(polynomial, form);
    for (let j = 0; j < 10 * k; j++) polynomial = polynomialProduct(polynomial, [1, 0, 0, 1]);
    const size = (polynomial.length - 1) / 30 - 1;
    const matrix = Array.from({length: size}, (_, row) =>
      Array.from({length: size}, (_, col) => polynomial[31 * (col + 1) - (row + 1)] ?? 0));
    const expected = expectedPolynomials[i][k - 1];
    assert.equal(expected.length, size + 1);
    for (let x = 0; x <= size; x++) {
      const shifted = matrix.map((row, j) => row.map((a, l) => mod31((j === l ? x : 0) - a)));
      assert.equal(matrixDeterminant(shifted), mod31(expected.reduce((v, a, j) => v + a * x ** j, 0)));
    }
    if (mod31(expected.reduce((v, a, j) => v + a * (-4) ** j, 0)) === 0) {
      const derivative = expected.slice(1).reduce((v, a, j) => v + (j + 1) * a * (-4) ** j, 0);
      assert.notEqual(mod31(derivative), 0);
      extraMultiplicity++;
    }
  }
}
let fermatCount = 3; // Three points at infinity over F_31.
for (let x = 0; x < 31; x++) {
  for (let y = 0; y < 31; y++) if (mod31(x ** 3 + y ** 3 - 1) === 0) fermatCount++;
}
assert.equal(fermatCount, 36);
assert.equal(extraMultiplicity, 2);
console.log('All six Frobenius matrices passed; the root -4 has total multiplicity three.');

// Seven evaluations determine each of these polynomial identities of degree at most six.
for (let t = 2n; t <= 8n; t++) {
  const d = 63n * (3n*t*t - 3n*t + 1n) * (t*t + t + 1n) * (t*t - 3n*t + 3n);
  const p = [6n*t*t - 4n*t + 4n, -3n*t*t - 5n*t + 5n, 1n];
  const q = [4n*t*t - 4n*t + 6n, 5n*t*t - 5n*t - 3n, 1n];
  const third = [6n*t*t - 8n*t + 6n, -3n*t*t + 11n*t - 3n, 1n];
  for (const point of [p, q, third]) {
    checkPoint(d, point);
    assert.equal(4n * point[0] + point[1], 21n * (t*t - t + 1n));
  }
  assert.deepEqual(negate(add(d, p, q)), third);
}
console.log('The three sections on the 1729 surface satisfy the cubic and chord identities.');

for (const [t, index, digits] of [[10n, 3, 9], [100n, 6, 71], [1000n, 13, 506], [10000n, 27, 2914]]) {
  const d = 3n*t*t - 3n*t + 1n;
  const generator = [t, 1n - t, 1n];
  let point = origin;
  for (let j = 1; j <= index; j++) {
    point = add(d, point, generator);
    assert.equal(point[0] > 0n && point[1] > 0n, j === index);
  }
  assert.equal(point[2].toString().length, digits);
}
console.log('All four first-positive indices and denominator digit counts passed.');

// The value at t=4 contains a cube factor. Check denominator levels on both models.
const consecutiveGenerator = multiples(189n, [4n, 5n, 1n], 32);
const reducedGenerator = multiples(7n, [4n, 5n, 3n], 32);
let consecutiveSigns = '';
for (let i = 1; i <= 32; i++) {
  const [u, v, w] = consecutiveGenerator.get(i);
  const q = reducedGenerator.get(i)[2];
  assert.equal(w, q / gcd(q, 3n));
  consecutiveSigns += u > 0n && v > 0n ? '1' : '0';
  for (let j = 1; j <= i; j++) {
    const g = Number(gcd(BigInt(i), BigInt(j)));
    assert.equal(gcd(w, consecutiveGenerator.get(j)[2]), consecutiveGenerator.get(g)[2]);
  }
}
assert.equal(consecutiveSigns, '10101000000001010101010100000000');
console.log('The 32 consecutive-cube multiples passed on the original and cube-free models.');

// A geometric progression in a+b gives a collision for four points.
const progression = [
  [19500504862877823064367632525014025823113n, 10363426315545708164589314236589978719927n],
  [20301029933272703873294927969702923132834n, 5448992358327177645550602656373999151726n],
  [20426574526274834993650042913441264152108n, 1776250816992409785354521759043429042232n],
];
const progressionN = progression[0][0] ** 3n + progression[0][1] ** 3n;
assert.equal(progressionN.toString().length, 121);
assert.equal(progression.flat().reduce(gcd), 1n);
assert.deepEqual(progression.map(([a, b]) => gcd(a, b)), [1n, 182n, 196n]);
for (const [i, [a, b]] of progression.entries()) {
  assert(a > b && b > 0n);
  assert.equal(a ** 3n + b ** 3n, progressionN);
  if (i > 0) assert.equal(196n * (a + b), 169n * (progression[i-1][0] + progression[i-1][1]));
}
{
  const p6 = 14n ** 6n, q6 = 13n ** 6n, core = 100101n;
  const x = -16775193541999861063755956244n, y = 16783527020298662779097772175284183036000300n;
  const scale = integerSquareRoot(222844740155506921n);
  assert.equal(scale ** 2n, 222844740155506921n);
  assert.equal(scale ** 3n, 105197054961136131871790219n);
  assert.equal(3n * (p6 - q6), 81n * core);
  assert.equal(y * y, x * (x - core * p6 * scale ** 2n) * (x + core * q6 * scale ** 2n));
  assert.notEqual(9n * x % (scale ** 2n), 0n);
  // Translate to the largest root and take the square root in the doubling formula.
  const rootNumerator = 9n * ((x - core * p6 * scale ** 2n) ** 2n
    - core ** 2n * p6 * (p6 + q6) * scale ** 4n);
  const rootDenominator = 6n * p6 * y * scale;
  const [a, b] = progression[0];
  assert.equal(((a + b) * rootNumerator) ** 2n, ((a - b) * rootDenominator) ** 2n);

  const secondX = -78281823947189670444n, secondY = 148379119902688375776935894580n;
  const secondScale = integerSquareRoot(164891281n);
  assert.equal(secondScale ** 2n, 164891281n);
  assert.equal(secondScale ** 3n, 2117368939321n);
  assert.equal(secondY ** 2n, secondX * (secondX - core * p6 * secondScale ** 2n)
    * (secondX + core * q6 * secondScale ** 2n));
  const descentClasses = [
    [-1n, -core], [core, p6 + q6],
    [x, x - core * p6 * scale ** 2n],
    [secondX, secondX - core * p6 * secondScale ** 2n],
  ];
  function valuationParity(value, prime) {
    assert.notEqual(value, 0n);
    let parity = 0;
    while (value % prime === 0n) {
      value /= prime;
      parity ^= 1;
    }
    return parity;
  }
  const columns = descentClasses.map(([u, v]) => [
    valuationParity(u, 7n), valuationParity(v, 73n), valuationParity(v, 349n), Number(u < 0n),
  ]);
  assert.deepEqual(columns, [[0,0,0,1], [0,1,1,0], [0,0,1,1], [1,0,0,1]]);
  for (let mask = 1; mask < 16; ++mask) {
    assert(columns[0].some((_, row) =>
      columns.reduce((bit, column, j) => bit ^ ((mask >> j & 1) * column[row]), 0) === 1));
  }
}

function sumAndEisensteinProduct(n, points) {
  let sum = origin, real = 1n, imaginary = 0n, denominator = 1n;
  for (const p of points) {
    const [a, b] = p, s = a + b, difference = b - a;
    sum = add(n, sum, p);
    [real, imaginary] = [real * s - 3n * imaginary * difference, imaginary * s + real * difference];
    denominator *= 2n * s;
  }
  const factor = gcd(denominator, gcd(real, imaginary));
  return key([...sum, real/factor, imaginary/factor, denominator/factor]);
}
const progressionPoints = progression.flatMap(([a, b]) => [[a, b, 1n], [b, a, 1n]]);
const tripleSignatures = new Set();
for (let i = 0; i < progressionPoints.length; ++i) {
  for (let j = i; j < progressionPoints.length; ++j) {
    for (let k = j; k < progressionPoints.length; ++k) {
      const points = [progressionPoints[i], progressionPoints[j], progressionPoints[k]];
      tripleSignatures.add(sumAndEisensteinProduct(progressionN, points));
    }
  }
}
assert.equal(tripleSignatures.size, 56);
const [p0, neg0, p1, neg1, p2, neg2] = progressionPoints;
assert.equal(sumAndEisensteinProduct(progressionN, [p0, neg0, p2, neg2]),
  sumAndEisensteinProduct(progressionN, [p1, neg1, p1, neg1]));
console.log('The 121-digit geometric progression, 56 distinct triple signatures and quadruple collision passed.');

// Enclose the odd-index Euler product by rounding outwards after each operation.
const productLimit = 100000;
const productScale = 10n ** 22n;
const composite = new Uint8Array(productLimit + 1);
let oddLower = productScale / 2n;
let oddUpper = oddLower;
for (let p = 2; p <= productLimit; p++) {
  if (composite[p]) continue;
  for (let multiple = p*p; multiple <= productLimit; multiple += p) composite[multiple] = 1;
  if (p === 2) continue;
  const prime = BigInt(p);
  const root = integerSquareRoot(productScale ** 2n * (prime ** 2n - 1n));
  const numerator = prime * productScale ** 2n;
  const ratioLower = numerator / (root + 1n);
  const ratioUpper = (numerator + root - 1n) / root;
  const termLower = productScale + (ratioLower - productScale) / prime;
  const termUpper = productScale + (ratioUpper - productScale + prime - 1n) / prime;
  oddLower = oddLower * termLower / productScale;
  oddUpper = (oddUpper * termUpper + productScale - 1n) / productScale;
}
const limitSquared = BigInt(productLimit) ** 2n;
oddUpper += (oddUpper + limitSquared - 1n) / limitSquared;
const decimalScale = 10n ** 10n;
assert(18495356672n ** 3n * productScale ** 2n < 24n * oddLower ** 2n * decimalScale ** 3n);
assert(24n * oddUpper ** 2n * decimalScale ** 3n < 18495356675n ** 3n * productScale ** 2n);
console.log('The consecutive-cube lower-budget constant lies in (1.8495356672, 1.8495356675).');
