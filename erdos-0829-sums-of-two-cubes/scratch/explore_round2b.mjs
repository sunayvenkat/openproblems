function H(x) {
  if (x <= 0 || x >= 1) return 0;
  return -x * Math.log(x) - (1 - x) * Math.log(1 - x);
}
function H3(a, b, c) {
  return -(a > 0 ? a * Math.log(a) : 0) - (b > 0 ? b * Math.log(b) : 0) - (c > 0 ? c * Math.log(c) : 0);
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

function rateAt(x, v, theta, u, alpha, t, c, s) {
  const { G, J } = evalKernel(v, alpha, t);
  const g = 1 + c + 2 * Math.sqrt(2 * c * (1 - c));
  const Z = exactMinZ(x, v, theta, G, g);
  const coreTerm = Math.max(0, Math.log((2 * (1 - s)) / Z)) + 2 * K(s) + H(c) + c * Math.log(2);
  return u * coreTerm + (theta * (1 - x) * J) / 3;
}

// 1. Inspect bottleneck of pointwise Estimate B
{
  const x = 0.283667, v = 0.4775, theta = 1;
  const { G, J, rho, delta } = evalKernel(v, 0.239, 0.8);
  const g = 1 + 0.008 + 2 * Math.sqrt(2 * 0.008 * 0.992);
  const Z = exactMinZ(x, v, theta, G, g);
  console.log('1. Bottleneck breakdown:', { G, J, rho, delta, g, Z, logTerm: Math.max(0, Math.log(2*(1-0.319)/Z)), twoKs: 2*K(0.319), coreEnt: H(0.008)+0.008*Math.log(2), uPart: x*(Math.max(0, Math.log(2*(1-0.319)/Z)) + 2*K(0.319) + H(0.008)+0.008*Math.log(2)), maskJ: theta*(1-x)*J/3 });
}

// 2. Check raw moment (target = 2/3) and weighted moment (target = 2/3 + 4x/3) from A product measure test eq (5)!
// Let's check exact expressions in Heights and denominator masks eq (5) + A product measure test lines 88-112!
// Let's read lines 191-355 of Heights and denominator masks.md ONLY if needed, wait: we ALREADY saw in A product measure test lines 90-98:
// Third exponent: (1-x)/3 + ((2x/3 - (1-x)*theta*v/3)_+) * (1 - u/x) + (b - 1.44)*F
// Wait: what are the FIRST two exponents in (5)? Let's read Heights lines 191-260 to be sure!
// Meanwhile, let's check B_proj(1/2) infimum and mixed (2,6) asymmetric bounds!

// 3. True infimum of B_proj(1/2) for Primitive fibers.md
let bestB = Infinity, bestParams = null;
for (let ib = 50; ib <= 250; ib++) {
  const beta = ib / 1000;
  for (let it = 0; it <= 30; it++) {
    const tau = it / 1000;
    for (let ig = 0; ig <= 40; ig++) {
      const gamma = ig / 1000;
      if (tau + gamma >= beta) continue;
      if (beta + gamma >= 1) continue;
      const lam = ((beta - 2 * tau) ** 2) / (2 * beta) + (Math.sqrt(2) * (beta - tau - gamma) * (1 - beta - gamma)) / Math.sqrt(beta * (1 - beta));
      if (lam > 0.5) {
        const B = H(beta) + beta * Math.log(2) - H3(tau, gamma, 1 - tau - gamma);
        if (B < bestB) { bestB = B; bestParams = { beta, tau, gamma, lam }; }
      }
    }
  }
}
console.log('3a. B_proj(1/2) on 1e-3 grid:', bestB.toFixed(8), bestParams, '-> /4 =', (bestB / 4).toFixed(8));

// Refine B_proj(1/2) around bestParams
{
  let b0 = bestParams.beta, t0 = bestParams.tau, g0 = bestParams.gamma;
  for (const step of [1e-3, 1e-4, 1e-5, 1e-6]) {
    for (let i = -10; i <= 10; i++) {
      for (let j = -10; j <= 10; j++) {
        for (let k = -10; k <= 10; k++) {
          const beta = b0 + i * step, tau = t0 + j * step, gamma = g0 + k * step;
          if (tau < 0 || gamma < 0 || tau + gamma >= beta || beta + gamma >= 1) continue;
          const lam = ((beta - 2 * tau) ** 2) / (2 * beta) + (Math.sqrt(2) * (beta - tau - gamma) * (1 - beta - gamma)) / Math.sqrt(beta * (1 - beta));
          if (lam > 0.5 + 1e-9) {
            const B = H(beta) + beta * Math.log(2) - H3(tau, gamma, 1 - tau - gamma);
            if (B < bestB) { bestB = B; bestParams = { beta, tau, gamma, lam }; }
          }
        }
      }
    }
    b0 = bestParams.beta; t0 = bestParams.tau; g0 = bestParams.gamma;
  }
  console.log('3b. Refined B_proj(1/2):', bestB.toFixed(10), bestParams, '-> /4 =', (bestB / 4).toFixed(10));
}

// 4. Test mixed (2, 6) LP1 worst-case over (rho, r) for r <= 1/3!
console.log('4. Mixed (2, 6) c_{2,6}(rho, r) table:');
for (const rho of [0.1, 0.2, 0.3, 0.5]) {
  let row = `rho=${rho}: `;
  for (const r of [0, 0.05, 0.1, 0.2, 1 / 3]) {
    let best = Infinity;
    for (let i1 = 0; i1 <= 100; i1++) {
      const beta1 = (i1 / 100) * 0.5;
      const lhs1 = 6 * r * Math.sqrt(beta1 * (1 - beta1));
      for (let i2 = 0; i2 <= 200; i2++) {
        const beta2 = (i2 / 200) * 0.5;
        const lhs2 = (1 - r) * (4 * beta2 + 2 * Math.sqrt(5 * beta2 * (1 - beta2)));
        if (lhs1 + lhs2 > 1 - 2 * r + 1e-9) {
          const ent = rho * H(beta1) + (1 - rho) * (H(beta2) + beta2 * Math.log(5));
          if (ent < best) best = ent;
        }
      }
    }
    row += `r=${r.toFixed(2)}:${best.toFixed(5)}  `;
  }
  console.log('  ', row);
}

// 5. Check Transporting shared prime powers eq (3) optimization
// From eq (2): Hbar >= (1 - 1/M) n^2 A / 2, b <= Hbar <= U + b, and sqrt(Hbar) - U/sqrt(Hbar) <= sqrt(2)*W/n + sqrt(L/M)
// Wait: let W = alpha * n^2 * sqrt(A). For any M >= M_min (or M >= 2), n >= 8:
// Old bound had alpha_old = 1/(6*sqrt(2)) = 0.11785, giving M <= 36 L / (n^2 A).
// Notice in proof of (3): sqrt(Hbar) >= sqrt((1-1/M)/2) n sqrt(A). For d>=3, U/A < 4.5, and at n>=8, (1-1/M)n^2/2 >= 16 (at M=2), so 1 - U/Hbar >= 1 - 4.5/16 = 23/32 > 2/3.
// WAIT! Why did it use 23/32 -> 2/3 and 2/3 * 1/sqrt(2)? Because sqrt((1-1/2)/2) = 1/2, (23/32)*(1/2) = 23/64 = 0.359375!
// Let's check exact maximum alpha such that for M > C * L/(n^2 A), inequality fails!
for (const n of [8, 12, 20, 100]) {
  // Suppose W <= alpha * n^2 * sqrt(A) and we ask for M <= C * L / (n^2 A)
  // Actually look at eq (2): Hbar >= (1 - 1/M) * n^2 * A / 2.
  // For M >= 2: LHS >= (1 - 4.5 / ((1-1/M)*n^2/2)) * sqrt((1-1/M)/2) * n * sqrt(A)
  // And RHS <= sqrt(2) * alpha * n * sqrt(A) + sqrt(L/M).
  // Wait: if M >= K * L / (n^2 A), then sqrt(L/M) <= (1/sqrt(K)) * n * sqrt(A)!
  // So we simply need sqrt(2)*alpha + 1/sqrt(K) <= LHS_coef(M, n)!!
  // Wait: at M >= 2, LHS_coef(2, 8) = (1 - 4.5/16) * 0.5 = 23/64 = 0.359375!
  // If we just take alpha = 1/5 = 0.20 (vs 1/(6 sqrt 2) = 0.11785): sqrt(2)*0.20 = 0.28284, leaving 0.07653 -> K = 171.
  // Even better: for M >= 10 (still O(1)!), LHS_coef(10, 8) = (1 - 4.5/28.8) * sqrt(0.45) = 0.84375 * 0.67082 = 0.5660!!
  const lhs2 = (1 - 4.5 / (0.25 * n * n)) * 0.5;
  const lhs10 = (1 - 4.5 / (0.45 * n * n)) * Math.sqrt(0.45);
  console.log(`5. n=${n}: LHS_coef(M>=2)=${lhs2.toFixed(5)}, LHS_coef(M>=10)=${lhs10.toFixed(5)} (old=1/3, max alpha_2=${(lhs2/Math.SQRT2).toFixed(5)}, max alpha_10=${(lhs10/Math.SQRT2).toFixed(5)} vs old=0.11785)`);
}
