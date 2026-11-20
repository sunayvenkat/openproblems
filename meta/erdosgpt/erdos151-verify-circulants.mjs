// Independent integer verification, without a maximal-clique library or optimizer.
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync } from 'node:fs';

function cliqueFree(n, jumps, vertices) {
  const adj = Array.from({ length: n }, (_, v) => jumps.reduce(
    (mask, d) => mask | (1n << BigInt((v+d) % n)), 0n));
  const all = (1n << BigInt(n)) - 1n;
  function visit(next, size, common) {
    if (size >= 2 && common === 0n) return false;
    for (let i = next; i < vertices.length; i++) {
      const v = vertices[i], bit = 1n << BigInt(v);
      if ((common & bit) && !visit(i+1, size+1, common & adj[v])) return false;
    }
    return true;
  }
  return visit(0, 0, all);
}
assert(cliqueFree(3, [1,2], [0,1]));
assert(!cliqueFree(3, [1,2], [0,1,2]));
assert(cliqueFree(5, [1,4], [0,2]));
assert(!cliqueFree(5, [1,4], [0,1]));

const data = JSON.parse(readFileSync('erdos151-circulant-42.json', 'utf8'));
assert.equal(data.n, 42);
const records = new Map();
for (const record of data.records) {
  assert(record.witness && new Set(record.witness).size >= 10);
  assert(record.witness.every(v => Number.isInteger(v) && v >= 0 && v < 42));
  assert(cliqueFree(42, record.connections, record.witness));
  const key = record.connections.join(',');
  assert(!records.has(key));
  records.set(key, record);
}
function gcd(a, b) { while (b) [a,b] = [b,a%b]; return a; }
const units = Array.from({length:41}, (_, i) => i+1).filter(i => gcd(i,42) === 1);
function compare(a,b) {
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] - b[i];
  return 0;
}
let rawGraphs = 0;
function enumerate(selected, start) {
  for (const halfTurn of [false, true]) {
    const jumps = [...selected, ...selected.map(i => 42-i), ...(halfTurn ? [21] : [])];
    const images = units.map(u => jumps.map(d => u*d%42).sort((a,b) => a-b));
    images.sort(compare);
    assert(records.has(images[0].join(',')));
    rawGraphs++;
  }
  if (selected.length < 4) for (let i = start; i < 21; i++)
    enumerate([...selected,i], i+1);
}
enumerate([],1);
assert.equal(rawGraphs, 12392);
assert.equal(records.size, 2220);
const output = { rawGraphs, representatives: records.size,
  result: 'Every saved 10-set is clique-free; every graph in the specified finite family is represented.',
  method: 'For each witness, enumerate every clique it contains and verify a common neighbor exists outside that clique, using integer bit masks. Independently enumerate every jump set in the declared family.',
  scope: 'Finite exact verification only; no assertion for other graphs or the full Erdős 151 conjecture.' };
writeFileSync('erdos151-circulant-42-verification.json', JSON.stringify(output,null,2)+'\n');
console.log(JSON.stringify(output));
