function H(x) {
  if (x <= 0 || x >= 1) return 0;
  return -x * Math.log(x) - (1 - x) * Math.log(1 - x);
}

function K(s) {
  if (s <= 0) return 0;
  if (s >= 1) return Infinity;
  const A = (1 / Math.sqrt(1 - s * s) - 1) / 2;
  return (1 + A) * Math.log(1 + A) - A * Math.log(A);
}

function evalKernel(v, alpha, t) {
  const b = (Math.sqrt(t) + Math.sqrt(2 * (1 - t))) / Math.sqrt(3);
  const p = alpha + (1 - alpha) * v;
  const p0 = (1 - alpha) * v;
  const G = 3 * v * p * t;
  const rho = v * p * (1 - b * b);
  const E = v * p * b * b + (1 - v) * p0;
  const F = 1 - v;
  const U = v * b * Math.sqrt(p * (1 - p)) + (1 - v) * Math.sqrt(p0 * (1 - p0));
  const delta = 0.5 * (E + F - Math.sqrt((E - F) * (E - F) + 4 * U * U));
  let J = Math.log(4);
  if (rho + delta < 0.5 && rho >= 0 && delta >= 0 && rho < 1) {
    const j2 = H(rho) + (1 - rho) * H(delta / (1 - rho)) + rho * Math.log(2);
    if (j2 < J) J = j2;
  }
  return { G, J, rho, delta };
}

function exactMinZ(x, v, theta, G, g) {
  const m = theta * (1 - x);
  const A = x * g + m * G;
  const B = x + m * v;
  const C = 1 - x - m;
  return (2 * A) / (B + Math.sqrt(B * B + C * A));
}

function rateAt(x, v, theta, alpha, t, c, s) {
  const { G, J } = evalKernel(v, alpha, t);
  const g = 1 + c + 2 * Math.sqrt(2 * c * (1 - c));
  const Z = exactMinZ(x, v, theta, G, g);
  const coreTerm = Math.max(0, Math.log((2 * (1 - s)) / Z)) + 2 * K(s) + H(c) + c * Math.log(2);
  return x * coreTerm + (theta * (1 - x) * J) / 3;
}

function optimizeParams(x, v, theta) {
  let best = [0.218, 0.78, 0.008, 0.16];
  let bestVal = rateAt(x, v, theta, ...best);
  // First try a modest grid
  for (const alpha of [0.06, 0.14, 0.22, 0.30, 0.40]) {
    for (const t of [0.68, 0.78, 0.86]) {
      for (const c of [0.003, 0.008, 0.016]) {
        for (const s of [0.08, 0.16, 0.26]) {
          const val = rateAt(x, v, theta, alpha, t, c, s);
          if (val < bestVal) { bestVal = val; best = [alpha, t, c, s]; }
        }
      }
    }
  }
  // Coordinate refinement
  const steps = [0.04, 0.015, 0.004, 0.001];
  for (const step of steps) {
    for (let iter = 0; iter < 3; iter++) {
      for (let d = 0; d < 4; d++) {
        for (const dir of [-1, 1]) {
          const cand = [...best];
          cand[d] += dir * (d === 2 ? step * 0.2 : step);
          if (cand[0] <= 0.001 || cand[0] >= 0.99) continue;
          if (cand[1] <= 0.34 || cand[1] >= 0.995) continue;
          if (cand[2] <= 0.0001 || cand[2] >= 0.45) continue;
          if (cand[3] <= 0.001 || cand[3] >= 0.95) continue;
          const val = rateAt(x, v, theta, ...cand);
          if (val < bestVal) { bestVal = val; best = cand; }
        }
      }
    }
  }
  return { bestVal, best };
}

let globalWorst = 0;
let worstPt = null;
for (let ix = 1; ix <= 60; ix++) {
  const x = 0.08 + (ix / 60) * 0.26;
  const smallCore = x * Math.log(1 + 1 / Math.sqrt(x));
  const trivialMask = ((1 - x) * Math.log(2)) / 3;
  const ceiling = Math.min(smallCore, trivialMask);
  if (ceiling <= globalWorst) continue;
  for (let iv = 1; iv <= 39; iv++) {
    const v = 0.05 + (iv / 40) * 0.90;
    for (let it = 1; it <= 30; it++) {
      const theta = it / 30;
      const maskBound = (theta * (1 - x) * H(v)) / 3;
      if (maskBound <= globalWorst) continue;
      const { bestVal, best } = optimizeParams(x, v, theta);
      const effective = Math.min(ceiling, maskBound, bestVal);
      if (effective > globalWorst) {
        globalWorst = effective;
        worstPt = { x, v, theta, maskBound, bestVal, best };
      }
    }
  }
}
console.log('1a. Per-box optimized Pointwise Estimate B:', globalWorst.toFixed(6), 'at', worstPt);

// Also test with SINGLE global parameter tuple + optimal w_0!
function worstForGlobalParams(alpha, t, c, s) {
  let worst = 0, wpt = null;
  for (let ix = 1; ix <= 50; ix++) {
    const x = 0.08 + (ix / 50) * 0.26;
    const ceiling = Math.min(x * Math.log(1 + 1 / Math.sqrt(x)), ((1 - x) * Math.log(2)) / 3);
    for (let iv = 1; iv <= 39; iv++) {
      const v = 0.05 + (iv / 40) * 0.90;
      for (let it = 1; it <= 25; it++) {
        const theta = it / 25;
        const maskBound = (theta * (1 - x) * H(v)) / 3;
        const r = rateAt(x, v, theta, alpha, t, c, s);
        const eff = Math.min(ceiling, maskBound, r);
        if (eff > worst) { worst = eff; wpt = { x, v, theta, maskBound, r }; }
      }
    }
  }
  return { worst, wpt };
}
console.log('1b. Old fixed params (0.218, 0.78, 0.008, s=0.16) + exact w0:', worstForGlobalParams(0.218, 0.78, 0.008, 0.16));

// Also check with 2 regimes (or 3 regimes)!
// Wait: what is the global worst WITHOUT s fixed (optimizing s per box, single (alpha, t, c))?
let singleTupleBest = Infinity, bestTuple = null;
for (const alpha of [0.16, 0.20, 0.24, 0.28]) {
  for (const t of [0.74, 0.78, 0.82]) {
    for (const c of [0.004, 0.008, 0.012]) {
      let worst = 0;
      for (let ix = 1; ix <= 40; ix++) {
        const x = 0.09 + (ix / 40) * 0.24;
        const ceiling = Math.min(x * Math.log(1 + 1 / Math.sqrt(x)), ((1 - x) * Math.log(2)) / 3);
        for (let iv = 1; iv <= 30; iv++) {
          const v = 0.05 + (iv / 31) * 0.90;
          for (let it = 1; it <= 20; it++) {
            const theta = it / 20;
            const maskBound = (theta * (1 - x) * H(v)) / 3;
            if (maskBound <= worst) continue;
            let bestS = ceiling;
            for (const s of [0.08, 0.14, 0.20, 0.28]) {
              const r = rateAt(x, v, theta, alpha, t, c, s);
              if (r < bestS) bestS = r;
            }
            const eff = Math.min(ceiling, maskBound, bestS);
            if (eff > worst) worst = eff;
          }
        }
      }
      if (worst < singleTupleBest) { singleTupleBest = worst; bestTuple = { alpha, t, c }; }
    }
  }
}
console.log('1c. Single (alpha, t, c) + per-box s + exact w0:', singleTupleBest.toFixed(6), bestTuple);

// 2. Mixed (2, 6) Weighted LP1 for N = D M^2
console.log('---');
for (const rho of [0, 0.1, 0.2, 1 / 3, 0.45, 0.5]) {
  let best = Infinity;
  let bestPair = null;
  for (let i1 = 0; i1 <= 200; i1++) {
    const beta1 = (i1 / 200) * 0.5;
    const lhs1 = 6 * rho * Math.sqrt(beta1 * (1 - beta1));
    for (let i2 = 0; i2 <= 400; i2++) {
      const beta2 = (i2 / 400) * 0.5;
      const lhs2 = (1 - rho) * (4 * beta2 + 2 * Math.sqrt(5 * beta2 * (1 - beta2)));
      if (lhs1 + lhs2 > 1 - 2 * rho + 1e-9) {
        const ent = rho * H(beta1) + (1 - rho) * (H(beta2) + beta2 * Math.log(5));
        if (ent < best) { best = ent; bestPair = { beta1, beta2, ent }; }
      }
    }
  }
  console.log(`2. rho=r=${rho.toFixed(3)} -> mixed c_{2,6} = ${best.toFixed(7)}, best=`, bestPair);
}
