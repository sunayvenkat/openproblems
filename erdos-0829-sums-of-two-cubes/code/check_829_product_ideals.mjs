import assert from 'node:assert/strict';

function gcd(a, b) {
  if (a < 0) a = -a;
  if (b < 0) b = -b;
  while (b) [a, b] = [b, a % b];
  return a;
}

// (x + y ω) / d in the fixed basis 1, ω.
function product([a, b], [c, d]) {
  const v = b - a;
  const w = d - c;
  const x = b * d - v * w;
  const y = b * w + v * d - v * w;
  const denominator = (a + b) * (c + d);
  const common = gcd(gcd(x, y), denominator);
  return [x / common, y / common, denominator / common];
}

function idealKey([x, y, denominator]) {
  const orbit = [];
  for (let i = 0; i < 3; i++) {
    orbit.push([x, y, denominator].join(','), [-x, -y, denominator].join(','));
    [x, y] = [-y, x - y];
  }
  return orbit.sort()[0];
}

function checkFiber(n, unsigned) {
  const points = unsigned.flatMap(([a, b]) => [[a, b], [b, a]]);
  let outsideThree = n;
  while (outsideThree % 3n === 0n) outsideThree /= 3n;
  const ideals = new Map();
  const elements = new Set();
  const graph = points.map(() => new Set());
  let edges = 0;
  for (const [i, [a, b]] of points.entries()) {
    assert.equal(a ** 3n + b ** 3n, n);
    assert.equal(gcd(a, b), 1n);
    for (let j = i; j < points.length; j++) {
      const [c, d] = points[j];
      const det = a * d - b * c;
      const direct = gcd(n, det);
      const reverse = gcd(n, a * c - b * d);
      assert.equal(direct * reverse * (a + b) * (c + d),
        n * gcd(a + b, c + d) ** 3n);
      const [x, y, q] = product([a, b], [c, d]);
      assert(!elements.has([x, y, q].join(',')));
      assert(!elements.has([-x, -y, q].join(',')));
      elements.add([x, y, q].join(','));
      const key = idealKey([x, y, q]);
      if (!ideals.has(key)) ideals.set(key, []);
      const hasNoAgreement = gcd(outsideThree, det) === 1n;
      ideals.get(key).push(hasNoAgreement);
      if (i !== j && hasNoAgreement) {
        graph[i].add(j);
        graph[j].add(i);
        edges++;
      }
    }
  }
  for (const agreements of ideals.values()) {
    if (agreements.length > 1) assert(agreements.every(Boolean));
  }
  if (n % 27n === 0n || [2n, 7n].includes(n % 9n)) {
    assert.equal(ideals.size, elements.size);
  }
  for (let i = 0; i < points.length; i++) {
    for (let j = 0; j < i; j++) {
      for (let k = 0; k < j; k++) {
        const common = [...graph[i]].filter(v => graph[j].has(v) && graph[k].has(v));
        assert(common.length < 3);
      }
    }
  }
  return { products: elements.size, ideals: ideals.size, edges };
}

const box = new Map();
for (let b = 2; b <= 1000; b++) {
  for (let a = 1; a < b; a++) {
    if (gcd(a, b) !== 1) continue;
    const n = a ** 3 + b ** 3;
    if (!box.has(n)) box.set(n, []);
    box.get(n).push([a, b]);
  }
}
let repeated = 0;
let testedProducts = 0;
for (const [n, pairs] of box) {
  if (pairs.length < 2) continue;
  const result = checkFiber(BigInt(n), pairs.map(pair => pair.map(BigInt)));
  repeated++;
  testedProducts += result.products;
}
console.log({ repeatedFibersInBox: repeated, testedProducts });
console.log('N=9', checkFiber(9n, [[1n, 2n]]));
console.log('N=1729', checkFiber(1729n, [[1n, 12n], [9n, 10n]]));
console.log('Four-pair example', checkFiber(2724248230569896697541n, [
  [10230894n, 11824693n], [8518752n, 12818077n],
  [3515718n, 13891669n], [13039368n, 7975069n],
]));
