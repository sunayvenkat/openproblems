// Exact finite membership data for pattern discovery; no asymptotic conclusion.
import assert from 'node:assert/strict';
import { writeFileSync } from 'node:fs';

function membership(limit) {
  const marked = new Uint8Array(limit + 1);
  marked[0] = marked[1] = marked[2] = 1;
  const terms = new Uint32Array(limit);
  let count = 0, events = 0;
  for (let value = 1; value <= limit; value++) {
    if (!marked[value]) continue;
    let sum = value;
    for (let i = count - 1; i >= 0; i--) {
      sum += terms[i];
      if (sum > limit) break;
      marked[sum] = 1;
      events++;
    }
    terms[count++] = value;
  }
  return { marked, count, events };
}

function literal(limit) {
  const terms = [1, 2];
  const marked = new Uint8Array(limit + 1);
  marked[0] = marked[1] = marked[2] = 1;
  for (let value = 3; value <= limit; value++) {
    let lo = 0, sum = 0, found = false;
    for (let hi = 0; hi < terms.length; hi++) {
      sum += terms[hi];
      while (sum > value) sum -= terms[lo++];
      if (sum === value && hi > lo) { found = true; break; }
    }
    if (found) { terms.push(value); marked[value] = 1; }
  }
  return marked;
}

const test = membership(500).marked;
assert.deepEqual(test, literal(500));
assert.deepEqual([...test.keys()].filter(i => i && test[i]).slice(0, 20),
  [1,2,3,5,6,8,10,11,14,16,17,18,19,21,22,24,25,29,30,32]);
const limit = Number(process.argv[2] ?? 2000000);
assert(Number.isSafeInteger(limit) && limit >= 1024 && limit <= 100000000);
const started = Date.now();
const { marked, count, events } = membership(limit);
const holes = [], byV2 = [];
for (let n = 1; n <= limit; n++) if (!marked[n]) {
  holes.push(n);
  let odd = n, e = 0;
  while (odd % 2 === 0) { odd /= 2; e++; }
  byV2[e] ??= { valuation: e, count: 0, maximum: 0 };
  byV2[e].count++;
  byV2[e].maximum = n;
}
const sampleLength = 1024, kernelCounts = [], signatures = new Set();
for (let e = 0; 2**e * sampleLength <= limit; e++) {
  const step = 2**e;
  for (let r = 0; r < step; r++) {
    let signature = '';
    for (let j = 0; j < sampleLength; j++)
      signature += marked[step*j+r] ? '0' : '1';
    signatures.add(signature);
  }
  kernelCounts.push({ exponent: e, distinctFiniteSignatures: signatures.size });
}
assert.equal(count + holes.length, limit);
const output = { limit, count, events, byV2: byV2.filter(Boolean), kernelCounts,
  holes, seconds: (Date.now() - started)/1000,
  checks: 'Independent literal sliding-window greedy definition agrees through 500; exact published first 20 terms agree.',
  scope: 'Finite exact data only. Agreement of finite kernel signatures does not prove automaticity or density one.' };
writeFileSync(`erdos423-pattern-${limit}.json`, JSON.stringify(output, null, 2) + '\n');
console.log(JSON.stringify({ ...output, holes: { count: holes.length, first: holes.slice(0, 40), last: holes.slice(-20) } }));
