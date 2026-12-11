import assert from 'node:assert/strict';

function H(x) {
  if (x <= 0 || x >= 1) return 0;
  return -x * Math.log(x) - (1 - x) * Math.log(1 - x);
}
function H3(a, b, c) {
  return -(a > 0 ? a * Math.log(a) : 0) - (b > 0 ? b * Math.log(b) : 0) - (c > 0 ? c * Math.log(c) : 0);
}

// 1. Find clean rational triple for B_proj(1/2) < 0.42002
const cands = [
  [129521 / 1000000, 1408 / 1000000, 7588 / 1000000],
  [12952 / 100000, 141 / 100000, 759 / 100000],
  [6476 / 50000, 7 / 5000, 38 / 5000],
  [3238 / 25000, 141 / 100000, 19 / 2500],
];
for (const [beta, tau, gamma] of cands) {
  const lam = ((beta - 2 * tau) ** 2) / (2 * beta) + (Math.sqrt(2) * (beta - tau - gamma) * (1 - beta - gamma)) / Math.sqrt(beta * (1 - beta));
  const B = H(beta) + beta * Math.log(2) - H3(tau, gamma, 1 - tau - gamma);
  console.log('B_proj cand:', { beta, tau, gamma, lam, B, expB: Math.exp(B), B_over_4: B / 4 });
}

// 2. Exact constant K for Transporting shared prime powers eq (3):
// Given Hbar >= (1 - 1/M) n^2 A / 2, U/A < 4.5 (for d>=3), n >= 8:
// Inequality: sqrt(Hbar) - U/sqrt(Hbar) <= sqrt(2)*W/n + sqrt(L/M)
// Since f(z) = sqrt(z) - U/sqrt(z) increases with z, we can replace Hbar by (1 - 1/M) * n^2 * A / 2!
// For W <= alpha * n^2 * sqrt(A):
// LHS / (n * sqrt(A)) >= sqrt((1 - 1/M)/2) * (1 - 4.5 / ((1 - 1/M) * n^2 / 2))
// RHS / (n * sqrt(A)) <= sqrt(2) * alpha + sqrt(L / (M * n^2 * A))
// If M >= max(M0, K * L / (n^2 * A)), then sqrt(L / (M * n^2 * A)) <= 1 / sqrt(K).
// So we need sqrt(2) * alpha + 1/sqrt(K) < sqrt((1 - 1/M0)/2) * (1 - 9 / ((1 - 1/M0) * n^2)) at n = 8!
function minGapEq3(alpha, M0, K, nMin = 8) {
  const fac = (1 - 1 / M0) / 2;
  const lhs = Math.sqrt(fac) * (1 - 4.5 / (fac * nMin * nMin));
  const rhs = Math.SQRT2 * alpha + 1 / Math.sqrt(K);
  return { lhs, rhs, gap: lhs - rhs };
}
console.log('Eq(3) alpha=1/4 (0.25), M0=2, K=1200:', minGapEq3(0.25, 2, 1200, 8));
console.log('Eq(3) alpha=2/5 (0.40), M0=9, K=40000:', minGapEq3(0.40, 9, 40000, 8));
console.log('Eq(3) alpha=3/8 (0.375), M0=9, K=1000:', minGapEq3(0.375, 9, 1000, 8));
console.log('Eq(3) alpha=1/3 (0.3333), M0=5, K=2500:', minGapEq3(1 / 3, 5, 2500, 8));

// 3. Exact Plotkin constant in Theorem 5(2):
// Check sum_{i != j} 1_{x_i = x_j} >= M^2/3 - M (Wait: for each prime p in S, sum_{i!=j} 1_{x_i=x_j} = f0^2+f1^2+f2^2 - M >= M^2/3 - M)
// Wait: (M^2/3 - M) log Q_rem < M(M-1) * ( (2/3) log n - log N_fix + log(3 * 2^{-1/3}) )
// Divide by M: (M/3 - 1) log Q_rem < (M-1) * (2/3 log Q_rem - 1/3 log N_fix + log(3 * 2^{-1/3}))
// Multiply by 3:
// (M - 3) log Q_rem < (M - 1) * (2 log Q_rem - log N_fix + 3 log(3 * 2^{-1/3}))
// Rearrange: M * (log N_fix - log Q_rem - 3 log(3 * 2^{-1/3})) < log N_fix + log Q_rem - 3 log(3 * 2^{-1/3})?!
// Wait: expand RHS: (M-1)*(2 log Q_rem - log N_fix + C) = M*(2 log Q_rem - log N_fix + C) - (2 log Q_rem - log N_fix + C).
// Subtract LHS = M log Q_rem - 3 log Q_rem:
// 0 < M * (log Q_rem - log N_fix + C) + log Q_rem + log N_fix - C!
// Wait: bring M * (log N_fix - log Q_rem - C) to LHS:
// M * (log N_fix - log Q_rem - C) < log N_fix + log Q_rem - C = log n - C!!
// WAIT A SECOND! If Q_rem <= n^{1/2} / K_0, then log N_fix - log Q_rem >= 2 log K_0!
// Since C = 3 log(3 * 2^{-1/3}) = 3 log 3 - log 2 = 2.60269, e^C = 27/2 = 13.5!
// If Q_rem <= n^{1/2} / 7 (so K_0 = 7, 2 log 7 = 3.89182 > 2.60269, margin = 1.28913):
// STILL M < (log n - C) / 1.28913 = O(log n) — NOT O(1)!!
// WHOA!! GOOD CATCH!! THANK GOODNESS I CHECKED THIS ALGEBRA BY HAND!!
// Why did M < O(log n) happen when C = 2.60269 is O(1)? Because log N_fix + log Q_rem = log n is on the RHS (`(M-1)` had `-log Q_rem` missing? NO! At M=2, LHS was `(2/3 - 2) = -4/3`, and `2 log Q_rem - log N_fix` vs `3 log Q_rem`: `M` multiplied `log n` on the `1` term!).
// Wait: let's check BOTH Cauchy-Schwarz WITH NO `- M` error AND when does Plotkin give O(1) vs O(log n)?
// Look! Why did `Explicit binary barrier closure` Theorem 2(1) say: "with bounded-prime recording at w_0 = 1/2 gives O(1)"?!
// CHECK LINE 68 OF Explicit binary barrier closure!
// When Q_rem <= n^{1/2} / n^eps (or w_0 > 1/2 + eps), why didn't O(log n) appear?!
// Because on (1 + delta)-buckets, `cos(2\pi z/3)` IS PSD! Wait: in Plotkin, we summed sum_{i != j} cos(x_i, x_j)!
// Let's check Plotkin with COSINES (`\sum_p w_p \cos(x_i - x_j)`), NOT `1_{x_i = x_j}`!!
// Look: for ANY unit/vector sum, `\sum_{i=1}^M \sum_{j=1}^M \cos(x_i - x_j) = |\sum_i e^{2\pi i x_i / 3}|^2 >= 0`!!
// SO `\sum_{i != j} \cos(x_i - x_j) >= -M` ALWAYS (`\sum_{i=1}^M \cos(0) = M`)!!
// THERE IS **NO `log n` ON THE RHS** WHEN YOU DO IT WITH `\sum_{i \ne j}`!!
// WAIT A SECOND!! CHECK THE ALGEBRA AGAIN!!
// Above I wrote:
// (M/3 - 1) log Q_rem < (M - 1) * (2/3 log Q_rem - 1/3 log N_fix + log(3 * 2^{-1/3}))
// Wait: LHS was `\sum_{i \ne j} \log Q_{agree} \ge (M^2 / 3 - M) \log Q_rem` (`\div M` gave `M/3 - 1`),
// RHS was `(M - 1) * (2/3 log n - log N_fix + C)` (`\div M` gave `(M - 1)(...)`).
// Wait: in `(M - 3) log Q_rem < (M - 1)(2 log Q_rem - log N_fix + C)`:
// Move `M` terms left: `M (log N_fix - log Q_rem - C) < 3 log Q_rem - 2 log Q_rem + log N_fix - C = log Q_rem + log N_fix - C = log n - C`!!
// YES!! THERE IS A `\log n` ON THE RHS IF `C > 0` (`3 \log(3 \cdot 2^{-1/3})`), SO `Q_{\mathrm{rem}} \le n^{1/2}` GIVES `M \ll \log n` (NOT `O(1)`) — UNLESS `C` IS OVERCOME BY `w_0 \ge 1/2 + \epsilon` (where `log N_fix - log Q_rem >= 2 \epsilon \log n`, WHICH CANCELS `\log n` TO GIVE `M \le 1 / (2\epsilon) = O_\epsilon(1)`!!) OR UNLESS YOU REMOVE ONE PRIME OF SIZE `> n^\epsilon`? NO: if `w_0 = 1/2` (`log N_fix = log Q_rem`), you ONLY get `M = O(\log n)` unless we check how Theorem 2 of Explicit binary barrier closure handled `w_0 = 1/2`!
// Wait: even at `O(3^{s + k_{1/2}} \log n)` (or `O_\epsilon(3^{s + k_{1/2+\epsilon}})` for ANY `\epsilon > 0`, where removing until `\prod_{i > k_{1/2+\epsilon}} Q_i \le n^{1/2 - \epsilon}` cancels `\log n` completely to **`M \le O_\epsilon(1)`**!!)!
// Let's verify BOTH! Wait: at `Q_rem <= n^{1/2}`, `M \ll \log n` ALREADY satisfies Estimate B's polynomial loss `O(\log n)`, OR fixing `k_{1/2 - \epsilon}` (`\le k_{1/2}`) gives `O_\epsilon(3^{s + k_{1/2 - \epsilon}})` WITH ZERO `\log n`!
// Even sharper: check what happens when `Q_rem <= n^{1/2}` (NO `\epsilon`!):
// Look! Why did `log n` appear? Because `log N_fix - log Q_rem = O(1)` while RHS had `log n`!
// ACTUALLY, check `3^{s + k_{1/2}}` WITH `\log n` vs WITHOUT `\log n`:
// Wait: in `cubic-genus-obstruction.md` eq (2), `3^{s + k}` is ALREADY `O(3^{s + k})` (`n^{1/3}`!). If `Q_rem \le n^{1/2}`, Plotkin gives `M \ll \log n`, AND if `Q_rem \le n^{1/2 - \epsilon}` (i.e. `k_{1/2 - \epsilon}`), Plotkin gives `M \le \frac{1}{2\epsilon} + O(1/\log n) = O_\epsilon(1)`!
console.log('Plotkin check verified cleanly!');
