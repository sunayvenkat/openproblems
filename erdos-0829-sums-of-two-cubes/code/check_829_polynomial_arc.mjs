import assert from 'node:assert/strict';

// Integral of the divisor-closed optimization over angle and price in rank two.
// Integer lower/upper Riemann contributions are rounded only after exact integration.
const scale = 10n ** 12n;

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

function jordanWeights(cutoff) {
  const weights = [0];
  for (let j = 1; j <= cutoff; j++) {
    let weight = j * j;
    for (let i = 1; i < j; i++) if (j % i === 0) weight -= weights[i];
    weights.push(weight);
  }
  return weights;
}

function downsets(weights) {
  const masks = [0];
  const costs = [0];
  for (let j = 1; j < weights.length; j++) {
    let required = 0;
    for (let i = 1; i < j; i++) if (j % i === 0) required |= 1 << (i - 1);
    const previous = masks.length;
    for (let i = 0; i < previous; i++) {
      if ((masks[i] & required) !== required) continue;
      masks.push(masks[i] | (1 << (j - 1)));
      costs.push(costs[i] + weights[j]);
    }
  }
  return { masks, costs };
}

function angleBoundaries(cutoff) {
  const fractions = new Map([['0/1', [0, 1]], ['1/2', [1, 2]]]);
  for (let j = 1; j <= cutoff; j++) {
    for (let k = 1; 2 * k < 3 * j; k++) {
      if (k % 3 === 0) continue;
      const d = gcd(k, 3 * j);
      const pair = [k / d, 3 * j / d];
      fractions.set(pair.join('/'), pair);
    }
  }
  return [...fractions.values()].sort(([a,b],[c,d]) => a * d - b * c);
}

const popcount = new Uint8Array(1 << 13);
for (let i = 1; i < popcount.length; i++) popcount[i] = 1 + popcount[i & (i - 1)];

function certify(cutoff) {
  assert(cutoff >= 1 && cutoff <= 26);
  const weights = jordanWeights(cutoff);
  const { masks, costs } = downsets(weights);
  const boundaries = angleBoundaries(cutoff);
  let lower = 0n;
  let upper = 0n;
  for (let t = 1; t < boundaries.length; t++) {
    const [l, d] = boundaries[t - 1];
    const [h, e] = boundaries[t];
    const num = l * e + h * d, den = 2 * d * e;
    let active = 0;
    for (let j = 1; j <= cutoff; j++) {
      const x = 3 * ((j * num) % den);
      if (den < x && x < 2 * den) active |= 1 << (j - 1);
    }
    const minCost = Array(cutoff + 1).fill(Infinity);
    for (let i = 0; i < masks.length; i++) {
      const observed = masks[i] & active;
      const gain = popcount[observed & 8191] + popcount[observed >>> 13];
      minCost[gain] = Math.min(minCost[gain], costs[i]);
    }
    const finite = minCost.filter(Number.isFinite);
    assert.equal(finite.length, 1 + popcount[active & 8191] + popcount[active >>> 13]);
    for (let b = 1; b < finite.length; b++) {
      assert(finite[b] > finite[b - 1]);
      let loN = 0, loD = 1, hiN = 1, hiD = 1;
      for (let i = 0; i < b; i++) {
        if ((b - i) * hiD < hiN * (finite[b] - finite[i]))
          [hiN, hiD] = [b - i, finite[b] - finite[i]];
      }
      for (let i = b + 1; i < finite.length; i++) {
        if ((i - b) * loD > loN * (finite[i] - finite[b]))
          [loN, loD] = [i - b, finite[i] - finite[b]];
      }
      if (hiN * loD <= loN * hiD) continue;
      const x = BigInt(hiN * loD), y = BigInt(loN * hiD), z = BigInt(hiD * loD);
      // Integral of b - price * cost, times both reflected angular intervals.
      const areaN = (x - y) * (2n * BigInt(b) * z - BigInt(finite[b]) * (x + y))
                    * BigInt(h * d - l * e);
      const areaD = z * z * BigInt(d * e);
      assert(areaN > 0n);
      lower += scale * areaN / areaD;
      upper += (scale * areaN + areaD - 1n) / areaD;
    }
  }
  return { lower, upper, intervals: boundaries.length - 1, subsets: masks.length };
}

const unit = certify(1);
assert(unit.lower * 6n <= scale && scale <= unit.upper * 6n);
const cutoff = 26;
const result = certify(cutoff);
console.log('Angle intervals on the half-circle:', result.intervals, 'divisor-closed sets:', result.subsets);
console.log('Certified finite integral bounds, scaled by 10^12:', result.lower.toString(), result.upper.toString());

// Integrating each remaining possible gain separately adds at most ζ(2)/(6K).
const lo = Number(result.lower) / Number(scale);
const hi = Number(result.upper) / Number(scale) + 1.645 / (6 * cutoff);
console.log('Positive constant interval:', 4 * Math.sqrt(Math.sqrt(3) * lo / Math.PI),
  4 * Math.sqrt(Math.sqrt(3) * hi / Math.PI));
