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
  return { G, J };
}

function exactMinZ(x, v, theta, G, g) {
  const m = theta * (1 - x);
  const A = x * g + m * G;
  const B = x + m * v;
  const C = 1 - x - m;
  return (2 * A) / (B + Math.sqrt(B * B + C * A));
}

function minF(x, v, theta, u) {
  const smallCore = u * Math.log(1 + 1 / Math.sqrt(x));
  const trivialMask = ((1 - x) * Math.log(2)) / 3;
  const maskBound = (theta * (1 - x) * H(v)) / 3;
  // Also eq (2) from Heights using y = theta * v (Wait: y = theta*v + (1-theta)*e? Careful! In Heights, y is unreflected shell weight q/m; in product measure q/m = theta*v + (1-theta)*e >= theta*v)
  let best = Math.min(smallCore, trivialMask, maskBound);
  // Check product kernel over a grid of (alpha, t, c, s)
  const alphas = [0.05, 0.12, 0.218, 0.30, 0.42];
  const ts = [0.60, 0.72, 0.78, 0.86, 0.94];
  const cs = [0.002, 0.008, 0.018, 0.035];
  const ss = [0.05, 0.12, 0.22, 0.34, 0.46];
  for (const alpha of alphas) {
    for (const t of ts) {
      const { G, J } = evalKernel(v, alpha, t);
      const maskJ = (theta * (1 - x) * J) / 3;
      if (maskJ >= best) continue;
      for (const c of cs) {
        const g = 1 + c + 2 * Math.sqrt(2 * c * (1 - c));
        const Z = exactMinZ(x, v, theta, G, g);
        const coreH = H(c) + c * Math.log(2);
        for (const s of ss) {
          const val = u * (Math.max(0, Math.log((2 * (1 - s)) / Z)) + 2 * K(s) + coreH) + maskJ;
          if (val < best) best = val;
        }
      }
    }
  }
  return best;
}

// Compute max b for raw moments (target = 2/3) and weighted moments (target = 2/3 + 4x/3)
const c0 = 2.885, sig = 0.666, h0 = 1.442; // valid since c0 < 2/log2 = 2.88539, sig < 2/3, h0 < 1/log2 = 1.442695

function maxMomentB(weighted) {
  let minAllowedB = Infinity;
  let bottleneck = null;
  for (let ix = 1; ix <= 40; ix++) {
    const x = ix / 41;
    const target = weighted ? 2 / 3 + (4 * x) / 3 : 2 / 3;
    for (let iu = 0; iu <= 20; iu++) {
      const u = (iu / 20) * x;
      for (let iv = 1; iv <= 19; iv++) {
        const v = iv / 20;
        for (let it = 1; it <= 12; it++) {
          const theta = it / 12;
          const F = minF(x, v, theta, u);
          if (F <= 1e-9) continue;
          const b1_max = (target - (x - u)) / F;
          const b2_max = c0 + (target - (2 / 3 - sig * u)) / F;
          const thirdBase = (1 - x) / 3 + Math.max(0, (2 * x) / 3 - ((1 - x) * theta * v) / 3) * (1 - u / x);
          const b3_max = h0 + (target - thirdBase) / F;
          const bPt = Math.max(b1_max, b2_max, b3_max);
          if (bPt < minAllowedB) {
            minAllowedB = bPt;
            bottleneck = { x, u, v, theta, F, b1_max, b2_max, b3_max };
          }
        }
      }
    }
  }
  return { minAllowedB, bottleneck };
}

console.log('Raw moment max b (old = 4.0):', maxMomentB(false));
console.log('Weighted M_k max b (old = 6.2 = 31/5):', maxMomentB(true));
