import assert from 'node:assert/strict';

function factors(n) {
  const out = [];
  for (let p = 2; p * p <= n; p++) {
    if (n % p) continue;
    out.push(p);
    while (n % p === 0) n /= p;
  }
  if (n > 1) out.push(n);
  return out;
}

function sat(clauses, assignment = new Map()) {
  for (;;) {
    const rest = [];
    let forced = null;
    for (const clause of clauses) {
      if (clause.some(x => assignment.get(Math.abs(x)) === (x > 0))) continue;
      const pending = clause.filter(x => !assignment.has(Math.abs(x)));
      if (!pending.length) return null;
      if (pending.length === 1) forced = pending[0];
      rest.push(pending);
    }
    if (!rest.length) return assignment;
    clauses = rest;
    if (forced !== null) {
      assignment.set(Math.abs(forced), forced > 0);
      continue;
    }
    const choice = rest.reduce((a, b) => a.length < b.length ? a : b)[0];
    for (const value of [choice > 0, choice < 0]) {
      const trial = new Map(assignment).set(Math.abs(choice), value);
      const result = sat(clauses, trial);
      if (result) return result;
    }
    return null;
  }
}

assert.equal(sat([[2], [-2]]), null);
assert(sat([[2, 3], [-2], [-3, 5]]));

// Coordinates: r = n - a, s = n - z, inserted speeds m*r and l*s.
// Exploratory conditions for a proposed repair of a one-entry component.
// Their applicability to the full classification has not been proved here.
function pattern(a, z, m, l, factorTable) {
  const delta = a - z;
  const allowed = new Set();
  for (let c = 1; m * c < l + m; c++) {
    if (m * c <= l - m || l * delta % c) continue;
    const b = l * delta / c;
    if (a <= b && b < m * a && l * z <= b) allowed.add(b);
  }
  if (!allowed.size) return null;
  for (const witness of allowed) {
    const forbidden = new Set(factorTable[witness]);
    const clauses = [];
    function addRange(lo, hi, side) {
      for (let b = lo; b < hi; b++) {
        if (side && allowed.has(b)) continue;
        const fs = factorTable[b];
        if (fs.some(p => delta % p === 0 && !forbidden.has(p))) continue;
        const clause = [];
        let covered = false;
        for (const p of fs) {
          if (delta % p === 0) continue;
          if (forbidden.has(p)) {
            if (!side) covered = true;
          } else clause.push(side ? p : -p);
        }
        if (covered) continue;
        if (!clause.length) return false;
        clauses.push(clause);
      }
      return true;
    }
    if (!addRange(z, l * z, false) || !addRange(a, m * a, true)) continue;
    const solution = sat(clauses);
    if (solution) return { a, z, m, l, allowed: [...allowed], witness,
      primaryPrimes: [...solution].filter(([, v]) => v).map(([p]) => p),
      helperPrimes: [...new Set([...solution].filter(([, v]) => !v).map(([p]) => p)
        .concat([...forbidden].filter(p => delta % p !== 0)))],
      commonPrimes: factors(delta).filter(p => !forbidden.has(p)),
      forbidden: [...forbidden] };
  }
  return null;
}

const limit = Number(process.argv[2] || 120);
const multiplier = Number(process.argv[3] || 12);
const factorTable = Array.from({ length: limit * multiplier + 1 }, (_, i) => factors(i));
assert.deepEqual(factorTable[12], [2, 3]);
let cases = 0;
let found = 0;
for (let a = 3; a <= limit; a++) {
  for (let z = 2; z < a; z++) {
    for (let m = 2; m <= multiplier; m++) {
      for (let l = 2; l <= multiplier; l++) {
        if (m === l) continue;
        cases++;
        const result = pattern(a, z, m, l, factorTable);
        if (result) {
          console.log(JSON.stringify(result));
          found++;
          if (found >= 10) process.exit(0);
        }
      }
    }
  }
  if (a % 25 === 0) console.error(JSON.stringify({ a, cases, found }));
}
console.log(JSON.stringify({ complete: true, limit, multiplier, cases, found }));
